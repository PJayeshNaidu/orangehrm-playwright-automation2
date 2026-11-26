#!/usr/bin/env python3
"""
rawlog_data_extractor.py
------------------------

Extract test data values from raw logs (app_json_*.json files) for use in
Gherkin Examples tables.

The raw logs capture actual user interactions including:
- Input field values (type: "input" with fieldName and value)
- Dropdown selections (type: "click" with isDropdownOption: true and text)
- Form submissions

This module extracts these values and maps them to the data keys used in
workflow JSON files, enabling Gherkin generation with real captured values.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from .rawlog_reader import RawLogReader


def load_raw_log(raw_log_path: Path) -> Dict[str, Any]:
    """Load either legacy or delta-encoded logs through the shared reader."""
    try:
        return RawLogReader(raw_log_path).data
    except Exception:
        return {}


def extract_input_values(raw_log: Dict[str, Any]) -> Dict[str, str]:
    """
    Extract final input values from raw log events.
    
    For each fieldName, we take the LAST value recorded (representing the
    final state after all keystrokes).
    
    Returns:
        Dict mapping fieldName -> final value
    """
    input_values: Dict[str, str] = {}
    
    events = raw_log.get("events", [])
    for event in events:
        if event.get("type") == "input":
            field_name = event.get("fieldName", "")
            value = event.get("value", "")
            if field_name:
                # Always overwrite to get the final value
                input_values[field_name] = value
    
    return input_values


def extract_dropdown_selections(raw_log: Dict[str, Any]) -> Dict[str, str]:
    """
    Extract dropdown/autocomplete selections from raw log events.

    Handles two event types:
    1. Click events with isDropdownOption: true or isMenuItem: true (MUI/autocomplete)
    2. select_change events for native HTML <select> elements

    Returns:
        Dict mapping inferred key -> selected value
    """
    selections: Dict[str, str] = {}

    events = raw_log.get("events", [])
    for event in events:
        if event.get("type") == "click":
            is_dropdown = event.get("isDropdownOption")
            is_menu_item = event.get("isMenuItem")

            if is_dropdown or is_menu_item:
                text = event.get("text", "")
                selector = event.get("selector", "")

                # Try to infer the field name from the selector
                # e.g., "li#devUser-option-0" -> "devUser"
                key = _infer_dropdown_key(selector, text, is_menu_item)
                if key and text:
                    selections[key] = text

        elif event.get("type") == "select_change":
            value = (event.get("value") or event.get("selectedText") or "").strip()
            if not value:
                continue
            key = _infer_select_change_key(event)
            if key:
                selections[key] = value

    return selections


def _infer_dropdown_key(selector: str, text: str, is_menu_item: bool = False) -> Optional[str]:
    """
    Infer a data key from a dropdown option selector or menu item.

    Uses selector ID patterns, common temporal/numeric patterns (months,
    years, percentages), and sanitized text.  No application-specific
    domain values are hardcoded.

    Examples:
    - "li#devUser-option-0" -> "devUser"
    - "li#month-option-3" -> "month"
    - Menu items: inferred from text content (e.g., "April" -> "month", "2026" -> "year")
    """
    # Try to extract from ID pattern: li#<fieldName>-option-N
    match = re.search(r'li#([a-zA-Z0-9_]+)-option-\d+', selector)
    if match:
        return match.group(1)

    # Try to extract from common listbox patterns
    match = re.search(r'id="([a-zA-Z0-9_]+)-option', selector)
    if match:
        return match.group(1)

    # For menu items, try to infer key from the text content
    if is_menu_item:
        text_lower = text.lower()

        # Month names (generic -- works for any app with month dropdowns)
        months = ["january", "february", "march", "april", "may", "june",
                  "july", "august", "september", "october", "november", "december"]
        if text_lower in months:
            return "month"

        # Year (4-digit number between 2000-2100)
        if text.isdigit() and 2000 <= int(text) <= 2100:
            return "year"

        # Percentage / amount (generic quantity-type selection)
        if text_lower in ("percentage", "amount"):
            return "quantity_type"

        # Sanitized text as key for all other menu items
        sanitized = re.sub(r'[^a-zA-Z0-9]+', '_', text).lower().strip('_')
        if sanitized and len(sanitized) <= 30:
            return sanitized

    # Fallback: if text looks like an email, use "email" key
    if "@" in text:
        return "email"

    return None


def _infer_select_change_key(event: Dict[str, Any]) -> Optional[str]:
    """
    Infer a data key from a native HTML <select> change event.

    Fully generic -- derives the key from the event metadata without
    any application-specific pattern matching.

    Priority:
    1. fieldName if non-empty (e.g. "id_select_ethnic_group" -> "ethnic_group")
    2. label text sanitized to a snake_case key (e.g. "-- Select -- Gender" -> "gender")
    3. Selector-based extraction as fallback
    """
    field_name = (event.get("fieldName") or "").strip()
    if field_name:
        key = re.sub(r'^(id_)?(select_)?', '', field_name)
        key = re.sub(r'[^a-zA-Z0-9]+', '_', key).strip('_').lower()
        if key:
            return key

    # Generic label-based key: strip placeholder text and sanitize
    label = (event.get("label") or "").strip()
    if label:
        # Remove common placeholder prefixes like "-- Select --", "Choose..."
        cleaned = re.sub(r'^[-\s]*(select|choose|pick|option)[-\s]*', '', label, flags=re.IGNORECASE).strip()
        # Remove remaining leading/trailing punctuation and whitespace
        cleaned = re.sub(r'^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$', '', cleaned)
        if cleaned:
            key = re.sub(r'[^a-zA-Z0-9]+', '_', cleaned).strip('_').lower()
            if key and len(key) <= 40:
                return key

    # Fallback: try to extract from selector
    selector = event.get("selector", "")
    match = re.search(r'select#([a-zA-Z0-9_]+)', selector)
    if match:
        key = re.sub(r'^(id_)?(select_)?', '', match.group(1))
        key = re.sub(r'[^a-zA-Z0-9]+', '_', key).strip('_').lower()
        if key:
            return key

    return None


def extract_select_options(raw_log: Dict[str, Any]) -> Dict[str, List[Dict[str, str]]]:
    """
    Extract all available options captured from native HTML <select> elements.

    The recorder (codegen_with_screenshots.js) now captures an
    ``availableOptions`` array on every ``select_change`` event.  This
    function collects them keyed by the inferred field name so that
    downstream stages can use the full option list (e.g. for test-data
    generation or validation of dropdown completeness).

    Returns:
        Dict mapping field_key -> list of {value, text} dicts.
    """
    options_by_field: Dict[str, List[Dict[str, str]]] = {}

    for event in raw_log.get("events", []):
        if event.get("type") != "select_change":
            continue
        available = event.get("availableOptions")
        if not available:
            continue

        key = _infer_select_change_key(event)
        if not key:
            continue

        # Keep the first (most complete) capture per field
        if key not in options_by_field:
            options_by_field[key] = [
                {"value": opt.get("value", ""), "text": opt.get("text", "")}
                for opt in available
            ]

    return options_by_field


def extract_form_data(raw_log: Dict[str, Any]) -> Dict[str, str]:
    """
    Extract all form data from raw logs.
    
    Combines input values and dropdown selections into a single dict.
    Input values (what was typed) are preserved separately from dropdown
    selections (what was clicked/selected).
    
    For fields with both input and dropdown (e.g., autocomplete fields),
    - The input key retains the typed value (e.g., "sesha")
    - A new key with "_selected" suffix stores the dropdown value
    """
    data: Dict[str, str] = {}
    
    # Get input field values first
    input_values = extract_input_values(raw_log)
    data.update(input_values)
    
    # Get dropdown selections - store with a suffix if same key exists
    dropdown_values = extract_dropdown_selections(raw_log)
    for key, value in dropdown_values.items():
        if key in data and data[key] != value:
            # Same field had a typed value - store dropdown separately
            data[f"{key}_selected"] = value
        else:
            data[key] = value
    
    return data
    
    return data


def normalize_key(key: str) -> str:
    """
    Normalize a data key for consistent matching.
    
    - Convert to lowercase
    - Remove common prefixes (txt_, btn_, opt_, inp_, etc.)
    - Normalize hyphens and periods to underscores
    - Convert camelCase to snake_case
    """
    key = key.lower()
    
    # Remove common control prefixes
    prefixes = ("txt_", "btn_", "opt_", "chk_", "rad_", "rdo_", "lnk_", "mnu_", "acc_", "inp_")
    for prefix in prefixes:
        if key.startswith(prefix):
            key = key[len(prefix):]
            break
    
    # Normalize hyphens and periods to underscores
    key = key.replace("-", "_").replace(".", "_")

    # Convert camelCase to snake_case
    key = re.sub(r'([a-z])([A-Z])', r'\1_\2', key).lower()
    
    return key


def match_workflow_keys_to_rawlog(
    workflow_keys: List[str],
    raw_log_data: Dict[str, str],
) -> Dict[str, str]:
    """
    Match workflow data keys to raw log extracted values.
    
    Uses fuzzy matching to handle naming variations between workflow
    keys (e.g., "devuser", "devuserEmail") and raw log field names
    (e.g., "devUser", "devUser_selected").
    
    Matching priority:
    1. Keys ending in "Email" or containing "selected" -> prefer _selected values
    2. Direct normalized match
    3. Partial match (excluding _selected for non-email keys)
    4. Email-specific fallback (value contains @)
    
    Args:
        workflow_keys: List of data keys from workflow JSON
        raw_log_data: Dict of extracted raw log values
        
    Returns:
        Dict mapping workflow key -> actual value from raw log
    """
    matched: Dict[str, str] = {}
    
    # Normalize raw log keys for matching
    normalized_raw: Dict[str, Tuple[str, str]] = {}
    for raw_key, value in raw_log_data.items():
        norm = normalize_key(raw_key)
        normalized_raw[norm] = (raw_key, value)
    
    for wf_key in workflow_keys:
        wf_norm = normalize_key(wf_key)
        is_email_key = "email" in wf_norm.lower()
        is_selected_key = "selected" in wf_norm.lower() or "option" in wf_norm.lower()
        
        # For email/selected keys, prefer _selected values
        if is_email_key or is_selected_key:
            # First try to find a matching _selected value
            base_norm = wf_norm.replace("email", "").replace("selected", "").replace("option", "").strip("_")
            selected_key = f"{base_norm}_selected"
            if selected_key in normalized_raw:
                matched[wf_key] = normalized_raw[selected_key][1]
                continue
            
            # Also try direct match with _selected suffix
            for norm_raw, (raw_key, value) in normalized_raw.items():
                if norm_raw.endswith("_selected"):
                    # Check if base matches
                    raw_base = norm_raw.replace("_selected", "")
                    if base_norm in raw_base or raw_base in base_norm:
                        matched[wf_key] = value
                        break
            
            if wf_key in matched:
                continue
            
            # Fallback: any value containing @
            for raw_key, value in raw_log_data.items():
                if "@" in value:
                    matched[wf_key] = value
                    break
            continue
        
        # Direct match (non-email keys)
        if wf_norm in normalized_raw:
            matched[wf_key] = normalized_raw[wf_norm][1]
            continue
        
        # Compact match without underscores (e.g. "username" vs "user_name" or "postalcode" vs "postal_code")
        wf_compact = wf_norm.replace("_", "")
        for norm_raw, (raw_key, value) in normalized_raw.items():
            if norm_raw.replace("_", "") == wf_compact:
                matched[wf_key] = value
                break
        if wf_key in matched:
            continue

        # Partial match - but exclude _selected values for non-email keys
        for norm_raw, (raw_key, value) in normalized_raw.items():
            if "_selected" in norm_raw:
                continue  # Skip _selected for non-email keys
            if wf_norm in norm_raw or norm_raw in wf_norm:
                matched[wf_key] = value
                break
    
    return matched


def extract_testdata_for_workflow(
    workflow_path: Path,
    raw_logs_dir: Path,
    scenario_suffix: str,
) -> Dict[str, Dict[str, str]]:
    """
    Extract test data for all scenarios in a workflow from raw logs.
    
    Args:
        workflow_path: Path to the workflow JSON file
        raw_logs_dir: Directory containing raw log files
        scenario_suffix: Scenario suffix (e.g., "DevLogintoApp")
        
    Returns:
        Dict mapping scenario_name -> {data_key: actual_value}
    """
    # Load workflow
    if not workflow_path.exists():
        return {}
    
    workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
    
    # Find matching raw log file
    raw_log_path = raw_logs_dir / f"app_json_{scenario_suffix}.json"
    if not raw_log_path.exists():
        # Try alternative naming patterns
        for p in raw_logs_dir.glob(f"*{scenario_suffix}*.json"):
            raw_log_path = p
            break
    
    raw_log = load_raw_log(raw_log_path)
    raw_log_data = extract_form_data(raw_log)
    
    # Also extract default values from workflow
    default_values: Dict[str, str] = {}
    
    result: Dict[str, Dict[str, str]] = {}
    
    for scenario in workflow.get("scenarios", []):
        scenario_name = scenario.get("name", "")
        
        # Collect all data keys used in this scenario
        data_keys: List[str] = []
        
        for step in scenario.get("steps", []):
            # Check for data field
            data = step.get("data", "")
            if data and data.startswith("<") and data.endswith(">"):
                key = data.strip("<>")
                if key not in data_keys:
                    data_keys.append(key)
            
            # Check for extended metadata keys
            text_key = step.get("textKey")
            if text_key and text_key not in data_keys:
                data_keys.append(text_key)
                # Also store default value if available
                if step.get("defaultValue"):
                    default_values[text_key] = step["defaultValue"]
            
            option_key = step.get("optionKey")
            if option_key and option_key not in data_keys:
                data_keys.append(option_key)
                if step.get("defaultValue"):
                    default_values[option_key] = step["defaultValue"]
        
        # Collect keys from examples
        for example in scenario.get("examples", []):
            for key in example.keys():
                if key not in data_keys:
                    data_keys.append(key)
                # Store example value as default if provided
                if example.get(key):
                    default_values[key] = example[key]
        
        # Match keys to raw log values
        matched = match_workflow_keys_to_rawlog(data_keys, raw_log_data)
        
        # Fill in defaults for unmatched keys
        for key in data_keys:
            if key not in matched:
                if key in default_values:
                    matched[key] = default_values[key]
                else:
                    # Use key name as placeholder
                    matched[key] = f"<{key}>"
        
        # Store result with original name
        result[scenario_name] = matched
        
        # Also store with normalized name (without "Test Scenario: " prefix)
        # to handle cases where TSTC parsing strips the prefix
        normalized_name = scenario_name
        if normalized_name.startswith("Test Scenario: "):
            normalized_name = normalized_name[len("Test Scenario: "):]
            result[normalized_name] = matched
    
    return result


def get_inline_example_values(
    workflow_path: Path,
    raw_logs_dir: Path,
    scenario_suffix: str,
    scenario_index: int = 0,
) -> Dict[str, str]:
    """
    Get inline example values for a specific scenario.
    
    Convenience function for use in Gherkin generation.
    
    Args:
        workflow_path: Path to workflow JSON
        raw_logs_dir: Directory with raw logs
        scenario_suffix: Scenario suffix
        scenario_index: 0-based index of scenario in workflow
        
    Returns:
        Dict of data_key -> actual_value for the Examples table
    """
    all_data = extract_testdata_for_workflow(
        workflow_path, raw_logs_dir, scenario_suffix
    )
    
    # Get scenario by index
    scenarios = list(all_data.values())
    if scenario_index < len(scenarios):
        return scenarios[scenario_index]
    
    return {}


# CLI for testing
if __name__ == "__main__":
    import argparse
    
    ap = argparse.ArgumentParser(description="Extract test data from raw logs")
    ap.add_argument("--workflow", required=True, help="Path to workflow JSON")
    ap.add_argument("--raw-logs-dir", required=True, help="Directory with raw logs")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix")
    ap.add_argument("--debug", action="store_true")
    
    args = ap.parse_args()
    
    result = extract_testdata_for_workflow(
        Path(args.workflow),
        Path(args.raw_logs_dir),
        args.scenario_suffix,
    )
    
    print(json.dumps(result, indent=2))
