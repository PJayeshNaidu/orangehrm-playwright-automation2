#!/usr/bin/env python3
"""
specs_from_pom.py 
------------------
✔ Fully app-agnostic
✔ Uses Pages + Workflow classes
✔ Correct Playwright spec generation
✔ LLM pipeline identical to generate_ts_tc_initial.py
✔ Full telemetry (llm_start_run, llm_log_prompt, llm_update_run)
✔ Deterministic fallback
✔ Minimal CLI (project, scenario-suffix, input?, out-dir?, llm)
"""

import json
import argparse
import re
from pathlib import Path
from jinja2 import Template

from .llm_client import LLMClient
from .llm_telemetry import (
    start_run as llm_start_run,
    log_individual_prompt as llm_log_prompt,
    update_run_with_prompt as llm_update_run,
)

# =====================================================================
# Helpers
# =====================================================================

def ensure_dir(p: Path):
    p.parent.mkdir(parents=True, exist_ok=True)

def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))

def pascal(s: str) -> str:
    # Split on `-`, `_`, and whitespace; for each token uppercase only the
    # first character and PRESERVE the rest as-is. Using `.capitalize()` is
    # wrong here because it lowercases everything after the first char, so
    # an already-PascalCase suffix like `"PatientRegister"` would become
    # `"Patientregister"` — which is exactly the bug that produced the bad
    # `PatientregisterWorkflow` import in the generated spec.
    cleaned = s.replace("-", "_").replace(" ", "_")
    parts = [p for p in cleaned.split("_") if p]
    return "".join((p[0].upper() + p[1:]) if p else p for p in parts)

def snake(s: str) -> str:
    return s.replace(" ", "_").replace("-", "_").lower()

def strip_code_fences(txt: str) -> str:
    if not txt:
        return ""
    t = txt.strip()
    t = re.sub(r"```json", "", t, flags=re.IGNORECASE)
    return t.replace("```", "").strip()

def extract_json_block(txt: str):
    t = strip_code_fences(txt)
    first = t.find("{")
    last = t.rfind("}")
    if first == -1 or last == -1:
        return None
    try:
        return json.loads(t[first:last+1])
    except Exception:
        return None

# =====================================================================
# Deterministic spec template (Jinja)
# =====================================================================

# =====================================================================
# Deterministic spec template (Jinja)
# =====================================================================

DETERMINISTIC_TEMPLATE = """\
import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { {{ workflow_class }} } from '../pom/workflows/{{ workflow_class }}';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const candidates = [
    path.resolve(__dirname, '../testdata', `${scenarioId}.json`),
    path.resolve(__dirname, '../../testdata', `${scenarioId}.json`)
  ];
  for (const candidate of candidates) {
    if (fs.existsSync(candidate)) {
      try {
        return JSON.parse(fs.readFileSync(candidate, 'utf-8'));
      } catch {}
    }
  }
  return {};
}

test.describe('{{ feature }}', () => {
  test.beforeEach(async ({ page }) => {
    const targetUrl = process.env.BASE_URL || '{{ start_url }}' || '';
    if (targetUrl) {
      await page.goto(targetUrl);
    }
    await page.waitForLoadState('domcontentloaded');
  });

{% for sc in scenarios %}
  test('{{ sc.test_name }}', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new {{ workflow_class }}(pages);
    const data = loadScenarioData('{{ sc.data_key }}');
    await wf.executeScenario('{{ sc.data_key }}', data);
  });
{% endfor %}
});
"""

def generate_deterministic(wf_json: dict, out_dir: Path, scenario_suffix: str, project: Optional[Path] = None):
    feature = wf_json.get("feature", scenario_suffix)
    start_url = wf_json.get("start_url") or wf_json.get("url") or ""
    if not start_url and project:
        raw_log = project / "raw_logs" / f"app_json_{scenario_suffix}.json"
        if raw_log.exists():
            try:
                raw_data = json.loads(raw_log.read_text(encoding="utf-8"))
                evs = raw_data.get("events") or []
                if evs and isinstance(evs[0], dict):
                    start_url = evs[0].get("url") or ""
            except Exception:
                pass

    # Mirror the LLM path: pascal() the suffix so single-token PascalCase
    # inputs like `PatientRegister` round-trip cleanly. Otherwise the LLM
    # and deterministic outputs would emit different class names from the
    # same input — a footgun the prior `pascal()` bug masked.
    workflow_class = pascal(scenario_suffix) + "Workflow"

    scenarios_meta = []
    for i, sc in enumerate(wf_json.get("scenarios", []), start=1):
        name_raw = sc.get("name") or f"Scenario {i}"
        data_key = f"{scenario_suffix}_Scenario{i}"
        clean_name = name_raw
        if clean_name.lower().startswith("test scenario:"):
            clean_name = clean_name[len("test scenario:"):].strip()
        test_name = f"Scenario {i} - {clean_name}"
        scenarios_meta.append({
            "test_name": test_name,
            "data_key": data_key,
        })

    rendered = Template(DETERMINISTIC_TEMPLATE).render(
        feature=feature,
        workflow_class=workflow_class,
        start_url=start_url,
        scenarios=scenarios_meta
    )

    out_path = out_dir / f"{snake(feature)}.spec.ts"
    ensure_dir(out_path)
    out_path.write_text(rendered, encoding="utf-8")
    print(f"✔ Deterministic spec → {out_path}")


# =====================================================================
# LLM integration (same as generate_ts_tc_initial)
# =====================================================================

def call_llm(prompt_text: str, provider: str, project: Path):
    """
    Identical pattern to _llm_json in generate_ts_tc_initial.py.
    """
    client = LLMClient(provider_override=provider)

    ctx = llm_start_run(
        agent_name="specs_from_pom",
        document_type="playwright_spec",
        llm_profile=f"{client.provider}_{client.model}",
        run_configuration={"program": "specs_from_pom"},
    )

    messages = [{"role": "user", "content": prompt_text}]
    resp = client.chat(messages=messages, temperature=0.0)
    content = resp["choices"][0]["message"]["content"]

    # Save LLM telemetry logs
    try:
        ppath = llm_log_prompt(
            ctx,
            llm_provider=client.provider,
            model_name=client.model,
            messages=messages,
            response_text=content,
            usage=resp.get("usage"),
            extra_meta={"program": "specs_from_pom"},
        )
        llm_update_run(ctx, prompt_file_path=ppath, usage=resp.get("usage"))
    except Exception:
        pass

    return content


# =====================================================================
# Main generator
# =====================================================================

def generate_spec(input_file: Path, out_dir: Path, scenario_suffix: str, llm_provider: str, project: Path):
    ensure_dir(out_dir / "dummy.txt")
    wf_json = load_json(input_file)

    # --------------------------------------------------
    # Case: LLM disabled → deterministic
    # --------------------------------------------------
    if llm_provider == "none":
        generate_deterministic(wf_json, out_dir, scenario_suffix, project)
        return

    # --------------------------------------------------
    # Locate + render LLM prompt
    # --------------------------------------------------
    prompt_path = project / "prompts" / "specs_from_pom_prompt.jinja"
    if not prompt_path.exists():
        # Fallback to global prompts folder
        prompt_path = Path("prompts") / "specs_from_pom_prompt.jinja"
    if not prompt_path.exists():
        print("⚠ Missing prompt → deterministic fallback")
        generate_deterministic(wf_json, out_dir, scenario_suffix, project)
        return

    prompt_template = prompt_path.read_text(encoding="utf-8")

    workflow_class = pascal(scenario_suffix) + "Workflow"
    feature = wf_json.get("feature", scenario_suffix)
    start_url = wf_json.get("start_url") or wf_json.get("url") or ""
    if not start_url and project:
        raw_log = project / "raw_logs" / f"app_json_{scenario_suffix}.json"
        if raw_log.exists():
            try:
                raw_data = json.loads(raw_log.read_text(encoding="utf-8"))
                evs = raw_data.get("events") or []
                if evs and isinstance(evs[0], dict):
                    start_url = evs[0].get("url") or ""
            except Exception:
                pass

    # Render prompt (Jinja in text form)
    prompt_text = (
        prompt_template
            .replace("{{ workflow_json }}", json.dumps(wf_json, indent=2))
            .replace("{{ workflow_class }}", workflow_class)
            .replace("{{ feature_name }}", feature)
            .replace("{{ start_url }}", start_url)
    )

    # --------------------------------------------------
    # Call LLM
    # --------------------------------------------------
    raw = call_llm(prompt_text, llm_provider, project)
    parsed = extract_json_block(raw)

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------
    if not parsed or "specs" not in parsed:
        print("⚠ Invalid LLM output → deterministic fallback")
        generate_deterministic(wf_json, out_dir, scenario_suffix, project)
        return

    # --------------------------------------------------
    # Write LLM specs
    # --------------------------------------------------
    for fname, code in parsed["specs"].items():
        out_path = out_dir / fname
        ensure_dir(out_path)
        out_path.write_text(code, encoding="utf-8")
        print(f"✔ LLM spec → {out_path}")


# =====================================================================
# CLI
# =====================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--input", required=False)
    ap.add_argument("--out-dir", required=False)
    ap.add_argument("--llm", default="none")  # openrouter | none
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    # Default input = <project>/workflows/<suffix>.workflow.json
    if args.input:
        input_file = Path(args.input)
    else:
        input_file = project / "workflows" / f"{suffix}.workflow.json"

    if not input_file.exists():
        raise FileNotFoundError(f"Workflow JSON not found: {input_file}")

    # Default out-dir = <project>/specs
    out_dir = Path(args.out_dir) if args.out_dir else (project / "specs")

    generate_spec(
        input_file=input_file,
        out_dir=out_dir,
        scenario_suffix=suffix,
        llm_provider=args.llm,
        project=project
    )

if __name__ == "__main__":
    main()
