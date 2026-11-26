#!/usr/bin/env python3
"""
testdata_binder.py
------------------
Generate scenario-level test data JSON files from a workflow JSON.

Usage:
  python testdata_binder.py --project <project> --scenario-suffix <suffix>

Reads:
  <project>/workflows/<scenario-suffix>.workflow.json

Generates:
  <project>/testdata/<scenario-suffix>_ScenarioN.json
"""

import json
import argparse
from pathlib import Path
from typing import Any, Dict, List, Optional, Set


# -------------------------------------------------------------------
# Normalization helper
# -------------------------------------------------------------------

def normalize_data_key(key: str) -> str:
    """
    Normalize workflow data placeholders.

    Examples:
      "<<username>>" -> "username"
      "<username>" -> "username"
      "<amount>"   -> "amount"
      "username"   -> "username"
    """
    if not isinstance(key, str):
        return ""
    key = key.strip()
    # Handle double brackets <<key>> first
    if key.startswith("<<") and key.endswith(">>"):
        return key[2:-2].strip()
    # Handle single brackets <key>
    if key.startswith("<") and key.endswith(">"):
        return key[1:-1].strip()
    return key


# -------------------------------------------------------------------
# Data extraction
# -------------------------------------------------------------------

def extract_data_keys(scenario: Dict) -> Dict[str, any]:
    """
    Extract normalized business data keys from scenario steps.
    
    Looks for:
    - step["data"] placeholders like "<username>"
    - step["optionKey"] from selectMuiOption actions (with defaultValue)
    - step["textKey"] from clickByText actions (with defaultValue)
    
    Returns dict of {key: default_value} to preserve defaults from workflow
    """
    keys: Dict[str, any] = {}

    for step in scenario.get("steps", []):
        action = step.get("action", "").lower()
        
        # Handle data placeholders like "<username>"
        step_data = step.get("data")
        if isinstance(step_data, str):
            key = normalize_data_key(step_data)
            if key and key != step_data and key not in keys:
                keys[key] = get_default_value_for_key(key)
        
        # Handle selectMuiOption actions - extract optionKey and defaultValue
        if action == "selectmuioption":
            option_key = step.get("optionKey", "")
            default_value = step.get("defaultValue", "")
            if option_key and option_key not in keys:
                keys[option_key] = default_value
        
        # Handle clickByText actions - extract textKey and defaultValue
        if action == "clickbytext":
            text_key = step.get("textKey", "")
            default_value = step.get("defaultValue", "")
            if text_key and text_key not in keys:
                keys[text_key] = default_value

    return keys


def get_default_value_for_key(key: str) -> any:
    """
    Return a default/template value for special data keys.
    Helps users understand the expected format.
    """
    if key == "targetRow":
        # targetRow can be an index (0-based) or a column/value identifier
        return {
            "_comment": "Specify row by index (0-based) OR by column/value",
            "index": 0,
            "column": "",
            "value": ""
        }
    return ""

# -------------------------------------------------------------------
# Raw log extraction helpers
# -------------------------------------------------------------------

def _load_rawlog_values(
    raw_logs_dir: Path,
    scenario_suffix: str,
    data_keys: List[str],
) -> Dict[str, str]:
    """
    Extract actual input/dropdown values from raw logs and match to data keys.
    Returns dict of {data_key: actual_value} for keys that were found.
    """
    try:
        from .rawlog_data_extractor import (
            load_raw_log,
            extract_form_data,
            match_workflow_keys_to_rawlog,
        )
    except ImportError:
        # Fallback for direct script execution
        try:
            from rawlog_data_extractor import (
                load_raw_log,
                extract_form_data,
                match_workflow_keys_to_rawlog,
            )
        except ImportError:
            return {}

    # Find the matching raw log file
    raw_log_path = raw_logs_dir / f"app_json_{scenario_suffix}.json"
    if not raw_log_path.exists():
        # Try alternative naming patterns
        for p in raw_logs_dir.glob(f"*{scenario_suffix}*.json"):
            raw_log_path = p
            break

    if not raw_log_path.exists():
        return {}

    raw_log = load_raw_log(raw_log_path)
    if not raw_log:
        return {}

    raw_log_data = extract_form_data(raw_log)
    if not raw_log_data:
        return {}

    return match_workflow_keys_to_rawlog(data_keys, raw_log_data)


# -------------------------------------------------------------------
# Main generation logic
# -------------------------------------------------------------------

def generate_testdata_files(
    project: Path,
    scenario_suffix: str,
    raw_logs_dir: Path | None = None,
):
    workflows_dir = project / "workflows"
    testdata_dir = project / "testdata"
    raw_logs_dir = raw_logs_dir or (project / "raw_logs")

    workflow_file = workflows_dir / f"{scenario_suffix}.workflow.json"

    if not workflow_file.exists():
        raise FileNotFoundError(
            f"Workflow file not found: {workflow_file}"
        )

    workflow = json.loads(workflow_file.read_text(encoding="utf-8"))
    scenarios = workflow.get("scenarios", [])

    if not scenarios:
        print(f"⚠ No scenarios found in {workflow_file.name}")
        return

    testdata_dir.mkdir(parents=True, exist_ok=True)

    # Extract actual values from raw logs once (shared across scenarios)
    # We collect ALL possible data keys first, then match in bulk
    all_data_keys: List[str] = []
    for scenario in scenarios:
        for key in extract_data_keys(scenario).keys():
            if key not in all_data_keys:
                all_data_keys.append(key)

    rawlog_values: Dict[str, str] = {}
    if raw_logs_dir.exists():
        rawlog_values = _load_rawlog_values(
            raw_logs_dir, scenario_suffix, all_data_keys
        )
        if rawlog_values:
            print(f"📋 Extracted {len(rawlog_values)} value(s) from raw logs")

    for idx, scenario in enumerate(scenarios, start=1):
        scenario_id = f"{scenario_suffix}_Scenario{idx}"
        data_keys = extract_data_keys(scenario)
        if not data_keys:
            print(f"⚠ No data keys for {scenario_id} — generating empty file")

        # Priority: raw log value > workflow defaultValue > empty
        testdata = {}
        for key, default_val in data_keys.items():
            if key in rawlog_values and rawlog_values[key]:
                # Actual value captured from raw log (e.g. typed "sesha")
                testdata[key] = rawlog_values[key]
            elif default_val is not None and default_val != "":
                testdata[key] = default_val
            else:
                testdata[key] = get_default_value_for_key(key)

        out_path = testdata_dir / f"{scenario_id}.json"
        out_path.write_text(
            json.dumps(testdata, indent=2),
            encoding="utf-8"
        )

        print(f"🧪 Generated test data: {out_path}")


# -------------------------------------------------------------------
# CLI
# -------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Generate scenario test data from workflow JSON"
    )
    parser.add_argument(
        "--project",
        required=True,
        help="Project folder (contains workflows/ and testdata/)",
    )
    parser.add_argument(
        "--scenario-suffix",
        required=True,
        help="Scenario suffix (e.g., LoginToApp, TransferFunds)",
    )
    parser.add_argument(
        "--raw-logs-dir",
        required=False,
        default=None,
        help="Directory containing raw logs (app_json_*.json). Default: <project>/raw_logs",
    )

    args = parser.parse_args()

    project = Path(args.project)
    if not project.exists():
        raise FileNotFoundError(f"Project not found: {project}")

    raw_logs_dir = Path(args.raw_logs_dir) if args.raw_logs_dir else None
    generate_testdata_files(project, args.scenario_suffix, raw_logs_dir=raw_logs_dir)


if __name__ == "__main__":
    main()
