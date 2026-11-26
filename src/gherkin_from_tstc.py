#!/usr/bin/env python3
# TODO(architecture-alignment): This generator has NOT been migrated to the
# canonical step vocabulary in <project>/src/steps/generic.steps.ts. It may
# emit step text that has no matching step definition — `I navigate on …`,
# `I expect_visible …`, `I expect_text …`, `I hover …` (canonical is
# `I hover over …`), `I click by text …`, `I select MUI option …`,
# `I click grid row menu …`, `I select radio …`.
#
# The active feature-generation path in src/e2e_workflow_orchestrator.py is
# src/gherkin_from_workflow.py, which has been migrated (canonical vocab,
# `Given I am on "<page>" page` prelude, `# SKIPPED:` comments for actions
# without a canonical step, fieldKey precedence over legacy alias).
#
# If you wire this generator back into a pipeline, port the canonical-
# vocabulary mapping from gherkin_from_workflow.py first.
"""
gherkin_from_tstc.py  (Option A - Canonical, App-Agnostic)

Deterministically converts enriched TSTC markdown to *valid Gherkin* feature files.

Inputs (defaults are project-relative):
  --project          : project root (required for defaults)
  --scenario-suffix  : scenario suffix (e.g., TransferFunds) (required)
  --tstc             : enriched tstc md path
                        default: <project>/tstc/tstc_enriched_<suffix>.md
  --workflow-dir     : optional directory containing *.workflow.json for enrichment
                        default: <project>/workflows
  --locator          : optional slim_locator file (not required for Option A output)
                        default: <project>/locators/slim_locator_<suffix>.json
  --out              : output .feature file
                        default: <project>/features/tstc_enriched_<suffix>.feature
  --template         : optional jinja template for feature output
                        default: templates/gherkin_from_tstc_feature.jinja
  --prompt           : optional LLM prompt for refinement
                        default: prompts/gherkin_from_tstc_feature_prompt.jinja
  --llm              : none | openrouter | openai | azure (default none)
  --debug            : verbose diagnostics

Option A Canonical Step Sentences (deterministic):
  navigate:
    Given I navigate on "LoginPage"
  click:
    When I click "ctrl_Login" on "LoginPage"
  fill/select:
    When I fill "<amount_case1>" into "txt_Amount" on "TransferPage"
  verify (expect_visible/expectText/implicit verify outcomes):
    Then I expect_visible "lnk_Dashboard" on "DashboardPage"
    Then I expect_visible on "DashboardPage"          # if no control

This canonical style is intentionally automation-friendly and maps directly
to POM Pages registry.

"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from jinja2 import Environment, BaseLoader
except Exception:  # pragma: no cover
    Environment = None  # type: ignore

# LLM usage mirroring generate_ts_tc_initial.py style (no llm-model / llm-config param)
try:
    from llm_client import LLMSyncClient  # type: ignore
    from llm_logging import llm_start_run, llm_log_prompt, llm_update_run  # type: ignore
except Exception:
    LLMSyncClient = None
    llm_start_run = llm_log_prompt = llm_update_run = None


# ----------------------------
# Helpers
# ----------------------------

def read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8")

def read_json(p: Path) -> Dict:
    try:
        return json.loads(read_text(p))
    except Exception:
        return {}

def ensure_parent(p: Path) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)

def resolve_under_project(project: Path, maybe_rel: Optional[str]) -> Optional[Path]:
    if not maybe_rel:
        return None
    p = Path(maybe_rel)
    if p.is_absolute():
        return p
    # avoid double project prefix if user already passes project/...
    if p.parts and p.parts[0] == project.name:
        p = Path(*p.parts[1:])
    return project / p


# ----------------------------
# Parsing enriched TSTC
# ----------------------------

SCENARIO_MARKER = re.compile(r"^\s*Test Scenario\b", re.I)
ROLE_SECTION = re.compile(r"^\s*Roles\b", re.I)

# Captures [Page | action | control | data: key]
TAG_RE = re.compile(r"\[(.*?)\]")
DATA_KEY_RE = re.compile(r"data:\s*([A-Za-z0-9_]+)")

STEP_PREFIXES = ("Given", "When", "Then", "And", "But")

VERIFY_HINTS = (
    "is displayed", "is shown", "is redirected", "is accepted",
    "is rejected", "successfully", "confirmation", "error", "message",
    "should be", "must be", "validation", "marked as", "records the",
    "visible", "not visible"
)

NAV_HINTS = ("navigate", "open", "go to", "launch", "login", "log in", "sign in")


def normalize_action(a: str) -> str:
    a = (a or "").strip().lower()
    if a in ("fill", "type", "enter", "input"):
        return "fill"
    if a in ("click", "press", "tap"):
        return "click"
    if a in ("select", "choose", "pick"):
        return "select"
    if a in ("expect_visible", "expectvisible", "expect visible", "visible"):
        return "expect_visible"
    # Treat various "assert" text actions as expectations for canonical output.
    if a in ("expect_text", "expecttext", "contains_text", "expect text", "assert_text", "asserttext", "assert text"):
        return "expect_text"
    if a in ("navigate", "open", "goto", "go to"):
        return "navigate"
    # Extended action types for specialized UI interactions
    if a in ("hover", "mouseover", "mouse_over"):
        return "hover"
    if a in ("clickbytext", "click_by_text", "clicktext", "click_text"):
        return "clickbytext"
    if a in ("gridrowmenuaction", "grid_row_menu_action", "gridrowmenu", "grid_row_menu"):
        return "gridrowmenuaction"
    if a in ("selectmuioption", "select_mui_option", "muiselect", "mui_select"):
        return "selectmuioption"
    if a in ("check", "checkbox_check", "tick"):
        return "check"
    if a in ("uncheck", "checkbox_uncheck", "untick"):
        return "uncheck"
    if a in ("select_radio", "radio", "radio_select", "choose_radio"):
        return "select_radio"
    return a or "action"


def is_step_line(raw: str) -> bool:
    s = raw.strip()
    if not s:
        return False
    if s.startswith("- ") and "[" in s and "]" in s:
        return True
    if any(s.startswith(p + " ") for p in STEP_PREFIXES):
        return True
    return False


def extract_inline_tag(line: str) -> Tuple[Optional[Tuple[str, str, str, Optional[str]]], str]:
    """
    Parse [Page | action | control | data: key] if present.
    Returns (tag_tuple, cleaned_text_without_tag)
    """
    m = TAG_RE.search(line)
    if not m:
        return None, line.strip()

    body = m.group(1)
    parts = [p.strip() for p in body.split("|")]
    page = parts[0] if len(parts) > 0 else ""
    action = parts[1] if len(parts) > 1 else ""
    control = parts[2] if len(parts) > 2 else ""
    data_key = None
    if len(parts) > 3:
        dm = DATA_KEY_RE.search(parts[3])
        if dm:
            data_key = dm.group(1)

    cleaned = (line[:m.start()] + line[m.end():]).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return (page, action, control, data_key), cleaned


def step_explicit_keyword(cleaned: str) -> str:
    for p in STEP_PREFIXES:
        if cleaned.startswith(p + " "):
            return p
    return "When"


def infer_semantic_kind(cleaned: str, action_norm: str, indent: int) -> str:
    low = cleaned.lower()

    # Explicit verify actions always treated as expectations
    if action_norm in ("expect_visible", "expect_text"):
        return "verify"

    # Heuristic text hints for verify ("is displayed", "error", "message", ...)
    if any(h in low for h in VERIFY_HINTS):
        return "verify"

    # Explicit navigate action wins
    if action_norm == "navigate":
        return "navigate"

    # Only fall back to navigation hints when the action itself is not a
    # specific UI interaction (e.g. click/fill/select). This avoids treating
    # steps like "click login button" as navigation.
    if action_norm in ("action", "") and any(h in low for h in NAV_HINTS):
        return "navigate"

    # deeper indentation indicates expected outcome in your MD samples
    if indent >= 6:
        return "verify"
    return "action"


def assign_bdd_keyword(semantic_kind: str, prev_base: Optional[str]) -> str:
    """
    Option A priority:
      verify   -> Then
      navigate -> Given
      action   -> When
    Use And if same base as previous.
    """
    if semantic_kind == "verify":
        base = "Then"
    elif semantic_kind == "navigate":
        base = "Given"
    else:
        base = "When"

    if prev_base == base:
        return "And"
    return base


@dataclass
class StepDet:
    semantic_kind: str
    action: str
    page: str
    control: str
    data: Optional[str]
    text: str        # original cleaned text


def parse_tstc(md_text: str, debug: bool = False) -> Dict[str, Any]:
    lines = md_text.splitlines()

    feature_name = "Generated Feature"
    for ln in lines:
        s = ln.strip()
        if s and not s.lower().startswith("test scenario"):
            feature_name = s
            break

    scenarios: List[Dict[str, Any]] = []
    curr_steps: List[StepDet] = []
    curr_name: Optional[str] = None
    example_keys: List[str] = []

    seen_step_keys: set = set()

    def flush():
        nonlocal curr_steps, curr_name, example_keys, seen_step_keys
        if curr_steps:
            examples = [{k: "" for k in example_keys}] if example_keys else []
            scenarios.append(
                {
                    "name": curr_name or "Scenario",
                    "steps": [s.__dict__ for s in curr_steps],
                    "examples": examples,
                }
            )
        curr_steps = []
        curr_name = None
        example_keys = []
        seen_step_keys.clear()

    in_roles_section = False

    for raw in lines:
        if ROLE_SECTION.match(raw.strip()):
            in_roles_section = True
        if in_roles_section:
            continue

        header = raw.strip()
        if SCENARIO_MARKER.match(header):
            flush()
            m = re.match(r"(?i)^test scenario\s*:\s*(.+)$", header)
            curr_name = m.group(1).strip() if m else None
            continue

        sraw = raw.strip()
        if sraw.lower().startswith("as a "):
            if curr_name is None:
                curr_name = sraw
            continue

        if not is_step_line(raw):
            continue

        indent = len(raw) - len(raw.lstrip(" "))

        norm = raw.strip()
        if norm.startswith("- "):
            norm = norm[2:].strip()

        tag, cleaned = extract_inline_tag(norm)
        if not tag:
            continue

        page, action, control, data_key = tag
        action_norm = normalize_action(action)
        semantic_kind = infer_semantic_kind(cleaned, action_norm, indent)

        data_val = None
        if data_key:
            if data_key not in example_keys:
                example_keys.append(data_key)
            data_val = f"<{data_key}>"

        step_key = (
            semantic_kind,
            action_norm,
            page or "",
            control or "",
            data_val or "",
        )

        if step_key in seen_step_keys:
            continue

        seen_step_keys.add(step_key)

        curr_steps.append(
            StepDet(
                semantic_kind=semantic_kind,
                action=action_norm,
                page=page,
                control=control,
                data=data_val,
                text=cleaned.strip(),
            )
        )

    flush()

    if not scenarios and "[" in md_text:
        fallback_steps: List[StepDet] = []
        seen_step_keys.clear()
        example_keys = []

        for raw in lines:
            if not is_step_line(raw):
                continue
            norm = raw.strip()
            if norm.startswith("- "):
                norm = norm[2:].strip()

            tag, cleaned = extract_inline_tag(norm)
            if not tag:
                continue

            page, action, control, data_key = tag
            action_norm = normalize_action(action)
            semantic_kind = infer_semantic_kind(cleaned, action_norm, 0)

            data_val = None
            if data_key:
                if data_key not in example_keys:
                    example_keys.append(data_key)
                data_val = f"<{data_key}>"

            step_key = (
                semantic_kind,
                action_norm,
                page or "",
                control or "",
                data_val or "",
            )

            if step_key in seen_step_keys:
                continue

            seen_step_keys.add(step_key)

            fallback_steps.append(
                StepDet(
                    semantic_kind=semantic_kind,
                    action=action_norm,
                    page=page,
                    control=control,
                    data=data_val,
                    text=cleaned.strip(),
                )
            )

        examples = [{k: "" for k in example_keys}] if example_keys else []
        scenarios.append(
            {
                "name": "Basic Flow",
                "steps": [s.__dict__ for s in fallback_steps],
                "examples": examples,
            }
        )

    return {"feature": feature_name, "scenarios": scenarios}


# ----------------------------
# Workflow enrichment (optional)
# ----------------------------

def load_workflow_steps(workflow_dir: Path, scenario_suffix: str, debug: bool=False) -> List[Dict[str, Any]]:
    """
    Load steps from any *.workflow.json in workflow_dir.
    Prefer scenario-specific file if suffix in filename.
    Preserves extended action metadata for specialized actions.
    """
    steps: List[Dict[str, Any]] = []
    if not workflow_dir.exists():
        return steps

    candidates = sorted(workflow_dir.glob("*.workflow.json"))
    scen_files = [p for p in candidates if scenario_suffix.lower() in p.name.lower()]
    use_files = scen_files or candidates

    for p in use_files:
        try:
            wf = json.loads(p.read_text(encoding="utf-8"))
            wf_scenarios = wf.get("scenarios") or []
            for sc in wf_scenarios:
                for s in sc.get("steps", []):
                    step_entry = {
                        "page": s.get("page") or s.get("screen") or "",
                        "action": normalize_action(s.get("action") or ""),
                        "control": s.get("control") or s.get("control_alias") or s.get("alias") or "",
                        "success_indicator": s.get("success_indicator") or "",
                        "text": (s.get("text") or "").strip(),
                        "data": s.get("data") or "",
                        # Extended metadata for specialized actions
                        "textKey": s.get("textKey"),
                        "menuId": s.get("menuId"),
                        "gridLocator": s.get("gridLocator"),
                        "dropdownLabel": s.get("dropdownLabel"),
                        "optionKey": s.get("optionKey"),
                        "defaultValue": s.get("defaultValue"),
                    }
                    steps.append(step_entry)
        except Exception:
            if debug:
                print(f"[DEBUG] Failed to load workflow file: {p}")
    return steps


def enrich_payload_with_workflow(payload: Dict[str, Any], wf_steps: List[Dict[str, Any]], debug: bool=False) -> Dict[str, Any]:
    if not wf_steps:
        return payload

    by_act_ctrl: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}
    by_action: Dict[str, List[Dict[str, Any]]] = {}
    by_control: Dict[str, List[Dict[str, Any]]] = {}
    for s in wf_steps:
        key = (s["action"], s["control"])
        by_act_ctrl.setdefault(key, []).append(s)
        by_action.setdefault(s["action"], []).append(s)
        # Also index by control for extended action upgrades
        if s["control"]:
            by_control.setdefault(s["control"], []).append(s)

    for scen in payload.get("scenarios", []):
        last_page = ""
        for st in scen.get("steps", []):
            act = st.get("action") or ""
            ctrl = st.get("control") or ""

            match = None
            if act and ctrl and (act, ctrl) in by_act_ctrl:
                match = by_act_ctrl[(act, ctrl)][0]
            elif act and act in by_action and len(by_action[act]) == 1:
                match = by_action[act][0]
            # Try to find a specialized action for this control from workflow
            elif ctrl and ctrl in by_control:
                # Check if there's a more specialized action for this control
                for wf_step in by_control[ctrl]:
                    wf_action = wf_step.get("action", "")
                    # Upgrade click to clickByText if workflow has textKey
                    if act == "click" and wf_action == "clickbytext":
                        match = wf_step
                        st["action"] = "clickbytext"
                        break
                    # Upgrade click to gridRowMenuAction
                    elif act == "click" and wf_action == "gridrowmenuaction":
                        match = wf_step
                        st["action"] = "gridrowmenuaction"
                        break
                    # Upgrade click/select to selectMuiOption
                    elif act in ("select", "click") and wf_action == "selectmuioption":
                        match = wf_step
                        st["action"] = "selectmuioption"
                        break
                    # Upgrade click to hover if workflow specifies hover
                    elif act == "click" and wf_action == "hover":
                        match = wf_step
                        st["action"] = "hover"
                        break
                    # Upgrade click to check/uncheck
                    elif act == "click" and wf_action in ("check", "uncheck"):
                        match = wf_step
                        st["action"] = wf_action
                        break

            if match:
                if not st.get("page"):
                    st["page"] = match.get("page","")
                if not st.get("control"):
                    st["control"] = match.get("control","")
                # Copy extended metadata from workflow step
                for meta_key in ("textKey", "menuId", "gridLocator", "dropdownLabel", "optionKey", "defaultValue", "data"):
                    if match.get(meta_key) and not st.get(meta_key):
                        st[meta_key] = match.get(meta_key)
                if debug:
                    print(f"[DEBUG] WF enrich: act={act} ctrl={ctrl} -> page={st.get('page')} control={st.get('control')} action={st.get('action')}")

            if st.get("page"):
                last_page = st["page"]
            elif last_page:
                st["page"] = last_page

    return payload


# ----------------------------
# Canonical step sentence builder
# ----------------------------

def canonical_sentence(action: str, page: str, control: str, data: Optional[str], original_text: str, step_metadata: Optional[Dict[str, Any]] = None) -> str:
    """
    Build canonical automation-friendly step text.

    Returns a string for supported actions or ``None`` when the step cannot
    be mapped to a strict, executable form. Callers can then drop such steps
    to keep the generated feature strictly runnable.
    
    Extended actions supported:
    - hover: Menu/tooltip hover interactions
    - clickByText: Click element by dynamic text (from testdata)
    - gridRowMenuAction: AG Grid row menu interactions
    - selectMuiOption: MUI Select dropdown selection
    - check/uncheck: Checkbox interactions
    - select_radio: Radio button selection
    """
    a = action or "action"
    meta = step_metadata or {}

    # Normalize data: strip extra angle brackets (e.g., <<key>> -> <key>)
    # This handles workflow files that may have double-wrapped placeholders
    if data:
        # Strip all angle brackets, then re-wrap with single brackets if it was a placeholder
        stripped = data.strip("<>")
        if stripped and (data.startswith("<") or data.startswith("<<")):
            data = f"<{stripped}>"

    if a == "navigate":
        return f'I navigate on "{page}"' if page else "I navigate"

    # --------------------------------------------------------------------
    # HOVER - Menu/tooltip hover interactions
    # Usage: When I hover "HomePage_hov_Manage" on "HomePage"
    # --------------------------------------------------------------------
    if a == "hover":
        if control and page:
            return f'I hover "{control}" on "{page}"'
        if control:
            return f'I hover "{control}"'
        return None

    # --------------------------------------------------------------------
    # CLICK BY TEXT - Click element by dynamic text from testdata
    # Usage: When I click by text "<devuserEmail>" on "LoginPage"
    # --------------------------------------------------------------------
    if a in ("clickbytext", "click_by_text"):
        text_key = meta.get("textKey") or data
        if text_key:
            # Strip angle brackets if present for consistency
            text_key = text_key.strip("<>")
            return f'I click by text "<{text_key}>" on "{page}"'
        return None

    # --------------------------------------------------------------------
    # GRID ROW MENU ACTION - AG Grid/MUI DataGrid row menu clicks
    # Usage: When I click grid row menu "actions-menu" with row "<targetRow>" on "ClientManagementPage"
    # --------------------------------------------------------------------
    if a in ("gridrowmenuaction", "grid_row_menu_action", "gridrowmenu"):
        menu_id = meta.get("menuId") or "actions-menu"
        row_key = data or meta.get("data") or "targetRow"
        # Strip angle brackets if present
        row_key = row_key.strip("<>")
        return f'I click grid row menu "{menu_id}" with row "<{row_key}>" on "{page}"'

    # --------------------------------------------------------------------
    # MUI SELECT - MUI dropdown selection (data-driven)
    # Usage: When I select MUI option "<month>" from dropdown "Month" on "ClientManagementPage"
    # --------------------------------------------------------------------
    if a in ("selectmuioption", "select_mui_option", "muiselect", "mui_select"):
        dropdown_label = meta.get("dropdownLabel") or "dropdown"
        option_key = meta.get("optionKey") or data
        if option_key:
            # Strip angle brackets if present
            option_key = option_key.strip("<>")
            return f'I select MUI option "<{option_key}>" from dropdown "{dropdown_label}" on "{page}"'
        return None

    # --------------------------------------------------------------------
    # CHECK - Checkbox check action
    # Usage: When I check "ClientManagementPage_chk_Acknowledge" on "ClientManagementPage"
    # --------------------------------------------------------------------
    if a == "check":
        if control and page:
            return f'I check "{control}" on "{page}"'
        if control:
            return f'I check "{control}"'
        return None

    # --------------------------------------------------------------------
    # UNCHECK - Checkbox uncheck action
    # Usage: When I uncheck "ClientManagementPage_chk_Acknowledge" on "ClientManagementPage"
    # --------------------------------------------------------------------
    if a == "uncheck":
        if control and page:
            return f'I uncheck "{control}" on "{page}"'
        if control:
            return f'I uncheck "{control}"'
        return None

    # --------------------------------------------------------------------
    # SELECT RADIO - Radio button selection
    # Usage: When I select radio "SomePage_rdo_Option" on "SomePage"
    # --------------------------------------------------------------------
    if a == "select_radio":
        if control and page:
            return f'I select radio "{control}" on "{page}"'
        if control:
            return f'I select radio "{control}"'
        return None

    if a == "click":
        if control and page:
            return f'I click "{control}" on "{page}"'
        if control:
            return f'I click "{control}"'
        return "I click"

    if a == "fill":
        if data and control and page:
            return f'I fill "{data}" into "{control}" on "{page}"'
        if data and control:
            return f'I fill "{data}" into "{control}"'
        if control and page:
            return f'I fill "{control}" on "{page}"'
        return "I fill"

    if a == "select":
        if data and control and page:
            return f'I select "{data}" in "{control}" on "{page}"'
        if data and control:
            return f'I select "{data}" in "{control}"'
        if control and page:
            return f'I select "{control}" on "{page}"'
        return "I select"

    if a == "expect_visible":
        # Collapse generic auto-generated visibility checks
        if control and control.endswith("_ctrl_auto"):
            return f'I expect_visible on "{page}"' if page else None

        # Preserve explicit control visibility checks
        if control and page:
            return f'I expect_visible "{control}" on "{page}"'

        if page:
            return f'I expect_visible on "{page}"'

        return "I expect_visible"


    if a == "expect_text":
        # Align with generic.steps.ts: "I expect_text {string} in {string} on {string}"
        if data and control and page:
            return f'I expect_text "{data}" in "{control}" on "{page}"'
        # Fallback to a contains-style check if we only know the value
        if data:
            return f'I expect_contains "{data}"'
        # Otherwise we don't know enough to build a strict step
        return None

    # Fallback: we don't know how to render this action into a strict,
    # executable sentence, so signal the caller to skip it.
    return None


def adapt_for_template(
    payload: Dict[str, Any],
    scenario_suffix: Optional[str] = None,
    debug: bool=False,
    split_testdata: bool = False,
    inline_values: Optional[Dict[str, Dict[str, str]]] = None,
) -> Dict[str, Any]:
    """
    Adapt parsed payload for Jinja template rendering.
    
    Args:
        payload: Parsed TSTC payload with scenarios and steps
        scenario_suffix: Suffix for tags (e.g., "DevLogintoApp")
        debug: Enable debug output
        split_testdata: If True, use key names in Examples (for external JSON lookup)
                       If False (default), use actual inline values
        inline_values: Dict of scenario_name -> {key: value} for inline Examples
    """

    out_scenarios: List[Dict[str, Any]] = []
    feature_tag = f"@{scenario_suffix}" if scenario_suffix else None
    
    inline_values = inline_values or {}

    for sidx, scen in enumerate(payload.get("scenarios", []), start=1):
        prev_base = None
        steps_out: List[Dict[str, str]] = []
        emitted_steps: set = set()
        example_headers: List[str] = []

        for stidx, st in enumerate(scen.get("steps", []), start=1):
            semantic_kind = st.get("semantic_kind") or "action"
            action = st.get("action") or "action"
            page = st.get("page") or ""
            control = st.get("control") or ""
            data = st.get("data")
            original = st.get("text") or ""
            
            # Build step metadata for extended action types
            step_metadata = {
                "textKey": st.get("textKey"),
                "menuId": st.get("menuId"),
                "gridLocator": st.get("gridLocator"),
                "dropdownLabel": st.get("dropdownLabel"),
                "optionKey": st.get("optionKey"),
                "defaultValue": st.get("defaultValue"),
            }

            text = canonical_sentence(action, page, control, data, original, step_metadata)
            if text is None:
                continue

            kw = assign_bdd_keyword(semantic_kind, prev_base)

            if stidx == 1 and semantic_kind in ("verify", "navigate"):
                kw = "Given"
                prev_base = "Given"
            else:
                prev_base = "Then" if semantic_kind == "verify" else (
                    "Given" if semantic_kind == "navigate" else "When"
                )

            step_sig = (kw, text)
            if step_sig in emitted_steps:
                continue

            emitted_steps.add(step_sig)
            steps_out.append({"keyword": kw, "text": text})

            # Collect example headers from data placeholders
            # Handle both single <key> and double <<key>> brackets
            if isinstance(data, str) and data.startswith("<") and data.endswith(">"):
                k = data.strip("<>")  # Strip all angle brackets to get clean key name
                if k and k not in example_headers:
                    example_headers.append(k)
            
            # Collect example headers from extended action metadata
            if step_metadata.get("textKey") and step_metadata["textKey"] not in example_headers:
                example_headers.append(step_metadata["textKey"])
            if step_metadata.get("optionKey") and step_metadata["optionKey"] not in example_headers:
                example_headers.append(step_metadata["optionKey"])

        examples = scen.get("examples") or []
        for ex in examples:
            for k in ex.keys():
                if k not in example_headers:
                    example_headers.append(k)

        # Build example rows based on mode
        rows: List[List[str]] = []
        if example_headers:
            scenario_name = scen.get("name") or f"Scenario {sidx}"
            
            if split_testdata:
                # Split testdata mode: use key names as values (for external JSON lookup)
                # Cucumber will resolve values from testdata JSON files
                rows.append([k for k in example_headers])
            else:
                # Default: Inline mode - use actual values in the Examples table
                # This is more self-contained and doesn't require external files
                scenario_values = inline_values.get(scenario_name, {})
                
                # Build row with actual values
                row = []
                for k in example_headers:
                    if k in scenario_values:
                        row.append(scenario_values[k])
                    else:
                        # Fall back to default from workflow examples
                        default_val = None
                        for ex in examples:
                            if k in ex and ex[k]:
                                default_val = ex[k]
                                break
                        row.append(default_val if default_val else k)
                rows.append(row)

        scenario_tag = f"@{scenario_suffix}_Scenario{sidx}" if scenario_suffix else None

        out_scenarios.append({
            "name": scen.get("name") or f"Scenario {sidx}",
            "is_outline": bool(example_headers),
            "tag": scenario_tag,
            "steps": steps_out,
            "examples": {"headers": example_headers, "rows": rows},
        })

    return {
        "feature_name": payload.get("feature") or "Generated Feature",
        "feature_tag": feature_tag,
        "scenarios": out_scenarios,
    }


# ----------------------------
# Rendering
# ----------------------------

def render_feature(tmpl_text: str, payload: Dict[str, Any]) -> str:
    """
    If no template, use minimal deterministic renderer.
    """
    if not tmpl_text.strip():
        # Minimal deterministic renderer with optional tags
        lines: List[str] = []
        feature_tag = payload.get("feature_tag")
        if feature_tag:
            lines.append(feature_tag)
        lines.append(f"Feature: {payload['feature_name']}")
        lines.append("")

        for scen in payload["scenarios"]:
            header = "Scenario Outline" if scen["is_outline"] else "Scenario"
            tag = scen.get("tag")
            if tag:
                lines.append(f"  {tag}")
            lines.append(f"  {header}: {scen['name']}")
            for st in scen["steps"]:
                lines.append(f"    {st['keyword']} {st['text']}")
            ex = scen["examples"]
            if ex["headers"]:
                lines.append("")
                lines.append("    Examples:")
                lines.append("      | " + " | ".join(ex["headers"]) + " |")
                for r in ex["rows"]:
                    lines.append("      | " + " | ".join(r) + " |")
            lines.append("")
        return "\n".join(lines).rstrip() + "\n"

    env = Environment(loader=BaseLoader(), autoescape=False, trim_blocks=True, lstrip_blocks=True)
    tmpl = env.from_string(tmpl_text)
    return tmpl.render(**payload).rstrip() + "\n"


# ----------------------------
# Optional LLM refinement
# ----------------------------

def run_llm_optional(draft_text: str, llm_provider: str, prompt_path: Path, debug: bool=False) -> str:
    if llm_provider == "none" or not LLMSyncClient or not prompt_path.exists():
        return draft_text

    prompt = prompt_path.read_text(encoding="utf-8")
    # Simple prompt replacement
    rendered_prompt = prompt.replace("{{draft}}", draft_text)

    messages = [{"role": "user", "content": rendered_prompt}]
    client = LLMSyncClient(provider=llm_provider, model="", temperature=0.1)

    run_ctx = None
    if llm_start_run:
        run_ctx = llm_start_run(
            agent_name="gherkin_from_tstc",
            document_type="feature",
            llm_profile=llm_provider,
            run_configuration={"prompt_path": str(prompt_path)},
        )

    resp = client.chat(messages=messages)
    raw = resp["choices"][0]["message"]["content"]

    if run_ctx and llm_log_prompt and llm_update_run:
        try:
            prompt_file = llm_log_prompt(
                run_ctx,
                llm_provider=llm_provider,
                model_name="",
                messages=messages,
                response_text=raw,
                usage=resp.get("usage"),
                extra_meta={"program": "gherkin_from_tstc"},
            )
            llm_update_run(run_ctx, prompt_file_path=prompt_file, usage=resp.get("usage"))
        except Exception:
            pass

    if debug:
        print("[DEBUG] LLM refinement applied.")
    return raw.strip() or draft_text


# ----------------------------
# Main
# ----------------------------

def main():
    ap = argparse.ArgumentParser(description="Convert enriched TSTC markdown to valid Gherkin (Option A canonical).")
    ap.add_argument("--project", required=True, help="Project root for resolving defaults.")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix (e.g., TransferFunds)")
    ap.add_argument("--tstc", required=False, help="Path to tstc_enriched_<scenario>.md")
    ap.add_argument("--workflow-dir", required=False, help="Optional directory containing *.workflow.json")
    ap.add_argument("--locator", required=False, help="Optional slim_locator_<scenario>.json (not required)")
    ap.add_argument("--out", required=False, help="Output .feature file path")
    ap.add_argument("--template", default="templates/gherkin_from_tstc_feature.jinja")
    ap.add_argument("--prompt", default="prompts/gherkin_from_tstc_feature_prompt.jinja")
    ap.add_argument("--llm", default="none", help="LLM provider (none/openrouter/openai/azure). Default none.")
    ap.add_argument("--inline-testdata", action="store_true", 
                    help="Use inline actual values in Examples table. Default: external testdata JSON lookup with key names.")
    ap.add_argument("--raw-logs-dir", required=False, 
                    help="Directory containing raw logs (app_json_*.json) for extracting inline values.")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()

    debug = bool(args.debug)
    project = Path(args.project)
    suffix = args.scenario_suffix
    split_testdata = not args.inline_testdata

    tstc_p = resolve_under_project(project, args.tstc) or (project / "tstc" / f"tstc_enriched_{suffix}.md")
    workflow_dir = resolve_under_project(project, args.workflow_dir) or (project / "workflows")
    locator_p = resolve_under_project(project, args.locator) or (project / "locators" / f"slim_locator_{suffix}.json")
    out_p = resolve_under_project(project, args.out) or (project / "features" / f"tstc_enriched_{suffix}.feature")
    tmpl_p = resolve_under_project(project, args.template) or Path(args.template)
    prompt_p = resolve_under_project(project, args.prompt) or Path(args.prompt)
    raw_logs_dir = resolve_under_project(project, args.raw_logs_dir) or (project / "raw_logs")

    if debug:
        print("\n================ DEBUG MODE ON ================")
        print(f"[DEBUG] Project        : {project}")
        print(f"[DEBUG] ScenarioSuffix : {suffix}")
        print(f"[DEBUG] TSTC path      : {tstc_p}")
        print(f"[DEBUG] Workflow dir   : {workflow_dir}")
        print(f"[DEBUG] Locator path   : {locator_p}")
        print(f"[DEBUG] Template path  : {tmpl_p}")
        print(f"[DEBUG] Prompt path    : {prompt_p}")
        print(f"[DEBUG] LLM provider   : {args.llm}")
        print(f"[DEBUG] Split testdata : {split_testdata}")
        print(f"[DEBUG] Raw logs dir   : {raw_logs_dir}")
        print("================================================\n")

    if not tstc_p.exists():
        raise FileNotFoundError(f"TSTC enriched markdown not found: {tstc_p}")

    tstc_md = read_text(tstc_p)

    if debug:
        print("[DEBUG] TSTC head (first 30 lines):")
        print("\n".join(tstc_md.splitlines()[:30]))
        print("------------------------------------------------\n")

    det_payload = parse_tstc(tstc_md, debug=debug)

    if debug:
        print("[DEBUG] Deterministic payload:")
        print(json.dumps(det_payload, indent=2))

    # optional workflow enrichment
    if workflow_dir and workflow_dir.exists():
        wf_steps = load_workflow_steps(workflow_dir, suffix, debug=debug)
        det_payload = enrich_payload_with_workflow(det_payload, wf_steps, debug=debug)

    # Extract inline values from raw logs (for default inline mode)
    inline_values: Dict[str, Dict[str, str]] = {}
    if not split_testdata and raw_logs_dir.exists():
        try:
            from .rawlog_data_extractor import extract_testdata_for_workflow
            workflow_path = workflow_dir / f"{suffix}.workflow.json"
            inline_values = extract_testdata_for_workflow(
                workflow_path, raw_logs_dir, suffix
            )
            if debug:
                print(f"[DEBUG] Extracted inline values from raw logs:")
                print(json.dumps(inline_values, indent=2))
        except ImportError:
            if debug:
                print("[DEBUG] rawlog_data_extractor not available, using defaults")
        except Exception as e:
            if debug:
                print(f"[DEBUG] Could not extract from raw logs: {e}")

    tmpl_payload = adapt_for_template(
        det_payload, 
        scenario_suffix=suffix, 
        debug=debug,
        split_testdata=split_testdata,
        inline_values=inline_values,
    )
    tmpl_text = tmpl_p.read_text(encoding="utf-8") if tmpl_p.exists() else ""
    draft_feature = render_feature(tmpl_text, tmpl_payload)

    # optional LLM refinement only if enabled and prompt exists
    final_feature = run_llm_optional(draft_feature, args.llm.lower(), prompt_p, debug=debug)

    ensure_parent(out_p)
    out_p.write_text(final_feature.strip() + "\n", encoding="utf-8")

    print(f"[OK] Wrote {out_p}")


if __name__ == "__main__":
    main()
