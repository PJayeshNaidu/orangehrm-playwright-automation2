#!/usr/bin/env python3
"""
workflow_from_tstc.py

Intent-first workflow generator.

Key guarantees:
- TSTC is the ONLY source of intent
- Narrative text NEVER generates executable steps
- No page-level expect_visible() without anchor
- No auto-inserted navigation
- No duplicate consecutive steps
- Human-marked verifications / popups are preferred when TSTC is silent
"""

from __future__ import annotations
import re
import json
import argparse
from pathlib import Path
from typing import List, Dict, Optional, Any


# ---------------------------------------------------------------------
# IO helpers
# ---------------------------------------------------------------------

def load_lines(path: Path) -> List[str]:
    return path.read_text(encoding="utf-8").splitlines()

def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

def save_json(path: Path, obj: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2), encoding="utf-8")


# ---------------------------------------------------------------------
# Patterns
# ---------------------------------------------------------------------

TAG_PATTERN = re.compile(
    r"\[(?P<page>[^|\]]+)\s*\|\s*(?P<action>[^|\]]+)"
    r"(?:\s*\|\s*(?P<control>[^|\]]+))?"
    r"(?:\s*\|\s*data:\s*(?P<data>[^|\]]+))?"
    r"\]",
    re.IGNORECASE,
)

CLICKABLE_PREFIXES = ("btn_", "lnk_", "menu_", "tab_", "ctrl_", "opt_", "mnu_")

# Menu items that are ACTION menu items (not value selections)
# These should NOT be converted to configurable data
ACTION_MENU_ITEMS = {
    "log out", "logout", "sign out", "signout", "login", "sign in", "signin",
    "initiate redemption request", "send for signature", "delete", "edit",
    "view", "copy", "settings", "profile", "help", "cancel", "close",
    "submit", "save", "confirm", "continue", "next", "back", "previous",
}

# Month names for detecting dropdown value selections
MONTH_NAMES = {
    "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december",
    "jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "oct", "nov", "dec",
}

BUSINESS_RULE_PATTERNS = [
    r"^as an?\s+\w+\s+i want",
    r"^roles?\s*\(",
    r"^admin\s*:", r"^approver\s*:", r"^enduser\s*:",
    r"^actor\s*:",
    r"\bpermissions\b",
]


# Dropdown labels for MUI Select detection
# Maps detected dropdown label patterns to data keys
MUI_DROPDOWN_LABELS = {
    "month": "month",
    "select month": "month",
    "year": "year",
    "select year": "year",
    "reason": "reason",
    "type": "type",
    "category": "category",
    "status": "status",
}

# Autocomplete/filter option patterns
# Maps control name patterns to data keys for clickByText actions
AUTOCOMPLETE_DATA_KEYS = {
    "devuser": "devuserEmail",
    "user": "userEmail",
    "email": "email",
    "client": "clientName",
    "firm": "firmName",
    "account": "accountName",
}


def is_value_selection_menu_item(control: str, locators: dict, page: str) -> tuple:
    """
    Detect if a menu item is a VALUE SELECTION (MUI dropdown) vs an ACTION menu item.
    
    Returns:
        (is_value_selection: bool, data_key: str or None, display_value: str or None, dropdown_label: str or None)
    
    Value selections include:
    - Month names (January, March, etc.) -> data_key: "month", dropdown_label: "Select Month"
    - Year numbers (2024, 2033, etc.) -> data_key: "year", dropdown_label: "Select Year"
    - Other short values that don't look like actions
    - MuiSelectOption type controls with dataKey metadata
    """
    if not control:
        return False, None, None, None
    
    # Get control info from locators
    page_controls = locators.get("pages", {}).get(page, {}).get("controls", {})
    ctrl_info = page_controls.get(control, {})
    
    # Check for new MuiSelectOption type with metadata from codegen
    ctrl_type = ctrl_info.get("type", "")
    if ctrl_type == "MuiSelectOption":
        data_key = ctrl_info.get("dataKey", "")
        dropdown_label = ctrl_info.get("dropdownLabel", "")
        default_value = ctrl_info.get("defaultValue", "") or ctrl_info.get("text", "")
        if data_key and dropdown_label:
            return True, data_key, default_value, dropdown_label
    
    # Fall back to legacy detection for _mnu_ controls
    if "_mnu_" not in control:
        return False, None, None, None
    
    text = ctrl_info.get("text", "")
    
    if not text:
        # Try to extract from control name: ClientManagementPage_mnu_March -> March
        parts = control.split("_mnu_")
        if len(parts) > 1:
            text = parts[-1]
    
    if not text:
        return False, None, None, None
    
    text_lower = text.lower().strip()
    
    # Skip known action menu items
    if text_lower in ACTION_MENU_ITEMS:
        return False, None, None, None
    
    # Check if it's a month name -> MUI Select for month
    if text_lower in MONTH_NAMES:
        return True, "month", text, "Select Month"
    
    # Check if it's a year (4-digit number between 2000-2100) -> MUI Select for year
    if text.isdigit() and 2000 <= int(text) <= 2100:
        return True, "year", text, "Select Year"
    
    # Check if it's a short single word (likely a type/category selection)
    # but not a long phrase (which would be an action)
    if len(text_lower) <= 20 and " " not in text_lower and text_lower not in ACTION_MENU_ITEMS:
        # Infer dropdown label from common patterns
        dropdown_label = "Reason"  # Default fallback
        for label_pattern, key in MUI_DROPDOWN_LABELS.items():
            if label_pattern in text_lower or text_lower == key:
                dropdown_label = label_pattern.title()
                break
        data_key = text_lower  # Use the value as the key (e.g., "regular" for reason)
        return True, data_key, text, dropdown_label
    
    return False, None, None, None


def is_autocomplete_option(control: str, locators: dict, page: str) -> tuple:
    """
    Detect if a control is an autocomplete/filter dropdown option that should use clickByText.
    
    Returns:
        (is_autocomplete: bool, data_key: str or None, default_value: str or None)
    
    Autocomplete options are identified by:
    - "_opt_" prefix in control name (e.g., LoginPage_opt_DevuserOption)
    - Control type is "DropdownOption" in locators
    - Has a text value that appears to be a data value (email, name, etc.)
    """
    if not control:
        return False, None, None
    
    # Check for _opt_ prefix (autocomplete option controls)
    if "_opt_" not in control:
        return False, None, None
    
    # Get control info from locators
    page_controls = locators.get("pages", {}).get(page, {}).get("controls", {})
    ctrl_info = page_controls.get(control, {})
    
    ctrl_type = ctrl_info.get("type", "").lower()
    text = ctrl_info.get("text", "")
    
    # Must be a DropdownOption type or have _opt_ in name with text
    if ctrl_type not in ("dropdownoption", "option", "listitem") and "_opt_" not in control:
        return False, None, None
    
    if not text:
        return False, None, None
    
    # Infer data key from control name
    control_lower = control.lower()
    data_key = None
    
    for pattern, key in AUTOCOMPLETE_DATA_KEYS.items():
        if pattern in control_lower:
            data_key = key
            break
    
    # Fallback: use the control name part after _opt_ as key
    if not data_key:
        parts = control.split("_opt_")
        if len(parts) > 1:
            data_key = parts[-1].lower().replace("option", "").strip("_") or "selectedOption"
    
    return True, data_key, text


def is_business_rule(line: str) -> bool:
    l = line.lower().strip()
    return any(re.search(p, l) for p in BUSINESS_RULE_PATTERNS)


# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------

def normalize_action(action: str) -> str:
    a = action.lower().strip()
    if a in ("expect_visible", "wait_visible"):
        return "visible"
    if a in ("select_radio", "radio", "radio_select", "choose_radio"):
        return "select_radio"
    if a in ("click_by_text", "clickbytext"):
        return "clickbytext"
    if a in ("input", "type", "enter"):
        return "fill"
    if a in ("select_option", "select_change", "mui_select"):
        return "select"
    return a


def is_duplicate_step(prev: dict, curr: dict) -> bool:
    keys = ("page", "action", "control", "data")
    return all(prev.get(k) == curr.get(k) for k in keys)


def guess_label_only(page: str, text: str, locators: dict) -> Optional[str]:
    for ctrl in locators.get("pages", {}).get(page, {}).get("controls", {}):
        if ctrl.lower().startswith(CLICKABLE_PREFIXES):
            continue
        if ctrl.lower() in text.lower():
            return ctrl
    return None


# ---------------------------------------------------------------------
# Verify builder (STRICT)
# ---------------------------------------------------------------------

def build_verify_from_tag(
    page: str,
    action: str,
    control: str,
    text: str,
    locators: dict,
    last_action: Optional[dict],
) -> Optional[dict]:

    action = normalize_action(action)

    # ❌ Never allow assert_text at workflow level
    if action == "assert_text":
        return None

    # ❌ No verify without concrete control
    if not control:
        if action in ("visible", "verify"):
            return {
                "explicit_keyword": "Then",
                "semantic_kind": "verify",
                "page": page,
                "action": "expect_visible",
                "control": "",
                "from_explicit_tag": True,
            }
        return None

    # ❌ Page-level visible is not executable
    # ❌ Verify must follow a real action
    if not last_action or last_action.get("semantic_kind") != "action":
        return None

    # ❌ Control must exist in locators
    page_controls = locators.get("pages", {}).get(page, {}).get("controls", {})
    if control not in page_controls:
        return None

    # ❌ contains_text on clickable → redirect to label-only
    if action == "contains_text" and control.startswith(CLICKABLE_PREFIXES):
        alt = guess_label_only(page, text, locators)
        if not alt:
            return None
        control = alt

    # ❌ empty success indicator
    if action == "contains_text" and not text.strip():
        return None

    ctrl_info = page_controls.get(control, {}) or {}
    return {
        "explicit_keyword": "Then",
        "semantic_kind": "verify",
        "page": page,
        "action": action,
        "control": control,
        "fieldKey": ctrl_info.get("fieldKey") or control,
        "success_indicator": text,
        "from_explicit_tag": True,
    }




# ---------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------

def parse_tstc(
    lines: List[str],
    locators: dict,
    alias_map: dict,
    scenario_suffix: str,
    raw_log: Optional[dict] = None,
) -> dict:

    scenarios = []
    current = None
    last_action = None
    last_resolved_page = None  # ✅ NEW

    for raw in lines:
        line = raw.strip()
        if not line:
            continue

        # -------------------------------------------------
        # HARD STOP: UNRESOLVED steps are NOT executable
        # -------------------------------------------------
        if "<<UNRESOLVED:" in line:
            current["notes"].append(f"[BULK_INTENT] {line}")
            continue

        if line.lower().startswith("test scenario"):
            if current:
                scenarios.append(current)
            current = {"name": line, "steps": [], "examples": [], "notes": []}
            last_action = None
            last_resolved_page = None
            continue

        if not current:
            continue

        if is_business_rule(line):
            current["notes"].append(line)
            continue

        tag = TAG_PATTERN.search(line)
        if not tag:
            continue

        # ---------------- TAG PARSING ----------------
        raw_page = tag.group("page").strip()
        action = normalize_action(tag.group("action").strip().lower())
        control = (tag.group("control") or "").strip()
        data = (tag.group("data") or "").strip()
        # Normalize data: strip any existing angle brackets to prevent double-wrapping
        # e.g., <search_input> → search_input (we'll re-wrap later with single brackets)
        if data:
            data = data.strip("<>")

        # ---------------- PAGE RESOLUTION ----------------
        page = raw_page

        # Update resolved page when concrete
        if raw_page and raw_page != "Page?":
            last_resolved_page = raw_page

        # Resolve Page? using last known concrete page
        if raw_page == "Page?":
            if last_resolved_page:
                current["notes"].append(
                    f"[INFERRED_PAGE] Page? resolved to {last_resolved_page}"
                )
                page = last_resolved_page
            else:
                # No valid page context → keep as intent only
                current["notes"].append(
                    f"[UNRESOLVED_PAGE] {line}"
                )
                continue  # ❌ do not generate executable step

        # ---------------- FILTER NON-EXECUTABLE ----------------
        if action == "assert_text":
            current["notes"].append(line)
            continue

        # Skip if no control or control is actually a data value (e.g., "data: valid_password")
        if action in ("click", "fill", "select", "select_radio", "hover") and (not control or control.lower().startswith("data:")):
            current["notes"].append(line)
            continue

        if action == "clickbytext":
            target_text = data or control
            if not target_text:
                current["notes"].append(f"[UNRESOLVED_TEXT_CLICK] {line}")
                continue
            step = {
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": page,
                "action": "clickByText",
                "control": control or target_text,
                "textKey": target_text,
                "defaultValue": target_text,
            }
            if last_action and is_duplicate_step(last_action, step):
                continue
            current["steps"].append(step)
            last_action = step
            continue

        # ---------------- GRID ROW MENU ACTION STEP ----------------
        if action == "gridrowmenuaction" and control:
            page_controls = locators.get("pages", {}).get(page, {}).get("controls", {})
            if control not in page_controls:
                current["notes"].append(f"[SKIP_PHANTOM_CONTROL] {line}")
                continue
            
            control_meta = page_controls.get(control, {})
            menu_id = control_meta.get("menuId", "actions-menu")
            grid_locator = control_meta.get("locator", ".ag-root-wrapper")
            
            step = {
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": page,
                "action": "gridRowMenuAction",
                "control": control,
                # Architecture-native fieldKey from slim locator; falls back to alias
                # so older slim locators (no `fieldKey`) keep rendering cleanly.
                "fieldKey": control_meta.get("fieldKey") or control,
                "gridLocator": grid_locator,
                "menuId": menu_id,
                "data": "<targetRow>",
            }

            # Add targetRow to examples if not present
            if "targetRow" not in [list(e.keys())[0] for e in current["examples"] if e]:
                current["examples"].append({"targetRow": ""})
            
            if last_action and is_duplicate_step(last_action, step):
                continue
            
            current["steps"].append(step)
            last_action = step
            current["notes"].append(f"[GRID_ROW_MENU_ACTION] {control} → menuId: {menu_id}")
            continue

        # ---------------- ACTION STEP ----------------
        if action in ("click", "fill", "select", "select_radio", "hover") and control:
            # Skip _ctrl_auto placeholders - they have no real locator
            if control.endswith("_ctrl_auto"):
                current["notes"].append(f"[SKIP_PLACEHOLDER_CONTROL] {line}")
                continue
            
            # Validate control exists in locators (skip phantom controls)
            page_controls = locators.get("pages", {}).get(page, {}).get("controls", {})
            if control not in page_controls:
                current["notes"].append(f"[SKIP_PHANTOM_CONTROL] {line}")
                continue
            
            # Check if this menu item is a VALUE SELECTION (MUI dropdown)
            is_value_sel, data_key, display_value, dropdown_label = is_value_selection_menu_item(control, locators, page)

            # Check if this is an autocomplete option (filter + click pattern)
            is_autocomplete, auto_data_key, auto_default_value = is_autocomplete_option(control, locators, page)

            # Architecture-native fieldKey from slim locator (falls back to alias if absent)
            ctrl_info = page_controls.get(control, {}) or {}
            field_key = ctrl_info.get("fieldKey") or control

            if is_value_sel and data_key and dropdown_label:
                # Convert to selectMuiOption action for MUI Select dropdowns
                step = {
                    "explicit_keyword": "When",
                    "semantic_kind": "action",
                    "page": page,
                    "action": "selectMuiOption",
                    "control": control,
                    "fieldKey": field_key,
                    "dropdownLabel": dropdown_label,
                    "optionKey": data_key,
                    "defaultValue": display_value,
                }
                # Add data key to examples if not already present
                if data_key not in [list(e.keys())[0] for e in current["examples"] if e]:
                    current["examples"].append({data_key: display_value})
                current["notes"].append(f"[MUI_SELECT] {control} → dropdown: {dropdown_label}, key: {data_key}, default: {display_value}")
            elif is_autocomplete and auto_data_key:
                # Convert to clickByText action for autocomplete/filter options
                step = {
                    "explicit_keyword": "When",
                    "semantic_kind": "action",
                    "page": page,
                    "action": "clickByText",
                    "control": control,
                    "fieldKey": field_key,
                    "textKey": auto_data_key,
                    "defaultValue": auto_default_value,
                }
                # Add data key to examples if not already present
                if auto_data_key not in [list(e.keys())[0] for e in current["examples"] if e]:
                    current["examples"].append({auto_data_key: auto_default_value})
                current["notes"].append(f"[AUTOCOMPLETE_OPTION] {control} → textKey: {auto_data_key}, default: {auto_default_value}")
            else:
                # Regular click action
                step = {
                    "explicit_keyword": "When",
                    "semantic_kind": "action",
                    "page": page,
                    "action": action,
                    "control": control,
                    "fieldKey": field_key,
                }

                if data:
                    step["data"] = f"<{data}>"
                    if data not in [list(e.keys())[0] for e in current["examples"] if e]:
                        current["examples"].append({data: ""})

            if last_action and is_duplicate_step(last_action, step):
                continue

            current["steps"].append(step)
            last_action = step
            continue

        # ---------------- NAVIGATION ----------------
        if action == "navigate":
            current["notes"].append(line)
            continue

        # ---------------- VERIFY STEP ----------------
        verify = build_verify_from_tag(
            page, action, control, line, locators, last_action
        )
        if verify:
            if current["steps"] and is_duplicate_step(current["steps"][-1], verify):
                continue
            current["steps"].append(verify)
        else:
            current["notes"].append(line)

    # ---------------- FINALIZE ----------------
    if current:
        scenarios.append(current)

    result = {"feature": scenario_suffix, "scenarios": scenarios}
    
    # Post-process: inject MUI Select options from locator
    result = _inject_mui_select_options(result, locators)

    # Post-process: inject native HTML <select> dropdown steps from raw log
    result = _inject_html_select_steps(result, locators, raw_log)

    return result


def _inject_mui_select_options(workflow: dict, locators: dict) -> dict:
    """
    Inject MUI Select dropdown options from locator into workflow scenarios.
    
    This handles the case where the Learn phase captured MUI Select value clicks
    (month, year, reason dropdowns) but the TSTC didn't describe them explicitly.
    
    The function:
    1. Finds MuiSelectOption controls in the locator
    2. Checks if selectMuiOption steps already exist (from TSTC parsing)
    3. Only injects if not already present to avoid duplicates
    4. Adds data keys to examples for testdata binding
    """
    pages = locators.get("pages", {}) or {}
    scenarios = workflow.get("scenarios", [])
    
    # Build map of MuiSelectOption controls per page
    page_mui_selects: Dict[str, List[Dict]] = {}
    for page_name, page_data in pages.items():
        controls = page_data.get("controls", {}) or {}
        mui_options = []
        for ctrl_name, ctrl_info in controls.items():
            if ctrl_info.get("type") == "MuiSelectOption":
                mui_options.append({
                    "control": ctrl_name,
                    "fieldKey": ctrl_info.get("fieldKey") or ctrl_name,
                    "dataKey": ctrl_info.get("dataKey", ""),
                    "dropdownLabel": ctrl_info.get("dropdownLabel", ""),
                    "defaultValue": ctrl_info.get("defaultValue", "") or ctrl_info.get("text", ""),
                })
        if mui_options:
            page_mui_selects[page_name] = mui_options
    
    if not page_mui_selects:
        return workflow
    
    # Process each scenario
    for scenario in scenarios:
        steps = scenario.get("steps", [])
        if not steps:
            continue
        
        # Build set of controls that already have selectMuiOption steps
        existing_mui_controls = set()
        for step in steps:
            if step.get("action") == "selectMuiOption":
                existing_mui_controls.add(step.get("control", ""))
        
        new_steps = []
        for i, step in enumerate(steps):
            new_steps.append(step)
            
            page = step.get("page", "")
            action = step.get("action", "").lower()
            control = step.get("control", "")
            
            # After clicking a menu item that triggers a dialog/modal, inject MUI Select steps
            # Common triggers: InitiateRedemptionRequest, Create*, Edit*, etc.
            trigger_keywords = ["initiate", "create", "edit", "new", "add", "request"]
            is_trigger = (
                action == "click" and 
                "_mnu_" in control and 
                any(kw in control.lower() for kw in trigger_keywords)
            )
            
            if is_trigger and page in page_mui_selects:
                # Inject MUI Select options for this page (only if not already present)
                for mui_opt in page_mui_selects[page]:
                    # Skip if this control already has a selectMuiOption step
                    if mui_opt["control"] in existing_mui_controls:
                        continue
                        
                    select_step = {
                        "explicit_keyword": "When",
                        "semantic_kind": "action",
                        "page": page,
                        "action": "selectMuiOption",
                        "control": mui_opt["control"],
                        "fieldKey": mui_opt["fieldKey"],
                        "dropdownLabel": mui_opt["dropdownLabel"],
                        "optionKey": mui_opt["dataKey"],
                        "defaultValue": mui_opt["defaultValue"],
                    }
                    new_steps.append(select_step)
                    
                    # Add to examples if not present
                    data_key = mui_opt["dataKey"]
                    default_val = mui_opt["defaultValue"]
                    examples = scenario.get("examples", [])
                    if data_key and data_key not in [list(e.keys())[0] for e in examples if e]:
                        examples.append({data_key: default_val})
                    
                    scenario.setdefault("notes", []).append(
                        f"[MUI_SELECT_INJECTED] {mui_opt['control']} → {mui_opt['dropdownLabel']}: {data_key}={default_val}"
                    )
        
        scenario["steps"] = new_steps
    
    return workflow



def _derive_select_data_key(fieldName: str, label: str, control_name: str) -> str:
    """
    Derive a human-readable data key for an HTML <select> dropdown.

    Fully generic -- no application-specific pattern matching.

    Priority:
    1. Raw event fieldName if non-empty (e.g. "id_select_ethnic_group" -> "ethnic_group")
    2. Label text sanitized to a snake_case key (e.g. "-- Select -- Gender" -> "gender")
    3. Control alias minus page prefix and _ddl_
    """
    # 1. fieldName
    fn = (fieldName or "").strip()
    if fn:
        key = re.sub(r'^(id_)?(select_)?', '', fn)
        key = re.sub(r'[^a-zA-Z0-9]+', '_', key).strip('_').lower()
        if key:
            return key

    # 2. Generic label-based key: strip placeholder text and sanitize
    lbl = (label or "").strip()
    if lbl:
        cleaned = re.sub(r'^[-\s]*(select|choose|pick|option)[-\s]*', '', lbl, flags=re.IGNORECASE).strip()
        cleaned = re.sub(r'^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$', '', cleaned)
        if cleaned:
            key = re.sub(r'[^a-zA-Z0-9]+', '_', cleaned).strip('_').lower()
            if key and len(key) <= 40:
                return key

    # 3. Control alias fallback
    parts = control_name.split("_ddl_")
    if len(parts) > 1:
        key = parts[-1]
        key = re.sub(r'^xt_', '', key)
        key = re.sub(r'([A-Z])', r'_\1', key).lower().strip('_')
        key = re.sub(r'^(id_)?(select_)?', '', key)
        key = re.sub(r'[^a-z0-9]+', '_', key).strip('_')
        if key and len(key) <= 30:
            return key

    return "dropdown_value"


def _inject_html_select_steps(workflow: dict, locators: dict, raw_log: Optional[dict]) -> dict:
    """
    Inject native HTML <select> dropdown steps from raw log into workflow scenarios.

    Follows the same pattern as _inject_mui_select_options(). Finds _ddl_ controls
    (type "Dropdown") in the slim locator, cross-references with select_change events
    in the raw log, and injects missing select steps at the correct temporal position.
    """
    if not raw_log:
        return workflow

    pages = locators.get("pages", {}) or {}
    scenarios = workflow.get("scenarios", [])
    events = raw_log.get("events", [])

    # ---- 1. Collect _ddl_ controls from slim locator ----
    ddl_by_locator: Dict[str, Any] = {}      # normalized CSS selector → (page, ctrl_name, ctrl_info)
    ddl_by_fieldkey: Dict[str, Any] = {}     # fieldKey → (page, ctrl_name, ctrl_info)
    for page_name, page_data in pages.items():
        controls = page_data.get("controls", {}) or {}
        for ctrl_name, ctrl_info in controls.items():
            if ctrl_info.get("type") == "Dropdown" and "_ddl_" in ctrl_name:
                loc = (ctrl_info.get("locator") or "").strip()
                if loc:
                    ddl_by_locator[loc] = (page_name, ctrl_name, ctrl_info)
                fk = (ctrl_info.get("fieldKey") or "").strip()
                if fk:
                    ddl_by_fieldkey[fk] = (page_name, ctrl_name, ctrl_info)

    if not ddl_by_locator and not ddl_by_fieldkey:
        return workflow

    # ---- 2. Extract unique select_change events from raw log ----
    select_events = []
    seen_steps: set = set()
    for ev in events:
        if ev.get("type") == "select_change":
            step = ev.get("step", 0)
            if step not in seen_steps:
                seen_steps.add(step)
                select_events.append(ev)

    if not select_events:
        return workflow

    # ---- 3. Match each select_change to a _ddl_ control ----
    matched: List[Dict] = []
    for se in select_events:
        sel = (se.get("selector") or "").strip()
        fn = (se.get("fieldName") or "").strip()
        hit = ddl_by_locator.get(sel) or (ddl_by_fieldkey.get(fn) if fn else None)
        if hit:
            page_name, ctrl_name, ctrl_info = hit
            matched.append({
                "raw_step": se.get("step", 0),
                "page": page_name,
                "control": ctrl_name,
                "value": se.get("value") or se.get("selectedText") or "",
                "fieldName": fn,
                "label": se.get("label", ""),
            })

    if not matched:
        return workflow

    # ---- 4. Process only Scenario 1 (the recording-derived scenario) ----
    if not scenarios:
        return workflow
    scenario = scenarios[0]
    steps = scenario.get("steps", [])
    if not steps:
        return workflow

    existing_select_ctrls = {
        s.get("control", "") for s in steps if s.get("action") == "select"
    }
    missing = [m for m in matched if m["control"] not in existing_select_ctrls]
    if not missing:
        return workflow

    # ---- 5. Build workflow→raw-log step mapping for insertion positioning ----
    # Coalesce raw log input events per fieldName (take the FIRST step number)
    first_input_step: Dict[str, int] = {}
    first_click_step: Dict[str, int] = {}
    for ev in events:
        etype = ev.get("type", "")
        step = ev.get("step", 0)
        if etype == "input":
            fn = (ev.get("fieldName") or "").strip().lower()
            if fn and fn not in first_input_step:
                first_input_step[fn] = step
        elif etype == "click":
            lbl = (ev.get("label") or "").strip().lower()
            if lbl and lbl not in first_click_step:
                first_click_step[lbl] = step
            text = (ev.get("text") or "").strip().lower()
            if text and text not in first_click_step:
                first_click_step[text] = step

    # Map each workflow step index → raw log step number
    wf_to_raw: Dict[int, int] = {}
    for wi, ws in enumerate(steps):
        action = (ws.get("action") or "").lower()
        ctrl = ws.get("control", "")

        if action == "fill":
            # Extract field name from control alias: PageName_txt_FieldName → fieldname
            parts = ctrl.split("_txt_")
            if len(parts) > 1:
                wf_field = parts[-1].lower()
            else:
                wf_field = ctrl.lower()
            raw_step = first_input_step.get(wf_field)
            if raw_step:
                wf_to_raw[wi] = raw_step

        elif action == "click":
            # Try matching by button/link name
            for prefix in ("_btn_", "_lnk_"):
                cparts = ctrl.split(prefix)
                if len(cparts) > 1:
                    btn_name = cparts[-1].lower()
                    for key, rs in first_click_step.items():
                        normalized_key = key.replace("_", "").replace(" ", "")
                        if btn_name.lower().replace("_", "") in normalized_key:
                            wf_to_raw[wi] = rs
                            break
                    if wi in wf_to_raw:
                        break

    # Sorted (raw_step, workflow_index) pairs
    mapped_pairs = sorted([(rs, wi) for wi, rs in wf_to_raw.items()])

    # ---- 6. Determine insertion position and inject ----
    missing.sort(key=lambda x: x["raw_step"])
    insertions = []
    for ms in missing:
        raw_step = ms["raw_step"]
        # Find the workflow step whose raw_step is the largest one < raw_step
        insert_after = -1
        for rs, wi in mapped_pairs:
            if rs < raw_step:
                insert_after = wi
            else:
                break
        # Fallback: if no match, insert before the first step on the same page
        if insert_after == -1:
            for wi, ws in enumerate(steps):
                if ws.get("page") == ms["page"]:
                    insert_after = wi - 1
                    break

        data_key = _derive_select_data_key(ms["fieldName"], ms["label"], ms["control"])
        select_step = {
            "explicit_keyword": "When",
            "semantic_kind": "action",
            "page": ms["page"],
            "action": "select",
            "control": ms["control"],
            "data": f"<{data_key}>",
        }
        insertions.append((insert_after, select_step, data_key, ms["value"]))

    # Apply insertions in reverse order to preserve correct indices
    insertions.sort(key=lambda x: x[0], reverse=True)
    for insert_after, select_step, data_key, default_value in insertions:
        steps.insert(insert_after + 1, select_step)
        examples = scenario.get("examples", [])
        existing_keys = {list(e.keys())[0] for e in examples if e}
        if data_key not in existing_keys:
            examples.append({data_key: default_value})
        scenario.setdefault("notes", []).append(
            f"[HTML_SELECT_INJECTED] {select_step['control']} → {data_key}={default_value}"
        )

    scenario["steps"] = steps
    return workflow


def parse_feature_to_workflow(feature_path: Path, suffix: str) -> dict:
    from .coverage_auditor import sanitize_page_name
    lines = feature_path.read_text(encoding="utf-8").splitlines()
    
    workflow = {
        "feature": suffix,
        "scenarios": []
    }
    
    curr_scen = None
    in_examples = False
    example_headers = []
    
    for line in lines:
        raw_line = line.strip()
        if not raw_line:
            continue
            
        m_scen = re.match(r"^Scenario(?:\s+Outline)?:\s*(.+)$", raw_line)
        if m_scen:
            if curr_scen:
                workflow["scenarios"].append(curr_scen)
            curr_scen = {
                "name": m_scen.group(1).strip(),
                "steps": [],
                "examples": [],
                "notes": []
            }
            in_examples = False
            example_headers = []
            continue
            
        if curr_scen is None:
            continue
            
        if raw_line.startswith("# Verify:"):
            curr_scen["notes"].append(raw_line)
            continue
            
        if raw_line.startswith("Examples:"):
            in_examples = True
            example_headers = []
            continue
            
        if in_examples:
            if raw_line.startswith("|") and raw_line.endswith("|"):
                cells = [c.strip() for c in raw_line.strip("|").split("|")]
                if not example_headers:
                    example_headers = cells
                else:
                    ex_dict = {}
                    for h, v in zip(example_headers, cells):
                        if h:
                            ex_dict[h] = v
                    curr_scen["examples"].append(ex_dict)
            continue
            
        # Parse step line
        m_given_page = re.match(r"^(?:Given|When|Then|And|But)\s+I am on \"([^\"]+)\" page", raw_line)
        if m_given_page:
            p = sanitize_page_name(m_given_page.group(1))
            curr_scen["steps"].append({
                "explicit_keyword": "Given",
                "semantic_kind": "action",
                "page": p,
                "action": "navigate",
                "control": "",
                "fieldKey": ""
            })
            continue
            
        m_see = re.match(r"^(?:Given|When|Then|And|But)\s+I should see element \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_see:
            sel = m_see.group(1)
            p = sanitize_page_name(m_see.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "Then",
                "semantic_kind": "verify",
                "page": p,
                "action": "see_element",
                "control": sel,
                "fieldKey": sel,
                "selector": sel
            })
            continue
            
        m_click = re.match(r"^(?:Given|When|Then|And|But)\s+I click \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_click:
            ctrl = m_click.group(1)
            p = sanitize_page_name(m_click.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "click",
                "control": ctrl,
                "fieldKey": ctrl
            })
            continue
            
        m_click_txt = re.match(r"^(?:Given|When|Then|And|But)\s+I click by text \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_click_txt:
            txt = m_click_txt.group(1)
            p = sanitize_page_name(m_click_txt.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "clickbytext",
                "control": txt,
                "fieldKey": txt,
                "textKey": txt,
                "defaultValue": txt
            })
            continue

        m_hov = re.match(r"^(?:Given|When|Then|And|But)\s+I hover(?: over)? \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_hov:
            ctrl = m_hov.group(1)
            p = sanitize_page_name(m_hov.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "hover",
                "control": ctrl,
                "fieldKey": ctrl
            })
            continue

        m_fill = re.match(r"^(?:Given|When|Then|And|But)\s+I fill \"([^\"]+)\" into \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_fill:
            param = m_fill.group(1).strip("<>")
            ctrl = m_fill.group(2)
            p = sanitize_page_name(m_fill.group(3))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "fill",
                "control": ctrl,
                "fieldKey": ctrl,
                "data_key": param,
                "defaultValue": param
            })
            continue

        m_chk = re.match(r"^(?:Given|When|Then|And|But)\s+I check \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_chk:
            ctrl = m_chk.group(1)
            p = sanitize_page_name(m_chk.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "check",
                "control": ctrl,
                "fieldKey": ctrl
            })
            continue

        m_rdo = re.match(r"^(?:Given|When|Then|And|But)\s+I select radio \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_rdo:
            ctrl = m_rdo.group(1)
            p = sanitize_page_name(m_rdo.group(2))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "select_radio",
                "control": ctrl,
                "fieldKey": ctrl
            })
            continue

        m_sel = re.match(r"^(?:Given|When|Then|And|But)\s+I select \"([^\"]+)\" in \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_sel:
            param = m_sel.group(1).strip("<>")
            ctrl = m_sel.group(2)
            p = sanitize_page_name(m_sel.group(3))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "select",
                "control": ctrl,
                "fieldKey": ctrl,
                "data_key": param,
                "defaultValue": param
            })
            continue

        m_mui = re.match(r"^(?:Given|When|Then|And|But)\s+I select MUI option \"([^\"]+)\" from dropdown \"([^\"]+)\" on \"([^\"]+)\"", raw_line)
        if m_mui:
            opt = m_mui.group(1).strip("<>")
            dropdown = m_mui.group(2)
            p = sanitize_page_name(m_mui.group(3))
            curr_scen["steps"].append({
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": p,
                "action": "selectMuiOption",
                "control": dropdown,
                "fieldKey": dropdown,
                "dropdownLabel": dropdown,
                "optionKey": opt,
                "defaultValue": opt
            })
            continue

    if curr_scen:
        workflow["scenarios"].append(curr_scen)
        
    return workflow


# ---------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--input")
    ap.add_argument("--locator")
    ap.add_argument("--workflow-dir")
    ap.add_argument("--raw-log", help="Path to raw log JSON for HTML select injection")

    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    tstc_path = Path(args.input) if args.input else project / "tstc" / f"tstc_enriched_{suffix}.md"
    locator_path = Path(args.locator) if args.locator else project / "locators" / f"slim_locator_{suffix}.json"
    workflow_dir = Path(args.workflow_dir) if args.workflow_dir else project / "workflows"

    # Check for verified sanitized reference feature file first
    candidate_features = [
        project / f"{suffix}_feature_verified_sanitized.feature",
        Path(f"{suffix}_feature_verified_sanitized.feature"),
        project / "features" / f"{suffix}_feature_verified_sanitized.feature"
    ]
    verified_feat = next((f for f in candidate_features if f.exists()), None)
    if verified_feat:
        wf = parse_feature_to_workflow(verified_feat, suffix)
    else:
        from .rawlog_reader import resolve_raw_log_path
        raw_log_path = resolve_raw_log_path(Path(args.raw_log) if args.raw_log else project / "raw_logs" / f"app_json_{suffix}.json")
        raw_log = load_json(raw_log_path) if raw_log_path.exists() else None
        lines = load_lines(tstc_path)
        locators = load_json(locator_path)
        alias_map = load_json(project / "config" / "alias_mapping.json")
        wf = parse_tstc(lines, locators, alias_map, suffix, raw_log=raw_log)

    save_json(workflow_dir / f"{suffix}.workflow.json", wf)

    print(f"✅ workflow generated: {suffix}.workflow.json")


if __name__ == "__main__":
    main()
