#!/usr/bin/env python3
"""
Generate enriched Test Scenarios & Test Cases from an initial TS/TC document
plus a navigation locator (full or filtered) using an LLM.

CLI example:

python -m src.generate_ts_tc_enriched \
  --input artifacts/uc001_ts_tc_initial.md \
  --locator slim_context.json \
  --out artifacts/uc001_ts_tc_enriched.md \
  --llm openrouter
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from jinja2 import Template

from .llm_client import LLMClient
from .llm_telemetry import (
    start_run as llm_start_run,
    log_individual_prompt as llm_log_prompt,
    update_run_with_prompt as llm_update_run,
)
from .test_data_utils import _snake_from_alias

# Import runtime configuration
try:
    from .runtime_config import get_generate_ts_tc_enriched_temperature
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

LOGGER = logging.getLogger("mss_qe_chatbot.ts_tc_enriched")


# -------------------------- Utilities --------------------------

def _read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def _read_json(path: Optional[str]) -> Optional[dict]:
    if not path:
        return None
    p = Path(path)
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


# Project-relative path resolution: only prefix paths under input/, artifacts/, or out/
def _resolve_project_path(project: Optional[str], p: Optional[str]) -> Optional[str]:
    if not project or not p:
        return p
    try:
        pp = Path(p)
        if pp.is_absolute():
            return p
    except Exception:
        return p
    ps = str(p).replace("\\", "/").lstrip("./")
    if ps in ("input", "artifacts", "out") or ps.startswith(("input/", "artifacts/", "out/")):
        return str(Path(project) / p)
    return p

def _replace_literal_newlines(obj: Any) -> Any:
    """Recursively replace literal "\\n" sequences in strings with real newlines, and strip extra whitespace."""
    if isinstance(obj, str):
        return obj.replace("\\n", "\n").strip()
    if isinstance(obj, list):
        return [_replace_literal_newlines(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _replace_literal_newlines(v) for k, v in obj.items()}
    return obj


def _parse_title_from_markdown(md_text: str) -> str:
    # Use first non-empty line, strip Markdown leading hashes if present
    for line in (md_text or "").splitlines():
        s = line.strip()
        if not s:
            continue
        return s.lstrip("# ").strip()
    return "Use Case"


def _parse_scenario_titles_from_markdown(md_text: str) -> List[str]:
    """Extract ordered scenario titles from an initial TS/TC markdown.

    Looks for lines of the form ``Test Scenario: <Name>`` and returns the
    ``<Name>`` parts in order. This allows us to carry forward meaningful
    scenario names that were chosen in the initial TS/TC into the enriched
    artefacts, without relying on the LLM to re-name scenarios.
    """

    titles: List[str] = []
    for line in (md_text or "").splitlines():
        s = line.strip()
        m = re.match(r"(?i)^test scenario\s*:\s*(.+)$", s)
        if m:
            titles.append(m.group(1).strip())
    return titles


def _annotate_unresolved_steps(scenarios: list, locator_data: Dict[str, Any]) -> tuple:
    """Annotate steps that cannot be mapped to UI controls with UNRESOLVED markers.

    NEW BEHAVIOR (ASSERT/GENERATE architecture):
    - NEVER delete or skip scenarios.
    - For steps that cannot map to UI controls, add annotation:
        <<UNRESOLVED: missing control for "{step_text}">>
    - Preserve scenario order and family grouping.
    - Goal: Enrichment must NEVER discard test coverage.

    Returns: (annotated_scenarios, unresolved_report)
    """
    locator_pages = locator_data.get("pages", {})
    annotated = []
    unresolved_report = []

    for scenario in scenarios:
        scenario_unresolved = []
        
        for step in scenario.get("steps", []):
            page = step.get("page")
            control_alias = step.get("control_alias")
            step_text = step.get("text", "")

            # Skip page-level steps (no control) - these are fine
            if not control_alias:
                continue

            is_resolved = True
            unresolved_reason = None

            # Check if page exists
            if page not in locator_pages:
                is_resolved = False
                unresolved_reason = f"page '{page}' missing from locator"
            else:
                page_controls = locator_pages[page].get("controls", {})
                if control_alias not in page_controls:
                    is_resolved = False
                    unresolved_reason = f"control '{control_alias}' missing from page '{page}'"
                else:
                    control_data = page_controls[control_alias]
                    locator_value = control_data.get("locator", "")
                    if not isinstance(locator_value, str):
                        is_resolved = False
                        unresolved_reason = f"locator for '{control_alias}' is not a string"
                    else:
                        locator_lower = locator_value.lower().strip()
                        if locator_lower in ["#todo", "todo", "", "tbd", "#tbd"]:
                            is_resolved = False
                            unresolved_reason = f"placeholder locator '{locator_value}' for '{control_alias}'"

            # HARD GUARD: generic ctrl_Input must NOT be used for repeatable/bulk steps
            if control_alias and control_alias.endswith("_ctrl_Input"):
                if any(k in step_text.lower() for k in [
                    "for each", "each selected", "for every", "multiple", "bulk"
                ]):
                    page_controls = locator_pages.get(page, {}).get("controls", {})
                    base = re.sub(r"(_ctrl_Input|_Input)$", "", control_alias)
                    repeatable_fields = [
                        a for a in page_controls.keys()
                        if a.startswith(base) and re.search(r"_\d+$", a)
                    ]

                    # If we have multiple concrete fields, allow downstream expansion
                    if len(repeatable_fields) > 1:
                        step["repeatable"] = True
                        step["repeatable_fields"] = repeatable_fields
                        continue

                    # Otherwise mark unresolved
                    step["unresolved"] = True
                    step["unresolved_reason"] = (
                        "Repeatable intent detected but no field-level locators found"
                    )
                    step["unresolved_annotation"] = (
                        f'<<UNRESOLVED: bulk fields not expanded for "{step_text}">>'
                    )
                    continue

            # Mark step as unresolved if needed
            if not is_resolved:
                step["unresolved"] = True
                step["unresolved_reason"] = unresolved_reason
                # Add source tracking for enhanced reporting
                step["unresolved_source"] = {
                    "pipeline_step": "generate_ts_tc_enriched",
                    "detection_type": "locator_validation",
                    "description": "Step could not be mapped to UI control during TS/TC enrichment"
                }
                # Add annotation to step text
                annotation = f'<<UNRESOLVED: missing control for "{step_text}">>'
                step["unresolved_annotation"] = annotation
                scenario_unresolved.append({
                    "step_text": step_text,
                    "page": page,
                    "control_alias": control_alias,
                    "reason": unresolved_reason,
                    "unresolved_source": step["unresolved_source"]
                })

        # Always keep the scenario
        annotated.append(scenario)

        if scenario_unresolved:
            unresolved_report.append({
                "scenario": scenario.get("title", "Unknown"),
                "unresolved_steps": scenario_unresolved
            })

    return annotated, unresolved_report

def _expand_repeatable_steps(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deterministically expand repeatable UI steps into concrete field-level steps.

    Example:
      "Enter details for each selected fund"
      →
      fill fund_name_1
      fill fund_amount_1
      fill fund_name_2
      fill fund_amount_2
    """

    scenarios = data.get("scenarios") or []

    for sc in scenarios:
        new_steps = []
        for step in sc.get("steps", []):
            if step.get("repeatable") and step.get("repeatable_fields"):
                page = step.get("page")
                action = step.get("action", "fill")
                data_key = step.get("data")

                for field_alias in step["repeatable_fields"]:
                    new_steps.append({
                        "page": page,
                        "action": action,
                        "control_alias": field_alias,
                        "data": data_key,
                        "expanded_from": step.get("text"),
                    })
            else:
                new_steps.append(step)

        sc["steps"] = new_steps

    return data


def _filter_scenarios_by_locator(scenarios: list, locator_data: Dict[str, Any]) -> tuple:
    """Filter scenarios based on locator coverage.

    DEPRECATED: This function now delegates to _annotate_unresolved_steps.
    For backwards compatibility, it returns (all_scenarios, []) when --no-filter is used,
    or applies the new annotation-based approach.

    NEW BEHAVIOR:
    - NEVER delete or skip scenarios.
    - Annotate unresolved steps instead of filtering them out.
    - Preserve all test coverage.

    Returns: (kept_scenarios, removed_scenarios)
    """
    # Use the new annotation approach - never remove scenarios
    annotated, unresolved_report = _annotate_unresolved_steps(scenarios, locator_data)
    
    # Log unresolved steps as warnings
    for report in unresolved_report:
        scenario_name = report.get("scenario", "Unknown")
        unresolved_steps = report.get("unresolved_steps", [])
        print(
            f"⚠️  Scenario '{scenario_name}' has {len(unresolved_steps)} unresolved step(s):"
        )
        for step in unresolved_steps:
            print(f"   - {step.get('step_text', 'Unknown')}: {step.get('reason', 'Unknown reason')}")
    
    # Return all scenarios - never filter
    return annotated, []


def _normalize_step_data_labels(data: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize step.data so it is a clean semantic key for downstream tools.

    Behaviour:
      * Strip any leading "data:" prefixes that the LLM may have inlined
        (e.g. "data: valid_username" or "data: data: valid_username").
      * For *numeric* values on input controls (fill/select/selectoption),
        replace the literal number with a semantic key derived from the
        control alias, de-noising the page prefix when present.

    This keeps the design application-agnostic while making sure that:
      - gherkin_from_tstc.py sees stable data keys like "amount", "tenure",
        "valid_username" instead of raw numbers or "data: ..." fragments.
      - testdata_binder.py can reliably parse labels via ``data: <key>`` and
        look them up in ``test_data_extracted_<Scenario>.json``.
    """

    scenarios = data.get("scenarios") or []

    for sc in scenarios:
        for step in sc.get("steps", []) or []:
            raw = step.get("data")
            if raw is None:
                continue

            # 1) Convert to string and strip any leading "data:" prefixes that
            #    the LLM may have inlined inside the value itself.
            if isinstance(raw, (int, float)):
                raw_str = str(raw)
            else:
                raw_str = str(raw)

            cleaned = re.sub(r"(?i)^\s*(?:data:\s*)+", "", raw_str).strip()

            # If we stripped everything, drop the data field entirely.
            if not cleaned:
                step.pop("data", None)
                continue

            # Domain-specific correction: occasionally the LLM will pair a
            # positive-path description like "valid transfer amount" with a
            # failure-oriented label such as "amount_exceeding_daily_limit".
            # Normalise that combination back to a plain "amount" label so
            # the successful scenario isn't described using an "exceeding" key.
            step_text = (step.get("text") or "").lower()
            if "valid transfer amount" in step_text and "amount_exceeding" in cleaned:
                cleaned = "amount"

            # Commit the cleaned value first so non-numeric identifiers like
            # "receiver_id" or "valid_username" are always normalized.
            step["data"] = cleaned

            # 2) Optionally remap *numeric* literals for input controls to a
            #    semantic key derived from the control alias.
            action = (step.get("action") or "").lower()
            if action not in ("fill", "select", "selectoption"):
                continue

            # Only rewrite purely numeric data; semantic identifiers stay as-is.
            if not re.fullmatch(r"\d+(?:\.\d+)?", cleaned):
                continue

            alias = (step.get("control_alias") or "").strip()
            if not alias:
                # No alias → keep the numeric string as-is.
                continue

            page = (step.get("page") or "").strip()
            alias_for_key = alias

            # Many aliases are of the form "LoanApplicationPage_txt_Amount".
            # If the alias starts with the page name, strip that prefix so that
            # _snake_from_alias focuses on the field part (e.g. "txt_Amount").
            if page and alias_for_key.lower().startswith(page.lower()):
                alias_for_key = alias_for_key[len(page) :]
                alias_for_key = re.sub(r"^[\._\-\s]+", "", alias_for_key)

            base = _snake_from_alias(alias_for_key) or "data"

            # We intentionally do *not* append a "_caseN" suffix here. The same
            # semantic key (e.g. "amount", "tenure") can be reused across
            # scenarios; testdata_binder and gherkin_from_tstc deduplicate keys
            # where needed.
            step["data"] = base

    return data


def _align_step_data_labels_with_extracted(
    data: Dict[str, Any], extracted: Optional[Dict[str, Any]]
) -> Dict[str, Any]:
    """Align step.data keys with the keys that actually exist in extracted test data.

    Motivation
    -----------
    The LLM sometimes invents new semantic labels such as
    "source_account_id", "destination_account_id", "valid_transfer_amount",
    etc., even though the extracted test data already contains suitable keys
    like "receiver_id", "amount", "username", "password".

    This helper performs a *conservative* remapping so that downstream tools
    (gherkin_from_tstc, testdata_binder) see data keys that are actually
    present in test_data_extracted_<Scenario>.json. Rules:

      * If step.data already matches a key in ``extracted``, it is left
        untouched.
      * If "receiver_id" exists in extracted and step.data is one of a small
        set of account-like variants ("source_account_id",
        "destination_account_id", "source_account", "destination_account"),
        we remap to "receiver_id". This captures the TransferFunds case where
        the UI only has a receiver field and the source account is implicit.
      * Otherwise, we apply a light-weight suffix/prefix heuristic: if a label
        ends with an existing key name (or vice versa), we map it to that key.
        Example: "valid_username" -> "username", "valid_password" ->
        "password", "valid_transfer_amount" -> "amount".

    The heuristics are intentionally narrow so we avoid surprising mappings in
    unrelated projects or scenarios.
    """

    if not extracted or not isinstance(extracted, dict):
        return data

    available_keys = [str(k) for k in extracted.keys()]
    if not available_keys:
        return data

    # Also index *string values* so that when the LLM uses concrete examples
    # (e.g. "sesha", "nathan") as labels we can map them back to semantic
    # keys ("username", "password").
    value_to_keys: Dict[str, List[str]] = {}
    for k, v in extracted.items():
        if isinstance(v, str):
            sval = v.strip()
            if not sval:
                continue
            kl = k if isinstance(k, str) else str(k)
            value_to_keys.setdefault(sval.lower(), []).append(kl)

    scenarios = data.get("scenarios") or []

    for sc in scenarios:
        steps = sc.get("steps", []) or []
        for step in steps:
            if not isinstance(step, dict):
                continue
            raw = step.get("data")
            if not isinstance(raw, str):
                continue

            label = raw.strip()
            if not label:
                continue

            # Already a known key – keep as-is.
            if label in available_keys:
                continue

            lower = label.lower()

            # Value-to-key remap: if the label matches a concrete example value
            # in extracted test data (e.g. "sesha"), replace it with the
            # corresponding key (e.g. "username"). This keeps the enriched
            # TSTC and downstream artefacts application-agnostic.
            vk_candidates = value_to_keys.get(lower)
            if vk_candidates:
                step["data"] = vk_candidates[0]
                continue

            # Special-case mapping for account identifiers when we *only* have
            # a receiver_id in extracted test data. This prevents the LLM from
            # drifting into separate source/destination account keys when the
            # UI exposes just a single receiver field.
            if "receiver_id" in available_keys and lower in {
                "source_account_id",
                "destination_account_id",
                "source_account",
                "destination_account",
            }:
                step["data"] = "receiver_id"
                continue

            # Special-case mapping for "amount_exceeding_*" style labels when
            # extracted test data exposes multiple numeric amount variants.
            #
            # In TransferFunds, extracted data often looks like:
            #   {"amount": 5, "amount_2": 1000, ...}
            # where the second amount represents an exceeding/overflow case.
            # When the label clearly mentions "exceed", prefer amount_2 (or
            # another amount_* key) so negative-path scenarios bind to the
            # larger value.
            if "amount" in lower and "exceed" in lower:
                preferred: Optional[str] = None
                if "amount_2" in available_keys:
                    preferred = "amount_2"
                else:
                    for k in available_keys:
                        if k.startswith("amount_"):
                            preferred = k
                            break
                if not preferred and "amount" in available_keys:
                    preferred = "amount"
                if preferred:
                    step["data"] = preferred
                    continue

            # Generic, conservative heuristic: if the label ends with a known
            # key (or the key ends with the label), treat them as the same.
            # This safely handles cases like "valid_username" → "username" and
            # "valid_password" → "password" without overfitting.
            mapped: Optional[str] = None
            for key in available_keys:
                kl = key.lower()
                if lower.endswith(kl) or kl.endswith(lower):
                    mapped = key
                    break

            if mapped:
                step["data"] = mapped

    return data


def _inject_navigation_steps(data: Dict[str, Any], locator_data: Dict[str, Any]) -> Dict[str, Any]:
    """Ensure navigation events between pages are explicit in TS/TC.

    For each scenario, when the page changes from A to B and the navigation
    locator has a *unique* control on A whose transition leads to B, insert an
    explicit navigation step:

        [A | click | <control_alias> | data: go_to_<normalized_B>]

    This is done purely from the navigation graph (page → transitions → to)
    and existing step structure; no app-specific names are used.
    """
    pages = locator_data.get("pages", {}) or {}
    if not pages:
        return data

    # Build mapping: (page_from, page_to) -> list[control_alias]
    edges: Dict[tuple, list] = {}
    for page_name, p_data in pages.items():
        controls = p_data.get("controls", {}) or {}
        for alias, meta in controls.items():
            for t in meta.get("transitions", []) or []:
                to_p = t.get("to")
                if isinstance(to_p, str) and to_p:
                    edges.setdefault((page_name, to_p), []).append(alias)

    scenarios = data.get("scenarios") or []
    from .test_data_utils import _snake_from_alias  # local import to avoid cycles

    for sc in scenarios:
        steps = sc.get("steps") or []
        if not steps or len(steps) < 2:
            continue

        new_steps: list = []
        for idx, step in enumerate(steps):
            new_steps.append(step)
            if idx == len(steps) - 1:
                continue

            page_a = (step.get("page") or "").strip()
            next_step = steps[idx + 1]
            page_b = (next_step.get("page") or "").strip()

            if not page_a or not page_b or page_a == page_b:
                continue

            candidates = edges.get((page_a, page_b), [])
            # Only auto-insert when there is exactly one candidate control.
            if len(candidates) != 1:
                continue

            ctrl_alias = candidates[0]

            # Skip if scenario already has an explicit click on this control.
            already = False
            for s in steps:
                same_page = (s.get("page") or "").strip() == page_a
                same_alias = (s.get("control_alias") or "").strip() == ctrl_alias
                action = (s.get("action") or "").lower()
                if same_page and same_alias and action in ("click", "press", "tap"):
                    already = True
                    break
            if already:
                continue

            label = _snake_from_alias(page_b) or page_b
            nav_step = {
                "page": page_a,
                "action": "click",
                "control_alias": ctrl_alias,
                "data": f"go_to_{label}",
            }
            new_steps.append(nav_step)

        sc["steps"] = new_steps

    return data


def _inject_accordion_gridrow_steps(data: Dict[str, Any], locator_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Inject accordion and gridRowMenuAction steps before menuitem clicks that require them.
    
    Pattern: If a scenario has a click on mnu_* that is part of an action menu (like actions-menu),
    and the page has an accordion (acc_*) and gridRowAction control, insert them before the menuitem click.
    
    This handles the case where the LLM enrichment doesn't correctly generate the prerequisite steps.
    """
    pages = locator_data.get("pages", {}) or {}
    
    # Build a map of pages that have accordion + gridRowAction + menuitems
    page_action_menus: Dict[str, Dict[str, Any]] = {}
    for page_name, p_data in pages.items():
        controls = p_data.get("controls", {}) or {}
        
        # Find accordion, gridRowAction, and action menu items
        accordions = [k for k, v in controls.items() if v.get("type") == "Accordion"]
        grid_row_actions = [k for k, v in controls.items() if v.get("actionType") == "gridRowMenuAction"]
        
        if accordions and grid_row_actions:
            # Get the menu ID from the gridRowAction
            for gra in grid_row_actions:
                menu_id = controls[gra].get("menuId", "")
                if menu_id:
                    page_action_menus[page_name] = {
                        "accordion": accordions[0],  # Use first accordion
                        "gridRowAction": gra,
                        "menuId": menu_id,
                    }
    
    if not page_action_menus:
        return data
    
    scenarios = data.get("scenarios") or []
    
    for sc in scenarios:
        steps = sc.get("steps") or []
        if not steps:
            continue
        
        new_steps: list = []
        injected_for_scenario = False  # Only inject once per scenario
        
        for step in steps:
            page = (step.get("page") or "").strip()
            control_alias = (step.get("control_alias") or "").strip()
            action = (step.get("action") or "").lower()
            
            # Check if this is a menuitem click that needs prerequisite steps
            if (action == "click" and 
                control_alias.startswith(f"{page}_mnu_") and 
                page in page_action_menus and
                not injected_for_scenario):
                
                menu_info = page_action_menus[page]
                
                # Check if this menuitem could be from the action menu
                # (heuristic: action menu items usually have action-related names)
                menu_item_name = control_alias.replace(f"{page}_mnu_", "").lower()
                action_keywords = ["initiate", "redeem", "request", "view", "edit", "delete", "action", "submit"]
                
                if any(kw in menu_item_name for kw in action_keywords):
                    # Check if accordion and gridRowAction steps are already in the scenario
                    has_accordion = any(
                        s.get("control_alias") == menu_info["accordion"] 
                        for s in steps
                    )
                    has_grid_row = any(
                        s.get("control_alias") == menu_info["gridRowAction"] 
                        for s in steps
                    )
                    
                    if not has_accordion:
                        # Inject accordion click
                        accordion_step = {
                            "page": page,
                            "action": "click",
                            "control_alias": menu_info["accordion"],
                            "text": f"Expand accordion to access grid rows",
                        }
                        new_steps.append(accordion_step)
                    
                    if not has_grid_row:
                        # Inject gridRowMenuAction
                        grid_row_step = {
                            "page": page,
                            "action": "gridRowMenuAction",
                            "control_alias": menu_info["gridRowAction"],
                            "data": "<targetRow>",
                            "text": f"Open row action menu",
                        }
                        new_steps.append(grid_row_step)
                    
                    injected_for_scenario = True
            
            new_steps.append(step)
        
        sc["steps"] = new_steps
    
    return data


# -------------------------- LLM enrichment --------------------------

def _strip_code_fences(text: str) -> str:
    s = (text or "").strip()
    if s.startswith("```"):
        # remove leading ```<lang> (optional)
        first_nl = s.find("\n")
        if first_nl != -1 and first_nl < 10:
            s = s[first_nl + 1 :]
        # remove trailing ```
        if s.endswith("```"):
            s = s[: s.rfind("```")].strip()
    return s

def _sanitize_json_like(text: str) -> str:
    """
    Make a best-effort to convert semi-JSON into strict JSON:
    - replace smart quotes with straight quotes
    - escape raw newlines inside quotes
    - remove trailing commas before } or ]
    - collapse stray control chars
    """
    s = text

    # 1) normalize quotes (smart → straight)
    s = s.replace("“", "\"").replace("”", "\"").replace("‘", "'").replace("’", "'")

    # 2) remove BOM / control chars that often sneak in
    s = s.replace("\ufeff", "")

    # 3) remove trailing commas like ", }" or ", ]"
    s = re.sub(r",\s*([}\]])", r"\1", s)

    # 4) ensure newlines inside quoted strings are escaped
    out = []
    in_str = False
    esc = False
    quote_ch = None
    for ch in s:
        if in_str:
            if esc:
                out.append(ch)
                esc = False
            elif ch == "\\":
                out.append(ch)
                esc = True
            elif ch == quote_ch:
                out.append(ch)
                in_str = False
                quote_ch = None
            elif ch == "\n":
                out.append("\\n")
            elif ch == "\r":
                out.append("\\r")
            else:
                out.append(ch)
        else:
            out.append(ch)
            if ch in ('"', "'"):
                in_str = True
                quote_ch = ch
    s = "".join(out)

    # 5) if quotes ended unbalanced, close the last one
    if in_str and quote_ch:
        s += quote_ch

    return s

def _llm_enrich(initial_markdown: str,
                locator_json: str,
                *,
                prompt_path: str,
                llm_config_path: str,
                llm_provider: Optional[str] = None,
                extracted: Optional[dict] = None) -> Dict[str, Any]:
    client = LLMClient(llm_config_path, provider_override=llm_provider)

    prompt_t = Template(Path(prompt_path).read_text(encoding="utf-8"))
    prompt = prompt_t.render(
        initial_ts_tc=initial_markdown,
        locator_json=locator_json,
        # MINIMAL CHANGE: include extracted test data (if any)
        extracted_test_data_json=json.dumps(extracted or {}, indent=2, ensure_ascii=False),
        enrichment_rules="""
                MANDATORY:
                - Repeatable phrases MUST expand to field-level steps
                - NEVER use *_ctrl_Input for bulk actions
                - Use locator controls deterministically
                """
    )

    # Telemetry run
    ctx = llm_start_run(
        agent_name="ts_tc_enriched",
        document_type="test_scenarios_cases_enriched",
        llm_profile=f"{getattr(client, 'provider', 'provider')}_{getattr(client, 'model', 'model')}",
        run_configuration={"folder": os.getcwd(), "prompt_path": str(Path(prompt_path).resolve())},
    )

    messages = [{"role": "user", "content": prompt}]
    # Use runtime config for temperature if available
    temperature = get_generate_ts_tc_enriched_temperature() if _HAS_RUNTIME_CONFIG else 0.2
    resp = client.chat(messages=messages, temperature=temperature)
    raw_content = resp["choices"][0]["message"]["content"]

    # Telemetry: persist prompt + response similar to generate_ts_tc_initial.py
    try:
        prompt_file_path = llm_log_prompt(
            ctx,
            llm_provider=getattr(client, "provider", None) or "",
            model_name=getattr(client, "model", None),
            messages=messages,
            response_text=raw_content,
            usage=resp.get("usage") if isinstance(resp, dict) else None,
            extra_meta={"program": "generate_ts_tc_enriched"},
        )
        llm_update_run(
            ctx,
            prompt_file_path=prompt_file_path,
            usage=resp.get("usage") if isinstance(resp, dict) else None,
        )
    except Exception:
        pass


    # 0) persist raw for debugging
    debug_dir = Path("logs"); debug_dir.mkdir(parents=True, exist_ok=True)
    (debug_dir / "ts_tc_enriched_raw.txt").write_text(raw_content or "", encoding="utf-8")

    # 1) strip code fences early
    content_str = _strip_code_fences(raw_content)

    # 2) helper: extract root JSON block
    def _extract_root_json(text: str) -> str | None:
        start = text.find("{")
        if start == -1:
            return None
        depth = 0
        in_str = None
        esc = False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == in_str:
                    in_str = None
            else:
                if ch in ('"', "'"):
                    in_str = ch
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        return text[start : i + 1]
        return None

    # 3) staged parsing with progressive sanitization
    candidates: list[str] = []
    candidates.append(content_str)
    root = _extract_root_json(content_str)
    if root:
        candidates.append(root)
    candidates.append(_sanitize_json_like(root or content_str))

    last_err = None
    for idx, c in enumerate(candidates, 1):
        try:
            data = json.loads(c)
            # success, persist the parsed variant for debugging if not the first
            if idx > 1:
                (debug_dir / f"ts_tc_enriched_parsed_variant_{idx}.json").write_text(c, encoding="utf-8")
            # clean literal "\n" into real newlines
            data = _replace_literal_newlines(data)
            return data
        except Exception as e:
            last_err = e
            # store the failing variant for quick inspection
            (debug_dir / f"ts_tc_enriched_failed_variant_{idx}.txt").write_text(c, encoding="utf-8")

    # 4) last-resort fallback: return a minimal structure rather than crash
    print(f"⚠️  Could not parse LLM JSON (returning minimal scaffold): {last_err}", file=sys.stderr)
    return {
        "use_case_title": _parse_title_from_markdown(initial_markdown),
        "roles": [],
        "scenarios": []
    }


def _enrich_message_alias_thens(data: Dict[str, Any], locator_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Post-process enriched TS/TC JSON to add deterministic THEN expectations for
    UI messages using aliases from enriched locator JSON.

    Rules (app-agnostic, backward compatible):
      - If expected messages exist and matching synthetic controls are present on the same page,
        emit THEN steps referencing the alias (no hardcoded UI text).
      - If no alias found, fallback to page-level visibility expectation.
      - Existing THEN steps from LLM are preserved; we only add missing ones.
    """
    pages = locator_data.get("pages") or {}
    if not isinstance(pages, dict):
        return data

    def _collect_page_message_aliases(page_obj: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        out: Dict[str, Dict[str, Any]] = {}
        controls = page_obj.get("controls") or page_obj.get("locators") or {}
        if not isinstance(controls, dict):
            return out
        for alias, cmeta in controls.items():
            if not isinstance(cmeta, dict):
                continue
            ftype = (cmeta.get("fieldType") or "").lower()
            if ftype not in ("message", "popup", "error") and not re.match(r"^(msg_|popup_|err_)", alias):
                continue
            text_val = cmeta.get("messageText") or cmeta.get("popupMessage") or cmeta.get("label") or alias
            nk = _norm_key(str(text_val))
            if nk and nk not in out:
                out[nk] = {"alias": alias, "fieldType": ftype or ("popup" if alias.startswith("popup_") else "message")}
        return out

    page_message_maps: Dict[str, Dict[str, Dict[str, Any]]] = {
        pname: _collect_page_message_aliases(pobj)
        for pname, pobj in pages.items()
        if isinstance(pobj, dict)
    }

    scenarios = data.get("scenarios") or []
    if not isinstance(scenarios, list):
        return data

    for sc in scenarios:
        if not isinstance(sc, dict):
            continue

        page_name = sc.get("page") or sc.get("screen") or ""
        if not page_name:
            steps = sc.get("steps") or []
            if isinstance(steps, list):
                for st in reversed(steps):
                    if isinstance(st, dict) and st.get("page"):
                        page_name = st.get("page")
                        break

        msg_map = page_message_maps.get(page_name, {}) if page_name else {}
        expectations = sc.get("expectations") or {}
        exp_msgs = []
        if isinstance(expectations, dict):
            exp_msgs = expectations.get("expected_messages") or expectations.get("expectedErrors") or []
        if not isinstance(exp_msgs, list):
            exp_msgs = []

        norm_msgs: List[str] = []
        for m in exp_msgs:
            if isinstance(m, dict):
                txt = m.get("messageText") or m.get("text") or ""
            else:
                txt = str(m)
            if txt:
                norm_msgs.append(txt)

        msg_thens: List[str] = []
        for txt in norm_msgs:
            nk = _norm_key(txt)
            alias_meta = msg_map.get(nk)
            if alias_meta:
                alias = alias_meta["alias"]
                ftype = (alias_meta.get("fieldType") or "message").lower()
                if ftype == "popup":
                    msg_thens.append(f'Then popup message "{alias}" should be displayed')
                elif ftype == "error":
                    msg_thens.append(f'Then inline validation error should be shown for "{alias}"')
                else:
                    msg_thens.append(f'Then page message "{alias}" should be shown')
            else:
                if page_name:
                    msg_thens.append(f'Then "{page_name}" page should be visible')

        if msg_thens:
            sc.setdefault("then", [])
            if isinstance(sc["then"], list):
                existing = {_normalize(x) for x in sc["then"] if isinstance(x, str)}
                for t in msg_thens:
                    if _normalize(t) not in existing:
                        sc["then"].append(t)

    return data


def _norm_key(s: str) -> str:
    return re.sub(r"\W+", " ", (s or "").strip()).lower()


def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip()).lower()


def _slug_from_title(title: str) -> str:
    """Convert a scenario title to a stable @scenario_ slug tag.

    Example: 'User Login with Valid Credentials' -> '@scenario_user_login_valid_credentials'
    """
    slug = re.sub(r"[^a-z0-9]+", "_", (title or "").strip().lower())
    slug = slug.strip("_")
    return f"@scenario_{slug}"

# -------------------------- Main generation --------------------------

def generate(input_file: str,
             locator: str,
             out_file: str,
             *,
             template_path: str = "templates/ts_tc_enriched.md.jinja",
             prompt_path: str = "prompts/ts_tc_enriched_prompt.jinja",
             llm_config_path: str = "config/llm_config.json",
             llm_provider: Optional[str] = None,
             filter_untestable: bool = True,
             extracted_test_data_path: Optional[str] = None,
             project_root: Optional[str] = None) -> None:

    initial_md = _read_text(input_file)
    title_guess = _parse_title_from_markdown(initial_md)
    initial_scenario_titles = _parse_scenario_titles_from_markdown(initial_md)
    locator_raw_text = _read_text(locator)
    locator_data = json.loads(locator_raw_text)

    # Minify locator JSON for LLM prompt to avoid blowing context/token limits
    try:
        simplified_pages = {}
        for p, pdata in locator_data.get("pages", {}).items():
            ctrls = {}
            for cname, cdata in pdata.get("controls", {}).items():
                ctrls[cname] = {
                    "type": cdata.get("type", "Control"),
                    "dataType": cdata.get("dataType"),
                    "fieldKey": cdata.get("fieldKey"),
                }
            simplified_pages[p] = {"controls": ctrls}
        locator_prompt_json = json.dumps({"pages": simplified_pages}, indent=2)
    except Exception:
        locator_prompt_json = locator_raw_text

    # MINIMAL CHANGE: auto-detect test_data_extracted_<Scenario>.json if not provided.
    # Prefer the Inspect/Model output under <project>/locators/, but also
    # support legacy layouts that used <project>/test_data/.
    extracted = None
    if not extracted_test_data_path and project_root:
        stem = Path(input_file).stem  # e.g., "tstc_initial_TransferFunds"
        scenario = stem.replace("tstc_initial_", "") if stem.startswith("tstc_initial_") else stem
        project_root_path = Path(project_root)
        candidates = [
            project_root_path / "locators" / f"test_data_extracted_{scenario}.json",
            project_root_path / "test_data" / f"test_data_extracted_{scenario}.json",
        ]
        for candidate in candidates:
            if candidate.exists():
                extracted_test_data_path = str(candidate)
                break

    if extracted_test_data_path:
        extracted = _read_json(extracted_test_data_path)

    data = _llm_enrich(
        initial_markdown=initial_md,
        locator_json=locator_prompt_json,
        prompt_path=prompt_path,
        llm_config_path=llm_config_path,
        llm_provider=llm_provider,
        extracted=extracted,   # <--- MINIMAL CHANGE: flow to LLM
    )

    # Ensure required fields exist
    data.setdefault("use_case_title", title_guess)
    data.setdefault("scenarios", [])
    data.setdefault("roles", [])

    # Carry forward scenario titles from the initial TS/TC when available so
    # the same meaningful names propagate through enriched TSTC, workflow,
    # Gherkin and POM generation. Also assign deterministic slug tags so the
    # MCP server can reliably identify individual scenarios by tag.
    if initial_scenario_titles:
        for idx, sc in enumerate(data.get("scenarios") or []):
            if not isinstance(sc, dict):
                continue
            if idx < len(initial_scenario_titles):
                sc["title"] = initial_scenario_titles[idx]
            # Always overwrite tag to stay consistent with the final title.
            sc["tag"] = _slug_from_title(sc.get("title", ""))
    else:
        # No titles to carry forward, still ensure every scenario has a tag.
        for sc in data.get("scenarios") or []:
            if isinstance(sc, dict) and not sc.get("tag"):
                sc["tag"] = _slug_from_title(sc.get("title", ""))

    # Keep extracted as examples for downstream use
    if extracted is not None:
        data["examples"] = extracted

    # Normalize variable test data so that repeated numeric values for the same
    # field are expressed as semantic keys (e.g., amount_case1, amount_case2),
    # and align the labels the LLM used with keys that actually exist in
    # extracted test data.
    data = _normalize_step_data_labels(data)
    if extracted is not None:
        data = _align_step_data_labels_with_extracted(data, extracted)

    # locator_data is already loaded from full locator_raw_text

    # ASSERT phase: annotate unresolved & detect repeatable intent
    annotated, _ = _annotate_unresolved_steps(
        data.get("scenarios", []),
        locator_data
    )
    data["scenarios"] = annotated

    # OPTION A: deterministic expansion of bulk steps
    data = _expand_repeatable_steps(data)


    # Inject explicit navigation steps based on navigation locator graph.
    data = _inject_navigation_steps(data, locator_data)

    # Inject accordion and gridRowAction steps before menuitem clicks from action menus
    data = _inject_accordion_gridrow_steps(data, locator_data)

    # Add deterministic THEN expectations from message aliases
    data = _enrich_message_alias_thens(data, locator_data)

    # Filter scenarios to only keep those with available controls
    if filter_untestable:
        original_count = len(data.get("scenarios", []))
        kept_scenarios, removed_scenarios = _filter_scenarios_by_locator(
            data.get("scenarios", []),
            locator_data
        )

        if removed_scenarios:
            print(f"⚠️  Filtered out {len(removed_scenarios)} untestable scenario(s) with missing controls:")
            for r in removed_scenarios:
                print(f"   - '{r['scenario']}': missing {', '.join(r['missing'])}")
            print(f"ℹ️  Kept {len(kept_scenarios)} of {original_count} scenarios")

        data["scenarios"] = kept_scenarios

    tmpl = Template(Path(template_path).read_text(encoding="utf-8"))
    out_text = tmpl.render(**data)
    # Collapse excessive blank lines (3+ -> 2)
    out_text = re.sub(r"\n{3,}", "\n\n", out_text)

    Path(out_file).write_text(out_text, encoding="utf-8")
    print(f"✅ Wrote {out_file}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Path to initial TS/TC markdown file (output of generate_ts_tc_initial)")
    ap.add_argument("--locator", required=True, help="Path to navigation locator JSON (slim_context.json or navigation_locator.json)")
    ap.add_argument("--out", required=True, help="Output markdown file for enriched TS/TC")
    ap.add_argument("--template", default="templates/ts_tc_enriched.md.jinja", help="Output template path")
    ap.add_argument("--prompt", default="prompts/ts_tc_enriched_prompt.jinja", help="LLM prompt template path")
    ap.add_argument(
        "--llm",
        default="openrouter",
        help="LLM provider name (openrouter/openai/azure) OR path to LLM config JSON",
    )
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    ap.add_argument(
        "--no-filter",
        action="store_true",
        help="Disable filtering of untestable scenarios (keep all scenarios even if controls are missing)",
    )
    # MINIMAL CHANGE: allow explicit extracted test data
    ap.add_argument(
        "--extracted-test-data",
        required=False,
        help="Optional path to test_data_extracted_<Scenario>.json. If omitted, auto-detected from --project and --input.",
    )
    args = ap.parse_args()

    # Interpret --llm: provider name OR config path
    llm_arg = args.llm or "openrouter"
    if os.path.exists(llm_arg) or llm_arg.lower().endswith(".json"):
        llm_config = llm_arg
        llm_provider = None
    else:
        llm_config = "config/llm_config.json"
        llm_provider = llm_arg

    # Resolve project-relative paths for input/artifacts/out folders
    project = getattr(args, "project", None)
    input_p = _resolve_project_path(project, args.input)
    locator_p = _resolve_project_path(project, args.locator)
    out_p = _resolve_project_path(project, args.out)

    return generate(
        input_file=input_p,
        locator=locator_p,
        out_file=out_p,
        template_path=args.template,
        prompt_path=args.prompt,
        llm_config_path=llm_config,
        llm_provider=llm_provider,
        filter_untestable=not args.no_filter,
        extracted_test_data_path=args.extracted_test_data,
        project_root=project,
    )


if __name__ == "__main__":
    main()
