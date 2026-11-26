"""Prepare an execution snapshot and check evidence; does not launch browsers."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys
from uuid import uuid4


REQUIRED = (
    "features/recorded_journey.feature",
    "support/recorded_journey.steps.ts",
    "locators.json",
    "cucumber.js",
    "tsconfig.json",
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def check_bundle(root, selected):
    root = root.resolve(strict=True)
    source = (root / selected).resolve(strict=True)
    if source == root or root not in source.parents or not source.is_dir():
        raise ValueError("Select a bundle folder inside the repository.")
    for relative in REQUIRED:
        file = source / relative
        if not file.is_file() or not file.stat().st_size:
            raise ValueError("Missing or empty bundle file: " + str(file))
        if root not in file.resolve().parents:
            raise ValueError("Bundle files must stay inside the repository.")
    locators = read_json(source / "locators.json")
    if not isinstance(locators, dict) or not locators.get("start_url") or not isinstance(locators.get("controls"), dict):
        raise ValueError("locators.json must contain start_url and a controls object.")
    read_json(source / "tsconfig.json")
    steps = (source / "support/recorded_journey.steps.ts").read_text(encoding="utf-8-sig")
    config = (source / "cucumber.js").read_text(encoding="utf-8-sig")
    markers = ("RJ_BROWSER", "RJ_REPORT_DIR", "runtime.json", "AfterStep", "image/png")
    missing = [marker for marker in markers if marker not in steps]
    if missing or any(marker not in config for marker in ("RJ_REPORT_DIR", "html", "json")):
        raise ValueError(
            "The selected bundle needs the browser/report runtime from the supplied pipeline. "
            "Compare its cucumber.js and support/recorded_journey.steps.ts with the pipeline's "
            "CUCUMBER_JS and STEPS_TS templates, preserve custom changes, and refresh the review. "
            "Changing the Python runner alone does not update an existing bundle."
        )
    return source


def copy_ignores(directory, names):
    ignored = {"reports", "node_modules", "ms-playwright", "__pycache__", ".git"}
    for name in names:
        if name in ignored:
            continue
        file = Path(directory) / name
        if file.is_symlink() or (hasattr(file, "is_junction") and file.is_junction()):
            raise ValueError("Execution copies require real files, not links: " + str(file))
    return ignored.intersection(names)


def prepare(args):
    source = check_bundle(args.root, args.bundle)
    if args.check_only:
        print("Bundle structure and runtime markers are compatible: " + str(source))
        print("No browser execution or semantic review was performed.")
        return
    attempt_id = args.attempt_id or ("local-" + uuid4().hex)
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,150}", attempt_id):
        raise ValueError("Attempt identity must contain only letters, digits, underscores or hyphens.")
    attempt = (source.parent / "execution" / attempt_id).resolve()
    if args.root.resolve() not in attempt.parents or source in attempt.parents:
        raise ValueError("The execution folder must stay inside the repository and outside the selected bundle.")
    attempt.mkdir(parents=True, exist_ok=False)
    bundle = attempt / "bundle-before"
    shutil.copytree(source, bundle, ignore=copy_ignores)
    reports = bundle / "reports"
    reports.mkdir()
    values = {"bundle": str(bundle), "reports": str(reports)}
    if any("\n" in value or "\r" in value for value in values.values()):
        raise ValueError("Newlines are not supported in execution paths.")
    (attempt / "selection.json").write_text(
        json.dumps({"source_bundle": str(source), **values}, indent=2) + "\n", encoding="utf-8"
    )
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            for key, value in values.items():
                stream.write(key + "=" + value + "\n")
    print(json.dumps(values, indent=2))


def check_reports(args):
    reports = args.path.resolve(strict=True)
    for filename in ("cucumber.json", "cucumber.html", "runtime.json", "launch.json"):
        file = reports / filename
        if not file.is_file() or not file.stat().st_size:
            raise ValueError("Missing or empty execution evidence: " + str(file))
    runtime = read_json(reports / "runtime.json")
    launch = read_json(reports / "launch.json")
    headless = args.mode == "headless"
    if (
        runtime.get("requestedProfile") != args.browser
        or runtime.get("actualEngine") != args.browser
        or runtime.get("headless") is not headless
        or not runtime.get("version")
        or launch.get("browser") != args.browser
        or launch.get("headless") is not headless
    ):
        raise ValueError("Actual browser/mode evidence does not match the requested execution.")
    features = read_json(reports / "cucumber.json")
    if not isinstance(features, list):
        raise ValueError("Unexpected Cucumber JSON format.")
    scenarios = [
        element
        for feature in features
        for element in feature.get("elements", [])
        if element.get("type") == "scenario"
    ]
    if not scenarios:
        raise ValueError("The Cucumber report contains no executed scenarios.")
    step_count = 0
    for scenario in scenarios:
        steps = scenario.get("steps", [])
        if not steps:
            raise ValueError("A reported scenario contains no steps.")
        step_count += len(steps)
        records = [*steps, *scenario.get("before", []), *scenario.get("after", [])]
        for step in steps:
            records.extend(step.get("before", []))
            records.extend(step.get("after", []))
        if any(record.get("result", {}).get("status") != "passed" for record in records):
            raise ValueError("Cucumber reports failed, skipped, undefined or incomplete steps/hooks.")
    print(f"Verified {len(scenarios)} scenario(s), {step_count} step(s), {args.browser}, {args.mode}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_parser = commands.add_parser("prepare", help="Check and copy an existing bundle; no browser execution")
    prepare_parser.add_argument("--root", type=Path, default=Path.cwd())
    prepare_parser.add_argument("--bundle", required=True, type=Path)
    prepare_parser.add_argument("--attempt-id")
    prepare_parser.add_argument("--check-only", action="store_true")
    report_parser = commands.add_parser("reports", help="Check results from an already completed execution")
    report_parser.add_argument("--path", required=True, type=Path)
    report_parser.add_argument("--browser", required=True, choices=("firefox", "chromium"))
    report_parser.add_argument("--mode", required=True, choices=("headless", "headed"))
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            prepare(args)
        else:
            check_reports(args)
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        print("CI check failed: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
