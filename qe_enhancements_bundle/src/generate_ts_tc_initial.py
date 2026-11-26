#!/usr/bin/env python3
"""
generate_ts_tc_initial.py  (ENHANCED)

Original behavior (backward compatible):
  - Uses LLM to generate initial TS/TC JSON from:
      functional_doc.md, scenarios.txt, flow.txt/.md, business_rules.txt, roles.txt
  - Renders markdown using templates/ts_tc_initial.md.jinja

Enhancements (optional, metadata-driven):
  - If enriched navigation_locator.json and/or screens.json are provided:
      * Auto-generate THEN verification steps per scenario/testcase
      * Add checks for readonly/mandatory/display fields
      * Add expected popup/messages/inline errors from Learn + MCP enrichment
      * Include business-rule-triggered expectations & conditional navigation (if present)
      * Use field types to improve suggested test data (lightweight heuristics)
  - Idempotent: enrichment derived fresh each run; no accumulation.
  - No slowdown: no MCP calls, no mandatory extra LLM calls.

CLI example (unchanged + optional flags):
  python -m src.generate_ts_tc_initial \
    --functional <functional_doc.md> \
    --scenarios <scenarios.txt> \
    --flow <flow.md|flow.txt> \
    --business-rules <business_rules.txt> \
    --roles <roles.txt> \
    --out artifacts/tstc_initial.md \
    --template templates/ts_tc_initial.md.jinja \
    --prompt prompts/ts_tc_initial_prompt.jinja \
    --llm openrouter \
    [--locator <navigation_locator.json>] \
    [--screens <screens.json>] \
    [--project <proj_root>]

"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from pathlib import Path

from .llm_client import LLMClient
from .llm_telemetry import (
    start_run as llm_start_run,
    log_individual_prompt as llm_log_prompt,
    update_run_with_prompt as llm_update_run,
)

# Import runtime configuration
try:
    from .runtime_config import get_generate_ts_tc_initial_temperature
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

# ----------------------------
# Utility helpers
# ----------------------------

def _r(path: Optional[str | Path]) -> Optional[str]:
    if not path:
        return None
    p = Path(path)
    return p.read_text(encoding="utf-8") if p.exists() else None

def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip()).lower()


def _slug_from_title(title: str) -> str:
    """Convert a scenario title to a stable @scenario_ slug tag.

    Example: 'User Login with Valid Credentials' -> '@scenario_user_login_valid_credentials'
    """
    slug = re.sub(r"[^a-z0-9]+", "_", (title or "").strip().lower())
    slug = slug.strip("_")
    return f"@scenario_{slug}"


def _load_json(path: Optional[str | Path]) -> Optional[dict]:
    if not path:
        return None
    p = Path(path)
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None

def _ensure_dir(p: Path) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)

def _replace_literal_newlines(data: Any) -> Any:
    """Replace '\\n' that may appear from LLM JSONs where actual newlines intended."""
    if isinstance(data, dict):
        return {k: _replace_literal_newlines(v) for k, v in data.items()}
    if isinstance(data, list):
        return [_replace_literal_newlines(v) for v in data]
    if isinstance(data, str):
        # keep explicit \n if user really wanted them by doubling?
        return data.replace("\\n", "\n")
    return data

# ----------------------------
# Prompt + template driving
# ----------------------------

def _render_markdown(template_text: str, data: dict) -> str:
    # Very-lightweight jinja-like replacement to avoid importing jinja2.
    # If you already have Jinja2 in your env, feel free to swap with real Jinja.
    try:
        import jinja2  # type: ignore
        env = jinja2.Environment(
            loader=jinja2.BaseLoader(),
            autoescape=False,
            trim_blocks=False,
            lstrip_blocks=False,
        )
        return env.from_string(template_text).render(**data)
    except Exception:
        # fallback trivial rendering
        title = data.get("use_case_title", "Use Case")
        parts = [title, ""]
        for sc in data.get("scenarios", []):
            sc_title = sc.get("title") or f"{sc.get('role','?')} {sc.get('action','?')}".strip()
            parts.append(f"Test Scenario: {sc_title}")
            parts.append(
                f"   As a {sc.get('role','?')} I want to {sc.get('action','?')} so that {sc.get('outcome','?')}"
            )
            steps = sc.get("steps") or []
            if steps:
                for st in steps:
                    parts.append(f"   - {st.get('text','')}")
                    for ac in st.get("acceptance_criteria") or []:
                        parts.append(f"      - {ac}")
            else:
                parts.append("   - (no steps provided)")
            # THEN block (auto/generated)
            thens = sc.get("then") or []
            if thens:
                parts.append("   THEN")
                for t in thens:
                    parts.append(f"      - {t}")
            parts.append("")
        roles = data.get("roles") or []
        if roles:
            parts.append("Roles (reused across scenarios):")
            for r in roles:
                parts.append(f"- {r.get('name')}: {r.get('description')}")
        return "\n".join(parts).strip() + "\n"

# ----------------------------
# Locator/Screens enrichment
# ----------------------------

def _collect_locator_field_meta(locator_json: dict) -> Dict[str, Dict[str, dict]]:
    """
    Build per-page alias → control meta map
    { page: { alias: control_meta } }
    """
    pages = locator_json.get("pages") or {}
    out: Dict[str, Dict[str, dict]] = {}
    for page, pdata in pages.items():
        ctrls = (pdata or {}).get("controls") or (pdata or {}).get("locators") or {}
        if not isinstance(ctrls, dict):
            continue
        out[page] = {}
        for alias, cmeta in ctrls.items():
            if not isinstance(cmeta, dict):
                continue
            out[page][alias] = cmeta
    return out

def _collect_screen_fields_map(screens_json: dict) -> Dict[str, Dict[str, dict]]:
    """
    Optionally map screen-level fields (if your screens.json follows that design)
    Return: { screen_name: { fieldKey: {label, type, readonly, mandatory, display, ...}}}
    """
    out: Dict[str, Dict[str, dict]] = {}
    if not isinstance(screens_json, dict):
        return out
    screens = screens_json.get("screens") or []
    if not isinstance(screens, list):
        return out
    for sc in screens:
        if not isinstance(sc, dict):
            continue
        name = sc.get("screen_name") or sc.get("name") or sc.get("stable_id") or ""
        fields = sc.get("fields") or {}
        if not name or not isinstance(fields, dict):
            continue
        out[name] = fields
    return out

def _build_then_steps_from_meta(locator_map: Dict[str, Dict[str, dict]],
                                screens_map: Dict[str, Dict[str, dict]]) -> List[str]:
    """
    Deterministic THEN steps (no literal UI text):
      - Use message/popup/error aliases when available
      - Else page-level visibility check
    """
    thens: List[str] = []
    # Messages / popups / inline errors
    for page, amap in locator_map.items():
        for alias, meta in amap.items():
            if not isinstance(meta, dict):
                continue
            ftype = (meta.get("fieldType") or "").lower()
            if ftype in ("message", "popup", "error"):
                # alias-based
                if ftype == "popup":
                    thens.append(f'Then popup message "{alias}" should be displayed')
                elif ftype == "error":
                    thens.append(f'Then inline validation error should be shown for "{alias}"')
                else:
                    thens.append(f'Then page message "{alias}" should be shown')

    # Page-level fallback if nothing found
    if not thens and locator_map:
        for page in locator_map:
            thens.append(f'Then "{page}" page should be visible')
    # Idempotent unique ordering
    dedup = []
    seen = set()
    for t in thens:
        key = _normalize(t)
        if key not in seen:
            dedup.append(t)
            seen.add(key)
    return dedup

def _improve_test_data_for_field(field_meta: dict) -> Optional[str]:
    """Lightweight test-data hints based on meta."""
    dtype = (field_meta.get("dataType") or field_meta.get("type") or "").lower()
    if dtype in ("number", "currency", "amount", "decimal"):
        return "5"
    if dtype in ("date", "datetime"):
        return "2025-01-01"
    if dtype == "email":
        return "user@example.com"
    if dtype == "phone":
        return "9999999999"
    return None

def _apply_auto_enrichment_to_scenarios(data: dict,
                                        locator_json: Optional[dict],
                                        screens_json: Optional[dict]) -> dict:
    """
    If we have locator/screens metadata, add deterministic THENs and simple data hints.
    """
    if not locator_json and not screens_json:
        return data

    locator_map = _collect_locator_field_meta(locator_json or {})
    screen_map = _collect_screen_fields_map(screens_json or {})

    auto_thens = _build_then_steps_from_meta(locator_map, screen_map)

    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list):
        return data

    for sc in scenarios:
        if not isinstance(sc, dict):
            continue

        # Attach auto thens
        sc.setdefault("then", [])
        if isinstance(sc["then"], list):
            # Idempotent: only add those not already present
            existing = {_normalize(x) for x in sc["then"] if isinstance(x, str)}
            for t in auto_thens:
                if _normalize(t) not in existing:
                    sc["then"].append(t)

        # Improve test data for steps if step structure exists
        steps = sc.get("steps")
        if isinstance(steps, list):
            for st in steps:
                if not isinstance(st, dict):
                    continue
                alias = st.get("control_alias")
                if not alias:
                    continue
                # find meta across pages
                meta = None
                for amap in locator_map.values():
                    m = amap.get(alias)
                    if m:
                        meta = m
                        break
                if meta:
                    hint = _improve_test_data_for_field(meta)
                    if hint and not st.get("data"):
                        st["data"] = hint
    return data

# ----------------------------
# LLM driving
# ----------------------------

#DATA_RULE_NO_DATA = 'Do NOT embed literal test data (usernames, passwords, IDs, amounts) in step text or the data field. Use descriptive placeholders like "valid username", "valid password", "target account ID", "transfer amount". Actual data is supplied separately at execution time.'
#DATA_RULE_WITH_DATA = 'Use actual test data values from the functional document or flow in step text and the data field (e.g., exact usernames, passwords, IDs, amounts). Do not replace them with placeholders.'

DATA_RULE = ""

_RULE_ID_RE = re.compile(r"\b(?:R(?:ULE)?|BR)[_-]?\d+\b", re.IGNORECASE)


def _write_rule_traceability_report(business_rules: str, rendered_tstc: str, out_file: str) -> None:
    """Persist a generic 1:1 rule-to-scenario audit beside project reports."""
    rule_ids = list(dict.fromkeys(match.group(0) for match in _RULE_ID_RE.finditer(business_rules or "")))
    tested = [rule_id for rule_id in rule_ids if re.search(rf"\b{re.escape(rule_id)}\b", rendered_tstc, re.IGNORECASE)]
    missing = [rule_id for rule_id in rule_ids if rule_id not in tested]
    output = Path(out_file).resolve()
    suffix = output.stem.removeprefix("tstc_initial_") or output.stem
    report = {
        "rule_ids": rule_ids,
        "covered_rule_ids": tested,
        "missing_rule_ids": missing,
        "coverage_rate": round((len(tested) / len(rule_ids) * 100) if rule_ids else 100.0, 2),
    }
    report_path = output.parent.parent / "reports" / f"rule_traceability_{suffix}.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

def _prepare_messages(func_text: str,
                      scenarios_text: str,
                      flow_text: str,
                      business_rules: str,
                      roles_text: str,
                      prompt_text: str,
                      include_data: bool = False) -> List[dict]:
    from string import Template
    # Render prompt jinja with plain substitution (prompt itself is Jinja for JSON scaffolding; we inject raw)
    prompt = Template(prompt_text).safe_substitute()
    # We’ll attach the inputs after the JSON marker with fence separators
    data_rule = DATA_RULE
    #print("data rule: ", data_rule)
    rendered = prompt.replace("{{ functional_doc }}", func_text)\
                     .replace("{{ scenario_notes }}", scenarios_text)\
                     .replace("{{ flow }}", flow_text)\
                     .replace("{{ business_rules }}", business_rules)\
                     .replace("{{ roles }}", roles_text)\
                     .replace("{{ data_rule }}", "- " + data_rule)
    return [{"role": "user", "content": rendered}]

def _llm_json(func_text: str,
              scenarios_text: str,
              flow_text: str,
              business_rules: str,
              roles_text: str,
              prompt_text: str,
              llm_provider: Optional[str] = None,
              llm_config_path: Optional[str] = None,
              include_data: bool = False) -> dict:
    client = LLMClient(provider_override=llm_provider, config_path=llm_config_path)

    ctx = llm_start_run(
        agent_name="ts_tc_initial",
        document_type="tstc_initial_json",
        llm_profile=f"{getattr(client,'provider',None)}_{getattr(client,'model',None)}",
        run_configuration={"program": "generate_ts_tc_initial"},
    )

    messages = _prepare_messages(func_text, scenarios_text, flow_text, business_rules, roles_text, prompt_text, include_data=include_data)
    # Use runtime config for temperature if available
    temperature = get_generate_ts_tc_initial_temperature() if _HAS_RUNTIME_CONFIG else 0.0
    resp = client.chat(messages=messages, temperature=temperature)
    content = resp["choices"][0]["message"]["content"]

    # Sanitize potential code fences
    content_str = (content or "").strip()
    if content_str.startswith("```"):
        first_newline = content_str.find("\n")
        if first_newline != -1 and first_newline < 10:
            content_str = content_str[first_newline + 1 :]
        if content_str.endswith("```"):
            content_str = content_str[: content_str.rfind("```")].strip()

    try:
        ppath = llm_log_prompt(
            ctx,
            llm_provider=getattr(client, "provider", None) or "",
            model_name=getattr(client, "model", None),
            messages=messages,
            response_text=content,
            usage=resp.get("usage") if isinstance(resp, dict) else None,
            extra_meta={"program": "generate_ts_tc_initial"},
        )
        llm_update_run(ctx, prompt_file_path=ppath, usage=resp.get("usage") if isinstance(resp, dict) else None)
    except Exception:
        pass

    data = json.loads(content_str)
    data = _replace_literal_newlines(data)
    # Ensure required fields exist
    data.setdefault("use_case_title", "Use Case")
    data.setdefault("scenarios", [])
    return data

def _load_extracted_testdata(project_root, scenario_name):

    json_path = (
        Path(project_root)
        / "locators"
        / f"test_data_extracted_{scenario_name}.json"
    )

    if not json_path.exists():
        print(f"⚠️  Extracted test data file not found at {json_path}")
        return {}

    with open(json_path) as f:
        return json.load(f)

# ----------------------------
# Public entry
# ----------------------------

def generate(functional_path: str,
             scenarios_path: str,
             flow_path: str,
             out_file: str,
             *,
             business_rules: Optional[str] = None,
             roles: Optional[str] = None,
             locator_json_path: Optional[str] = None,
             screens_json_path: Optional[str] = None,
             template_path: Optional[str] = None,
             prompt_path: Optional[str] = None,
             llm_config_path: Optional[str] = None,
             llm_provider: Optional[str] = None,
             include_data: bool = False) -> None:
    func_text = _r(functional_path) or ""
    scenarios_text = _r(scenarios_path) or ""
    flow_text = _r(flow_path) or ""

    global DATA_RULE

    # Inject extracted test data if include_data flag is enabled
    if include_data:
        scenario_name = Path(out_file).stem.replace("tstc_initial_", "")
        project_root = Path(out_file).resolve().parent.parent
        extracted = _load_extracted_testdata(project_root, scenario_name)
        func_text += "\n\nAvailable Test Data:\n"
        func_text += json.dumps(extracted, indent=2)

        DATA_RULE = f"""
    - The "data" field MUST use ONLY the values from the dataset below.
    - NEVER invent sample values.
    - Map dataset keys to UI controls by name similarity.

    Available Test Data:
    {json.dumps(extracted, indent=2)}
    """
    else:
        DATA_RULE = """
    - The "data" field MUST contain descriptive placeholders (never literal values).
    """

    business_rules_text = _r(business_rules) or ""
    roles_text = _r(roles) or ""

    if not prompt_path:
        raise SystemExit("Missing --prompt")
    if not template_path:
        raise SystemExit("Missing --template")

    prompt_text = _r(prompt_path) or ""
    template_text = _r(template_path) or ""




    # 1) get base JSON via LLM
    data = _llm_json(
        func_text,
        scenarios_text,
        flow_text,
        business_rules_text,
        roles_text,
        prompt_text,
        llm_provider=llm_provider,
        llm_config_path=llm_config_path,
        include_data=include_data,
    )

    # 2) optional deterministic enrichment using locator/screens metadata
    locator_json = _load_json(locator_json_path) if locator_json_path else None
    screens_json = _load_json(screens_json_path) if screens_json_path else None
    data = _apply_auto_enrichment_to_scenarios(data, locator_json, screens_json)

    # 2b) Assign deterministic slug tags to all scenarios
    for sc in data.get("scenarios", []):
        if isinstance(sc, dict) and not sc.get("tag"):
            sc["tag"] = _slug_from_title(sc.get("title", ""))

    # 3) render markdown
    out_text = _render_markdown(template_text, data)
    _ensure_dir(Path(out_file))
    Path(out_file).write_text(out_text, encoding="utf-8")
    _write_rule_traceability_report(business_rules_text, out_text, out_file)
    print(f"✅ Wrote {out_file}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--functional", required=True, help="Path to functional document (Markdown)")
    ap.add_argument("--scenarios", required=True, help="Path to scenario notes (plain text)")
    ap.add_argument("--flow", required=True, help="Path to flow (plain text or .md; if a Mermaid diagram is present, it will be parsed as canonical order)")
    # Optional app-level context inputs
    ap.add_argument("--business-rules", required=False, help="Path to business_rules.txt (rules -> AC)")
    ap.add_argument("--roles", required=False, default="roles.txt", help="Path to roles.txt (roles/permissions)")
    ap.add_argument("--out", required=True, help="Output Markdown file, e.g., artifacts/uc_tstc_initial.md")
    ap.add_argument("--template", default="templates/ts_tc_initial.md.jinja", help="Output template path")
    ap.add_argument("--prompt", default="prompts/ts_tc_initial_prompt.jinja", help="LLM prompt template path")
    ap.add_argument(
        "--llm",
        default="openrouter",
        help="LLM provider name (openrouter/openai/azure) OR path to LLM config JSON",
    )
    ap.add_argument("--project", required=False, help="Project root to resolve relative input/artifacts/out paths under this directory")
    ap.add_argument("--include-data", action="store_true", default=False,
                    help="Include literal test data in TSTC steps instead of placeholders")

    # NEW OPTIONAL FLAGS (backward compatible)
    ap.add_argument(
        "--locator",
        required=False,
        help="Optional enriched navigation_locator.json for auto THEN generation",
    )
    ap.add_argument(
        "--screens",
        required=False,
        help="Optional screens.json for field-level hints",
    )
    args = ap.parse_args()

    # Resolve paths
    project_root = Path(args.project).resolve() if args.project else None

    def _resolve(p: Optional[str]) -> Optional[str]:
        if not p:
            return None

        p = p.replace("\\", "/")

        # Already absolute → return as-is
        if Path(p).is_absolute():
            return p

        # If path already starts with the project folder name, DO NOT prefix again
        proj_name = project_root.name if project_root else None
        if proj_name and (p.startswith(proj_name + "/") or p.startswith(proj_name + "\\")):
            resolved = str((project_root.parent / p).resolve())
            return resolved

        # Normal case: prefix project root
        if project_root:
            resolved = str((project_root / p).resolve())
            return resolved

        # fallback
        return p


    functional_p   = _resolve(args.functional) or args.functional
    scenarios_p    = _resolve(args.scenarios) or args.scenarios
    flow_p         = _resolve(args.flow) or args.flow
    out_p          = _resolve(args.out) or args.out
    roles_p        = _resolve(args.roles) if args.roles else None
    business_rules_p = _resolve(args.business_rules) if args.business_rules else None
    locator_p      = _resolve(args.locator) if args.locator else None
    screens_p      = _resolve(args.screens) if args.screens else None

    # LLM config/provider: allow passing config file path to --llm
    llm_provider = None
    llm_config   = None
    if args.llm and Path(args.llm).exists():
        llm_config = _resolve(args.llm)
    else:
        llm_provider = args.llm

    generate(
        functional_path=functional_p,
        scenarios_path=scenarios_p,
        flow_path=flow_p,
        out_file=out_p,
        business_rules=business_rules_p,
        roles=roles_p,
        locator_json_path=locator_p,
        screens_json_path=screens_p,
        template_path=args.template,
        prompt_path=args.prompt,
        llm_config_path=llm_config,
        llm_provider=llm_provider,
        include_data=args.include_data,
    )


if __name__ == "__main__":
    main()
