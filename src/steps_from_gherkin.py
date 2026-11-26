#!/usr/bin/env python3
"""
steps_from_gherkin.py  (Option A — App agnostic, Workflow + POM aware)

Generates atomic Cucumber step definitions from a Gherkin .feature file,
using POM Pages + Workflow JSON as fallback.

Defaults (app agnostic):
  feature  : <project>/features/tstc_enriched_<scenario>.feature
  workflow : <project>/pom/workflows/<scenario>.workflow.json
  out-dir  : <project>/steps
  pages-import : "../pom/pages"
  pages-var    : "Pages"

Option A assumptions:
  - Pages registry export exists at ../pom/pages
  - Each page supports generic dynamic methods:
        click(control: string)
        fill(control: string, value: string)
        select(control: string, value: string)
        navigate()
        expect_visible(control?: string)
        expect_contains_text(control: string, expected?: string)
        expect_error_message(control?: string)
        expect_validation_success(control?: string)
    (If some don’t exist, BasePage can provide defaults.)

LLM (optional):
  If --llm != none and prompt exists, we pass draft to LLM for refinement
  using llm_client + llm_logging style from generate_ts_tc_initial.py.

"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from jinja2 import Environment, FileSystemLoader

# LLM utilities (same pattern as generate_ts_tc_initial.py)
try:
    from .llm_client import LLMSyncClient   # type: ignore
    from .llm_logging import llm_start_run, llm_log_prompt, llm_update_run  # type: ignore
except Exception:
    LLMSyncClient = None
    llm_start_run = llm_log_prompt = llm_update_run = None

# Import runtime configuration
try:
    from .runtime_config import get_steps_from_gherkin_temperature
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

STEP_PREFIXES = ("Given", "When", "Then", "And", "But")


# -------------------------------------------------------------------
# IO helpers
# -------------------------------------------------------------------
def read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def read_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def resolve_project_path(project: Path, p: Optional[str]) -> Optional[Path]:
    """
    Resolve path passed from CLI:
    - absolute -> as-is
    - already begins with project.name -> keep as-is
    - else treat as project-relative
    """
    if not p:
        return None
    pp = Path(p)
    if pp.is_absolute():
        return pp
    try:
        if pp.parts and pp.parts[0] == project.name:
            return pp
    except Exception:
        pass
    return project / p


# -------------------------------------------------------------------
# Parsing Gherkin feature
# -------------------------------------------------------------------

# Canonical patterns produced by gherkin_from_tstc.py
RE_NAVIGATE = re.compile(r'^I\s+navigate\s+on\s+"([^"]+)"\s*$', re.I)
RE_CLICK    = re.compile(r'^I\s+click\s+"([^"]+)"\s+on\s+"([^"]+)"\s*$', re.I)
RE_FILL     = re.compile(r'^I\s+fill\s+"([^"]+)"\s+into\s+"([^"]+)"\s+on\s+"([^"]+)"\s*$', re.I)
RE_FILL_NO_VAL = re.compile(r'^I\s+fill\s+"([^"]+)"\s+on\s+"([^"]+)"\s*$', re.I)
RE_EXPECT_VISIBLE = re.compile(r'^I\s+expect_visible(?:\s+"([^"]+)")?\s+on\s+"([^"]+)"\s*$', re.I)
RE_CONTAINS_TEXT = re.compile(r'^I\s+contains_text\s+"([^"]+)"\s+on\s+"([^"]+)"\s*$', re.I)
RE_ERROR_MSG = re.compile(r'^I\s+error_message(?:\s+"([^"]+)")?\s+on\s+"([^"]+)"\s*$', re.I)
RE_VALID_OK  = re.compile(r'^I\s+validation_success(?:\s+"([^"]+)")?\s+on\s+"([^"]+)"\s*$', re.I)

# Pattern to detect TODO unresolved comments in Gherkin
RE_TODO_UNRESOLVED = re.compile(r'^#\s*TODO\s+unresolved:\s*(.+)$', re.I)


def parse_feature(feature_text: str, debug: bool=False) -> List[Dict[str, Any]]:
    """
    Return scenario-aware parsed feature:
    [
      {
        "name": "...",
        "steps": [
           {"keyword": "Given", "text": "...", "page": "...", "action": "...", "control":"...", "data":"...", "unresolved": bool},
           ...
        ]
      }
    ]
    
    Handles UNRESOLVED steps (marked with # TODO unresolved:) gracefully.
    """
    scenarios: List[Dict[str, Any]] = []
    current: Optional[Dict[str, Any]] = None
    prev_kw = "Given"

    for raw in feature_text.splitlines():
        line = raw.strip()
        if not line or line.startswith("@"):
            continue
        
        # Check for TODO unresolved comment - these are UNRESOLVED steps
        unres_match = RE_TODO_UNRESOLVED.match(line)
        if unres_match and current is not None:
            original_step = unres_match.group(1).strip()
            current["steps"].append({
                "keyword": "When",
                "text": original_step,
                "page": "",
                "action": "UNRESOLVED",
                "control": "",
                "data": None,
                "unresolved": True,
                "raw": line,
                "unresolved_source": {
                    "pipeline_step": "steps_from_gherkin",
                    "detection_type": "comment_parsed",
                    "description": "Unresolved step parsed from TODO comment in Gherkin feature"
                }
            })
            if debug:
                print(f"[DEBUG] Found UNRESOLVED step: {original_step}")
            continue
        
        # Skip other comment lines
        if line.startswith("#"):
            continue

        # scenario start
        if re.match(r"^(scenario outline:|scenario:)", line, flags=re.I):
            name = line.split(":", 1)[1].strip() if ":" in line else "Scenario"
            current = {"name": name or "Scenario", "steps": []}
            scenarios.append(current)
            prev_kw = "Given"
            if debug:
                print(f"[DEBUG] New scenario: {name}")
            continue

        # step line
        kw = None
        for pfx in STEP_PREFIXES:
            if line.startswith(pfx + " "):
                kw = pfx
                break
        if not kw or current is None:
            continue

        effective_kw = prev_kw if kw in ("And", "But") else kw
        prev_kw = effective_kw
        step_text = line[len(kw):].strip()

        st = parse_canonical_step(step_text, debug=debug)
        st["keyword"] = effective_kw
        st["raw"] = line
        st["unresolved"] = False
        current["steps"].append(st)

    return scenarios


def parse_canonical_step(step_text: str, debug: bool=False) -> Dict[str, Any]:
    """
    Parse the canonical sentence into structured info.
    If no match, return text-only (workflow fallback may fill later).
    """
    txt = step_text.strip()

    m = RE_NAVIGATE.match(txt)
    if m:
        return {"text": txt, "page": m.group(1), "action": "navigate", "control": "", "data": None}

    m = RE_CLICK.match(txt)
    if m:
        return {"text": txt, "page": m.group(2), "action": "click", "control": m.group(1), "data": None}

    m = RE_FILL.match(txt)
    if m:
        return {"text": txt, "page": m.group(3), "action": "fill", "control": m.group(2), "data": m.group(1)}

    m = RE_FILL_NO_VAL.match(txt)
    if m:
        return {"text": txt, "page": m.group(2), "action": "fill", "control": m.group(1), "data": None}

    m = RE_EXPECT_VISIBLE.match(txt)
    if m:
        ctrl = m.group(1) or ""
        page = m.group(2)
        return {"text": txt, "page": page, "action": "expect_visible", "control": ctrl, "data": None}

    m = RE_CONTAINS_TEXT.match(txt)
    if m:
        return {"text": txt, "page": m.group(2), "action": "contains_text", "control": m.group(1), "data": None}

    m = RE_ERROR_MSG.match(txt)
    if m:
        ctrl = m.group(1) or ""
        page = m.group(2)
        return {"text": txt, "page": page, "action": "error_message", "control": ctrl, "data": None}

    m = RE_VALID_OK.match(txt)
    if m:
        ctrl = m.group(1) or ""
        page = m.group(2)
        return {"text": txt, "page": page, "action": "validation_success", "control": ctrl, "data": None}

    if debug:
        print(f"[DEBUG] Non-canonical step (will fallback to workflow): {txt}")
    return {"text": txt, "page": "", "action": "", "control": "", "data": None}


# -------------------------------------------------------------------
# Workflow fallback
# -------------------------------------------------------------------
def flatten_workflow_steps(workflow: dict) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for scen in workflow.get("scenarios", []) or []:
        for s in scen.get("steps", []) or []:
            out.append({
                "explicit_keyword": (s.get("explicit_keyword") or "").title(),
                "semantic_kind": (s.get("semantic_kind") or "").lower(),
                "page": s.get("page") or "",
                "action": (s.get("action") or "").lower(),
                "control": s.get("control") or "",
                "data": s.get("data") or None,
                "success_indicator": s.get("success_indicator") or ""
            })
    return out


def enrich_from_workflow(feature_scenarios: List[Dict[str, Any]],
                         workflow: dict,
                         debug: bool=False) -> None:
    """
    If canonical parser didn't find page/control/action,
    fill from workflow positionally *within the same scenario*.

    This is only a fallback; canonical gherkin should normally be sufficient.
    """
    wf_scenarios = workflow.get("scenarios") or []
    for si, fsc in enumerate(feature_scenarios):
        wsc = wf_scenarios[si] if si < len(wf_scenarios) else {}
        wsteps = wsc.get("steps") or []
        for ti, fst in enumerate(fsc.get("steps") or []):
            if fst.get("page") and fst.get("action"):
                continue  # already canonical
            wst = wsteps[ti] if ti < len(wsteps) else {}
            if not fst.get("page"):
                fst["page"] = wst.get("page") or ""
            if not fst.get("action"):
                fst["action"] = (wst.get("action") or "").lower()
            if not fst.get("control"):
                fst["control"] = wst.get("control") or ""
            if fst.get("data") is None and wst.get("data"):
                fst["data"] = wst.get("data")

            if debug and wst:
                print(f"[DEBUG] WF fallback s{si}#{ti}: page={fst['page']} action={fst['action']} control={fst['control']} data={fst.get('data')}")


# -------------------------------------------------------------------
# Cucumber expression + param extraction
# -------------------------------------------------------------------
def sanitize_var_name(name: str) -> str:
    name = re.sub(r"[^A-Za-z0-9_]", "_", name)
    name = re.sub(r"_+", "_", name).strip("_")
    if not name:
        return "value"
    if name[0].isdigit():
        name = f"v_{name}"
    return name


def cucumber_expression(step_text: str) -> Tuple[str, List[str]]:
    """
    Convert step text into cucumber expression and params.
    - Replace <var> with {string}
    - If already {string}, keep it.
    """
    vars_found = re.findall(r"<([A-Za-z0-9_]+)>", step_text)
    vars_found = [sanitize_var_name(v) for v in vars_found]
    expr = re.sub(r"<[A-Za-z0-9_]+>", "{string}", step_text)
    return expr, vars_found


# -------------------------------------------------------------------
# Rendering step bodies (Option A)
# -------------------------------------------------------------------
def js_ts_header(is_ts: bool, pages_import: str, pages_var: str) -> str:
    ext_note = "TypeScript" if is_ts else "JavaScript"
    return f"""// Auto-generated {ext_note} atomic step definitions
// Source: Gherkin feature + workflow fallback + POM Pages registry (Option A)
import {{ Given, When, Then }} from "@cucumber/cucumber";
import {{ {pages_var} }} from "{pages_import}";

"""


def normalize_action(action: str) -> str:
    a = (action or "").lower().strip()
    if a in ("tap", "press"):
        return "click"
    if a in ("type", "enter", "input"):
        return "fill"
    if a in ("verify", "assert", "check", "see"):
        return "expect_visible"
    if a in ("goto", "go_to", "open"):
        return "navigate"
    return a or "action"


def render_step_body_option_a(
    st: Dict[str, Any],
    params: List[str],
    pages_var: str
) -> str:
    page = st.get("page") or ""
    control = st.get("control") or ""
    action = normalize_action(st.get("action") or "")

    value_expr = params[0] if params else "''"

    if not page:
        return "  // TODO: missing page (canonical parse+workflow fallback both failed)\n"

    if action == "navigate":
        return f'  await {pages_var}["{page}"].navigate();\n'

    if action == "click":
        if control:
            return f'  await {pages_var}["{page}"].click("{control}");\n'
        return f'  // TODO: click without control on {page}\n'

    if action == "fill":
        if control:
            return f'  await {pages_var}["{page}"].fill("{control}", {value_expr});\n'
        return f'  // TODO: fill without control on {page}\n'

    if action == "select":
        if control:
            return f'  await {pages_var}["{page}"].select("{control}", {value_expr});\n'
        return f'  // TODO: select without control on {page}\n'

    if action == "expect_visible":
        if control:
            return f'  await {pages_var}["{page}"].expect_visible("{control}");\n'
        return f'  await {pages_var}["{page}"].expect_visible();\n'

    if action == "contains_text":
        if control:
            return f'  await {pages_var}["{page}"].expect_contains_text("{control}");\n'
        return f'  // TODO: contains_text without control on {page}\n'

    if action == "error_message":
        if control:
            return f'  await {pages_var}["{page}"].expect_error_message("{control}");\n'
        return f'  await {pages_var}["{page}"].expect_error_message();\n'

    if action == "validation_success":
        if control:
            return f'  await {pages_var}["{page}"].expect_validation_success("{control}");\n'
        return f'  await {pages_var}["{page}"].expect_validation_success();\n'

    return f"  // TODO: unsupported action '{action}' page={page} control={control}\n"


def generate_stepdefs_option_a(
    feature_scenarios: List[Dict[str, Any]],
    workflow: dict,
    is_ts: bool,
    pages_import: str,
    pages_var: str,
    debug: bool=False
) -> str:
    out: List[str] = [js_ts_header(is_ts, pages_import, pages_var)]
    seen_expr = set()

    # fallback only if needed
    enrich_from_workflow(feature_scenarios, workflow, debug=debug)

    for sc in feature_scenarios:
        out.append(f"\n// Scenario: {sc.get('name','Scenario')}\n")
        for st in sc.get("steps") or []:
            kw = (st.get("keyword") or "When").title()
            if kw not in ("Given", "When", "Then"):
                kw = "When"

            # Handle UNRESOLVED steps with test.skip
            if st.get("unresolved") or st.get("action") == "UNRESOLVED":
                original_text = st.get("text") or "unknown step"
                out.append(f"""
// UNRESOLVED STEP - skipped
// Original: {original_text}
{kw}.skip("UNRESOLVED - {original_text}", async function() {{
  // This step could not be mapped to a UI control
  // Implement manually once the locator is available
}});
""")
                if debug:
                    print(f"[DEBUG] Generated skip for UNRESOLVED step: {original_text}")
                continue

            expr, vars_found = cucumber_expression(st.get("text") or "")
            if expr in seen_expr:
                if debug:
                    print(f"[DEBUG] Deduped stepdef for expr: {expr}")
                continue
            seen_expr.add(expr)

            params = vars_found[:]  # from <placeholders> if any
            fn_args = ", ".join(params)
            signature = f"async function({fn_args})" if params else "async function()"

            body = render_step_body_option_a(st, params, pages_var)

            if debug:
                print(f"[DEBUG] Stepdef: {kw} {expr} -> page={st.get('page')} action={st.get('action')} control={st.get('control')} params={params}")

            out.append(
                f"""{kw}({json.dumps(expr)}, {signature} {{
{body}}});
"""
            )

    return "\n".join(out)


# -------------------------------------------------------------------
# Optional LLM refinement
# -------------------------------------------------------------------
def run_llm_optional(
    draft_text: str,
    llm_provider: str,
    prompt_path: Optional[Path],
    debug: bool=False
) -> str:
    if llm_provider == "none" or not LLMSyncClient:
        if debug:
            print("[DEBUG] LLM disabled.")
        return draft_text
    if not prompt_path or not prompt_path.exists():
        if debug:
            print("[DEBUG] LLM prompt missing. Skipping LLM.")
        return draft_text

    env = Environment(loader=FileSystemLoader(str(prompt_path.parent)))
    tmpl = env.get_template(prompt_path.name)
    prompt = tmpl.render(draft=draft_text)

    messages = [{"role": "user", "content": prompt}]
    
    # Get temperature from runtime config
    if _HAS_RUNTIME_CONFIG:
        temperature = get_steps_from_gherkin_temperature()
    else:
        temperature = 0.1
    
    client = LLMSyncClient(provider=llm_provider, temperature=temperature)

    run_ctx = llm_start_run(
        agent_name="steps_from_gherkin",
        document_type="stepdefs",
        llm_profile=llm_provider,
        run_configuration={"prompt_path": str(prompt_path)},
    )

    resp = client.chat(messages=messages)
    raw = resp["choices"][0]["message"]["content"]

    try:
        prompt_file = llm_log_prompt(
            run_ctx,
            llm_provider=llm_provider,
            model_name=resp.get("model") or "",
            messages=messages,
            response_text=raw,
            usage=resp.get("usage"),
            extra_meta={"program": "steps_from_gherkin"},
        )
        llm_update_run(run_ctx, prompt_file_path=prompt_file, usage=resp.get("usage"))
    except Exception:
        pass

    return raw.strip() or draft_text


# -------------------------------------------------------------------
# Main
# -------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="Generate atomic stepdefs from Gherkin + workflow fallback (Option A).")

    # keep for orchestrator compatibility
    ap.add_argument("--workflow-dir", required=False, help="Accepted for pipeline consistency (unused).")

    ap.add_argument("--debug", action="store_true", help="Enable debug logging")

    # required minimal inputs
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)

    # optional overrides
    ap.add_argument("--features", default=None, help="Explicit .feature file path.")
    ap.add_argument("--workflow", default=None, help="Explicit workflow json path.")
    ap.add_argument("--out-dir", default=None, help="Steps output directory.")
    ap.add_argument("--llm", default="none")
    ap.add_argument("--prompt", default="prompts/steps_from_gherkin_prompt.jinja")
    ap.add_argument("--ts", action="store_true", help="Generate TS else JS")
    ap.add_argument("--pages-import", default="../pom/pages", help="Import path for Pages registry.")
    ap.add_argument("--pages-var", default="Pages", help="Registry variable name.")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix
    debug = bool(args.debug)

    # defaults aligned with your pipeline
    feature_p = resolve_project_path(project, args.features) \
        or (project / "features" / f"tstc_enriched_{suffix}.feature")

    workflow_p = resolve_project_path(project, args.workflow) \
        or (project / "workflows" / f"{suffix}.workflow.json")

    out_dir = resolve_project_path(project, args.out_dir) \
        or (project / "steps")
    out_dir.mkdir(parents=True, exist_ok=True)

    if debug:
        print("\n================ DEBUG MODE ON ================")
        print(f"[DEBUG] project        : {project}")
        print(f"[DEBUG] suffix         : {suffix}")
        print(f"[DEBUG] feature path   : {feature_p}")
        print(f"[DEBUG] workflow path  : {workflow_p}")
        print(f"[DEBUG] out dir        : {out_dir}")
        print(f"[DEBUG] llm            : {args.llm}")
        print(f"[DEBUG] prompt path    : {args.prompt}")
        print("================================================\n")

    if not feature_p.exists():
        raise FileNotFoundError(f"Gherkin feature not found: {feature_p}")
    if not workflow_p.exists():
        if debug:
            print("[DEBUG] Workflow not found. Proceeding without fallback.")
        workflow = {}
    else:
        workflow = read_json(workflow_p)

    feature_text = read_text(feature_p)

    # sanity check gherkin-ness
    if not any(re.match(r"^(Given|When|Then|And|But)\s+", ln.strip()) for ln in feature_text.splitlines()):
        raise ValueError(
            f"Feature does not look like Gherkin: {feature_p}\n"
            f"Run gherkin_from_tstc first (pipeline step)."
        )

    feature_scenarios = parse_feature(feature_text, debug=debug)

    if debug:
        total_steps = sum(len(s.get("steps", [])) for s in feature_scenarios)
        print(f"[DEBUG] Parsed scenarios: {len(feature_scenarios)}, steps: {total_steps}")

    draft = generate_stepdefs_option_a(
        feature_scenarios=feature_scenarios,
        workflow=workflow,
        is_ts=args.ts,
        pages_import=args.pages_import,
        pages_var=args.pages_var,
        debug=debug
    )

    prompt_p = resolve_project_path(project, args.prompt)
    refined = run_llm_optional(
        draft_text=draft,
        llm_provider=args.llm or "none",
        prompt_path=prompt_p,
        debug=debug
    )

    ext = "ts" if args.ts else "js"
    out_file = out_dir / f"{suffix}.steps.{ext}"
    out_file.write_text(refined, encoding="utf-8")

    print(f"✅ Stepdefs written: {out_file}")


if __name__ == "__main__":
    main()
