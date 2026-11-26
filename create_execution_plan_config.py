"""
create_execution_plan_config.py — Build the config JSON consumed by the
execution-plan generator.

Creates:  <project>/execution_plans/config/config_<name>.json

That config is later fed to `src/execution_plan_generator.py` (via
`--config config_<name>.json`) to produce the runnable execution plan.

The interactive experience (pick project → pick feature files → chain scenarios
→ fill parameters) lives in `menu.py`, which calls the helper functions here
(`discover_feature_files`, `parse_scenarios`, `build_config`, `write_config`).
This module stays dependency-free (stdlib only) so it also works as a plain CLI
and through the compiled `exe -m create_execution_plan_config ...` dispatch.

Usage (CLI):
    python create_execution_plan_config.py \
        --project banking_app --config login_transfer \
        --scenario login_Scenario1 --scenario transfer_fund_Scenario1 \
        --driver-scenario login_Scenario1 \
        --new-browser-scenario login_Scenario1 \
        --base-url http://localhost:3000 --browser chromium
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Windows consoles default to cp1252; the compiled exe / menu launcher force UTF-8,
# but a bare `python create_execution_plan_config.py` may not. Make stdout tolerant
# so the ✅ status line can never crash the run.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Canonical option lists (kept here so menu.py and the CLI share one source).
BROWSERS = ["chromium", "firefox", "webkit"]
DATA_STRATEGIES = ["driver_round_robin", "per_scenario", "global_dataset"]
SCRIPT_TYPES = ["short", "long"]

# A scenario tag looks like @<suffix>_Scenario<N> (e.g. @transfer_fund_Scenario1).
_SCENARIO_TAG_RE = re.compile(r"^@\w+_Scenario\d+$")


def discover_feature_files(project: str) -> list[Path]:
    """
    Return the sorted list of *.feature files for a project.

    Looks under <project>/features first, falling back to <project>/src/features
    (matching gherkin_chain_builder's resolution). `project` may be a bare name
    or a full path.
    """
    project_root = Path(project)
    feature_root = project_root / "features"
    if not feature_root.is_dir():
        alt_root = project_root / "src" / "features"
        if alt_root.is_dir():
            feature_root = alt_root
    if not feature_root.is_dir():
        return []
    return sorted(feature_root.glob("*.feature"))


def _resolve_scenario_tag(tags: list[str]) -> str | None:
    """Pick the scenario tag from a tag line's tokens.

    Prefer a token shaped like @<suffix>_Scenario<N>; otherwise fall back to the
    first @-token on the line.
    """
    for tag in tags:
        if _SCENARIO_TAG_RE.match(tag):
            return tag
    for tag in tags:
        if tag.startswith("@"):
            return tag
    return None


def parse_scenarios(feature_path: Path) -> list[dict]:
    """
    Parse a .feature file into its chainable scenarios.

    Returns a list of {"name": <tag without @>, "title": <human title>,
    "kind": "outline"|"scenario"} in file order. Scenarios without a resolvable
    tag are skipped (they cannot be referenced from a config). The feature-level
    tag (the one before `Feature:`) is naturally excluded because it is consumed
    by the `Feature:` line, not a `Scenario:` line.
    """
    lines = feature_path.read_text(encoding="utf-8").splitlines()
    scenarios: list[dict] = []
    pending_tags: list[str] = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("@"):
            pending_tags = stripped.split()
            continue

        low = stripped.lower()
        if low.startswith("scenario outline:") or low.startswith("scenario:"):
            kind = "outline" if low.startswith("scenario outline:") else "scenario"
            title = stripped.split(":", 1)[1].strip() if ":" in stripped else ""
            tag = _resolve_scenario_tag(pending_tags)
            pending_tags = []
            if tag:
                scenarios.append(
                    {"name": tag.lstrip("@"), "title": title or "(untitled)", "kind": kind}
                )
        elif low.startswith("feature:"):
            # Consume the feature-level tag so it can't attach to a scenario.
            pending_tags = []

    return scenarios


def build_config(
    plan_name: str,
    base_url: str,
    browser: str,
    test_data_strategy: str,
    driver_scenario: str,
    scenario_chain: list[str],
    new_browser_scenarios: list[str],
    auto_role_detection: bool = True,
    script_type: str | None = None,
) -> dict:
    """
    Assemble the config dict in the canonical key order used by existing configs.

    `baseUrl` is omitted when blank and `script_type` is omitted when unset; the
    other core fields plus `auto_role_detection` are always included.
    """
    config: dict = {"plan_name": plan_name}
    if base_url:
        config["baseUrl"] = base_url
    config["browser"] = browser
    config["test_data_strategy"] = test_data_strategy
    config["driver_scenario"] = driver_scenario
    config["scenario_chain"] = list(scenario_chain)
    config["new_browser_scenarios"] = list(new_browser_scenarios)
    config["auto_role_detection"] = bool(auto_role_detection)
    if script_type:
        config["script_type"] = script_type
    return config


def _normalize_config_name(config_name: str) -> str:
    """Strip a leading 'config_' and/or trailing '.json' from a config name."""
    name = config_name.strip()
    if name.endswith(".json"):
        name = name[: -len(".json")]
    if name.startswith("config_"):
        name = name[len("config_"):]
    return name


def write_config(project: str, config_name: str, config: dict) -> Path:
    """
    Write config to <project>/execution_plans/config/config_<name>.json.
    Creates parent directories if needed. Returns the path written.
    """
    name = _normalize_config_name(config_name)
    out_dir = Path(project) / "execution_plans" / "config"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"config_{name}.json"
    out_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    return out_path


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Create an execution-plan config JSON at "
        "<project>/execution_plans/config/config_<name>.json"
    )
    ap.add_argument("--project", required=True, help="Project directory (name or path)")
    ap.add_argument("--config", required=True, help="Config name (e.g. login_transfer)")
    ap.add_argument(
        "--scenario",
        dest="scenario_chain",
        action="append",
        required=True,
        metavar="NAME",
        help="Scenario name to chain (repeatable, in order). e.g. login_Scenario1",
    )
    ap.add_argument("--plan-name", default=None, help="plan_name (default: the config name)")
    ap.add_argument("--base-url", default="", help="baseUrl (omitted from config if blank)")
    ap.add_argument("--browser", default="chromium", choices=BROWSERS)
    ap.add_argument("--data-strategy", default="driver_round_robin", choices=DATA_STRATEGIES)
    ap.add_argument(
        "--driver-scenario",
        default=None,
        help="driver_scenario (default: first scenario in the chain)",
    )
    ap.add_argument(
        "--new-browser-scenario",
        dest="new_browser_scenarios",
        action="append",
        default=None,
        metavar="NAME",
        help="Scenario that forces a new browser (repeatable).",
    )
    ap.add_argument("--auto-role-detection", dest="auto_role_detection", action="store_true", default=True)
    ap.add_argument("--no-auto-role-detection", dest="auto_role_detection", action="store_false")
    ap.add_argument("--script-type", default=None, choices=SCRIPT_TYPES)
    args = ap.parse_args()

    scenario_chain = args.scenario_chain or []
    if not scenario_chain:
        print("ERROR: at least one --scenario is required.", file=sys.stderr)
        sys.exit(1)

    driver_scenario = args.driver_scenario or scenario_chain[0]
    if driver_scenario not in scenario_chain:
        print(
            f"ERROR: --driver-scenario '{driver_scenario}' is not in the scenario chain "
            f"{scenario_chain}.",
            file=sys.stderr,
        )
        sys.exit(1)

    new_browser = args.new_browser_scenarios or []
    unknown = [s for s in new_browser if s not in scenario_chain]
    if unknown:
        print(
            f"ERROR: --new-browser-scenario values not in the chain: {unknown}",
            file=sys.stderr,
        )
        sys.exit(1)

    config = build_config(
        plan_name=args.plan_name or _normalize_config_name(args.config),
        base_url=args.base_url,
        browser=args.browser,
        test_data_strategy=args.data_strategy,
        driver_scenario=driver_scenario,
        scenario_chain=scenario_chain,
        new_browser_scenarios=new_browser,
        auto_role_detection=args.auto_role_detection,
        script_type=args.script_type,
    )
    out_path = write_config(args.project, args.config, config)
    print(f"✅ Execution-plan config written to: {out_path}")


if __name__ == "__main__":
    main()
