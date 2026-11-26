#!/usr/bin/env python3
"""
execution_plan_generator.py  (Runner-agnostic version)

Generates execution_plan_<name>.json files for the MSS Test Execution Architecture.

Now fully runner-agnostic:
 - NO execution_type
 - NO "runner" field in the output plan
 - Same JSON works for both Cucumber + Playwright runners

Usage:
    python execution_plan_generator.py --project <project_root> --config <config_name>

Reads:
    <project>/execution_plans/config/<config_name>.json

Writes:
    <project>/execution_plans/execution_plan_<suffix>.json
"""

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


# ----------------------------
# Helpers
# ----------------------------

def derive_names(config_name: str) -> Dict[str, str]:
    """
    Given config_name (with or without .json), return:
       - config_basename
       - suffix  (strip optional 'config_')
       - output filename
    """
    base = config_name
    if base.lower().endswith(".json"):
        base = base[:-5]

    suffix = base[len("config_"):] if base.startswith("config_") else base
    plan_filename = f"execution_plan_{suffix}.json"

    return {
        "config_basename": base,
        "plan_suffix": suffix,
        "plan_filename": plan_filename,
    }


def load_json(path: Path) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=False)
    print(f"[✓] Generated plan: {path}")


def detect_role(scenario_name: str) -> str:
    """
    Lightweight role detector.
    """
    if scenario_name.startswith("Investor"):
        return "Investor"
    if scenario_name.startswith("Ops"):
        return "Ops"
    if scenario_name.startswith("RM"):
        return "RM"

    m = re.match(r"([A-Z][a-z]+)", scenario_name)
    if m:
        return m.group(1)

    return "Default"


def normalize_scenarios(
    scenario_chain: List[Union[str, Dict[str, Any]]],
    explicit_new_browser: Optional[List[str]] = None,
    auto_role_detection: bool = True,
) -> List[Dict[str, Any]]:
    """
    Convert scenario_chain into normalized form:
      [
        {
          "name": "Scenario1",
          "tag": "@Scenario1",
          "newBrowser": true/false,
          "role": "Investor"
        },
        ...
      ]
    """
    explicit_set = set(explicit_new_browser or [])
    scenarios: List[Dict[str, Any]] = []
    prev_role: Optional[str] = None

    for idx, entry in enumerate(scenario_chain):

        # String form
        if isinstance(entry, str):
            name = entry
            cfg_nb = None
            extra = {}

        # Dict form
        elif isinstance(entry, dict):
            if "name" not in entry:
                raise ValueError(f"Scenario dict missing 'name': {entry}")
            name = entry["name"]
            cfg_nb = entry.get("newBrowser")
            extra = {k: v for k, v in entry.items() if k not in ("name", "newBrowser")}

        else:
            raise TypeError(f"Scenario entry must be str or dict, got {type(entry)}")

        # Determine role
        role = extra.get("role") or (detect_role(name) if auto_role_detection else "Default")

        # Determine newBrowser
        if cfg_nb is not None:
            new_browser = bool(cfg_nb)
        elif name in explicit_set:
            new_browser = True
        elif idx == 0:
            new_browser = True
        else:
            new_browser = False

        # ---- ADD TAG HERE ----
        scen = {
            "name": name,
            "tag": f"@{name}",
            "newBrowser": new_browser,
            "role": role,
        }

        # Include additional user-defined fields
        scen.update(extra)

        scenarios.append(scen)
        prev_role = role

    return scenarios


def validate_chain(
    plan_name: str,
    driver_scenario: str,
    scenarios: List[Dict[str, Any]],
    browser: str,
    data_strategy: str,
) -> None:
    """
    Basic validations — runner removed.
    """
    names = [s["name"] for s in scenarios]

    if driver_scenario not in names:
        raise ValueError(
            f"driver_scenario '{driver_scenario}' not in scenario_chain for plan '{plan_name}'. "
            f"Available: {names}"
        )

    if not browser:
        raise ValueError(f"Browser must not be empty for plan '{plan_name}'.")

    if not data_strategy:
        raise ValueError(f"test_data_strategy / data_strategy must not be empty for plan '{plan_name}'.")


def build_plan_dict(config: Dict[str, Any], plan_suffix: str) -> Dict[str, Any]:
    """
    Build runner-agnostic execution plan.
    """
    scenario_chain = config.get("scenario_chain")
    if not scenario_chain:
        raise ValueError("'scenario_chain' must be a non-empty list.")

    plan_name = config.get("plan_name", plan_suffix)

    browser = config.get("browser", "firefox")

    data_strategy = (
        config.get("test_data_strategy")
        or config.get("data_strategy")
        or "driver_round_robin"
    )

    driver_scenario = config.get("driver_scenario")
    if not driver_scenario:
        last = scenario_chain[-1]
        driver_scenario = last["name"] if isinstance(last, dict) else last

    auto_role_detection = bool(config.get("auto_role_detection", True))
    explicit_new = config.get("new_browser_scenarios", [])

    scenarios = normalize_scenarios(
        scenario_chain=scenario_chain,
        explicit_new_browser=explicit_new,
        auto_role_detection=auto_role_detection,
    )

    validate_chain(
        plan_name=plan_name,
        driver_scenario=driver_scenario,
        scenarios=scenarios,
        browser=browser,
        data_strategy=data_strategy,
    )

    mode = config.get("script_type") or config.get("mode")

    chain = {
        "name": plan_name,
        "browser": browser,
        "driver_scenario": driver_scenario,
        "data_strategy": data_strategy,
        "scenarios": scenarios,
    }

    # ✅ ADD THIS (1 line)
    if "baseUrl" in config:
        chain["baseUrl"] = config["baseUrl"]

    if mode:
        chain["mode"] = mode

    # Runner NOT included — runner decides itself
    return {"chains": [chain]}


# ----------------------------
# CLI
# ----------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate execution_plan_<name>.json from config (runner-agnostic)."
    )
    parser.add_argument("--project", required=True, help="Path to project root.")
    parser.add_argument("--config", required=True, help="Config name (without path).")

    args = parser.parse_args()

    project_root = Path(args.project).resolve()
    names = derive_names(args.config)

    config_basename = names["config_basename"]
    plan_suffix = names["plan_suffix"]
    plan_filename = names["plan_filename"]

    config_path = project_root / "execution_plans" / "config" / f"{config_basename}.json"
    print(f"[i] Using config: {config_path}")

    config = load_json(config_path)

    plan_dict = build_plan_dict(config, plan_suffix)
    plan_path = project_root / "execution_plans" / plan_filename

    save_json(plan_path, plan_dict)
    print("[✓] Done.")


if __name__ == "__main__":
    main()
