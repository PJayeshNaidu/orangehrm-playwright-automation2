"""Explicit local-example and public-SauceDemo suites for the recorded-journey CLI.

This module does not approve or execute client journeys. It calls the pipeline's
existing run function for allowlisted example fixtures and collects real output.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from functools import partial
import hashlib
from html import escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import threading
import time
import zipfile
from uuid import uuid4


PROFILES = ("firefox", "chromium", "webkit", "chrome", "msedge")
SAUCEDEMO_URL = "https://www.saucedemo.com/"
SUITES = {
    "local": {"file": "demo-inputs.json", "kind": "synthetic-local-demo", "environment": "par",
              "scenarios": ["PS_01", "PS_02"], "scope": "synthetic_demo_only"},
    "saucedemo": {"file": "saucedemo-cases.json", "kind": "public-saucedemo", "environment": "dev",
                  "scenarios": ["SD_01", "SD_02"], "scope": "public_saucedemo_fixture"},
}


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def save(file, content):
    file.parent.mkdir(parents=True, exist_ok=True)
    temporary = file.with_name(file.name + ".tmp-" + uuid4().hex)
    temporary.write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")
    temporary.replace(file)


def read(file):
    return json.loads(file.read_text(encoding="utf-8-sig"))


def inside(root, relative):
    result = (root / relative).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError("Path escapes the intended workspace")
    return result


def definitions(root, suite="local"):
    policy = SUITES[suite]
    data = read(root / "reference" / policy["file"])
    if data.get("kind") != policy["kind"]:
        raise ValueError("Unexpected fixture kind for selected suite")
    if suite == "saucedemo" and data.get("target_url") != SAUCEDEMO_URL:
        raise ValueError("SauceDemo suite target must remain the allowlisted public demo")
    return data["cases"]


def prepare_saucedemo(root, config, steps, tsconfig, sync_runtime):
    source = read(root / "reference/saucedemo-cases.json")
    for example in definitions(root, "saucedemo"):
        case = inside(root, example["environment"] + "_scn_logs/" + example["scenario"])
        case.mkdir(parents=True, exist_ok=True)
        manifest_file = case / "manifest.json"
        manifest = read(manifest_file) if manifest_file.exists() else {}
        if manifest and manifest.get("fixture_kind") != "public_saucedemo":
            raise ValueError("Refusing to replace a different case")
        inputs = case / "inputs"
        inputs.mkdir(exist_ok=True)
        authored = dict(example, origin=source["origin"], target_url=SAUCEDEMO_URL)
        case_file = inputs / "test_case.json"
        if case_file.exists() and read(case_file) != authored:
            raise ValueError("Authored input changed; preserve the existing case before rebuilding its baseline")
        if not case_file.exists():
            save(case_file, authored)
            save(inputs / "report.json", {"kind": "authored_expectations", "title": example["title"], "execution_status": "not_run"})
            (inputs / "report.html").write_text('<!doctype html><meta charset="utf-8"><title>Authored expectations</title><h1>'
                + escape(example["title"]) + '</h1><p>Hand-authored public-demo expectations; not a browser recording or execution result.</p>', encoding="utf-8")
        generated = case / "generated"
        if not generated.exists():
            (generated / "features").mkdir(parents=True)
            (generated / "support").mkdir()
            (generated / "testdata/files").mkdir(parents=True)
            (generated / "features/recorded_journey.feature").write_text(example["feature"], encoding="utf-8")
            (generated / "support/recorded_journey.steps.ts").write_text(steps, encoding="utf-8")
            (generated / "cucumber.js").write_text(config, encoding="utf-8")
            (generated / "tsconfig.json").write_text(tsconfig, encoding="utf-8")
            save(generated / "locators.json", {"start_url": SAUCEDEMO_URL, "controls": source["controls"]})
            save(generated / "report.json", {"kind": "authored_fixture_baseline", "source": "inputs/test_case.json",
                                             "browser_executed": False, "recording_claimed": False})
        refined = case / "refined"
        if not refined.exists():
            shutil.copytree(generated, refined)
        if sync_runtime:
            for relative, content in (("cucumber.js", config), ("support/recorded_journey.steps.ts", steps)):
                target = refined / relative
                if target.read_text(encoding="utf-8") != content:
                    backup = root / "archive" / ("runtime-before-" + uuid4().hex) / example["scenario"] / relative
                    backup.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(target, backup)
                    target.write_text(content, encoding="utf-8")
        (refined / "validation").mkdir(exist_ok=True)
        (refined / "reports").mkdir(exist_ok=True)
        (case / "execution").mkdir(exist_ok=True)
        if not (refined / "validation/review.json").exists():
            save(refined / "validation/review.json", {"status": "authored_public_demo_fixture", "semantic_review_completed": False,
                  "note": "Public smoke-test fixture, not production framework review approval."})
        if not manifest:
            save(manifest_file, {"fixture_kind": "public_saucedemo", "synthetic": False, "target_url": SAUCEDEMO_URL,
                "environment": example["environment"], "scenario": example["scenario"], "origin": source["origin"],
                "selected_inputs": {"test_case": {"path": "inputs/test_case.json", "sha256": hashlib.sha256(case_file.read_bytes()).hexdigest()}},
                "generated_feature": "generated/features/recorded_journey.feature", "refined_feature": "refined/features/recorded_journey.feature",
                "stage_status": {"inputs": "hand_authored", "generated": "authored_baseline", "refined": "public_demo_fixture", "execution": "not_run"}})
        print("Prepared SauceDemo case: " + example["scenario"])


def prepare_demo(root, generate, config, steps, sync_runtime):
    for example in definitions(root):
        environment, scenario = example["environment"], example["scenario"]
        case = inside(root, environment + "_scn_logs/" + scenario)
        case.mkdir(parents=True, exist_ok=True)
        manifest_file = case / "manifest.json"
        manifest = read(manifest_file) if manifest_file.exists() else {}
        if manifest and manifest.get("synthetic") is not True:
            raise ValueError("Refusing to change a non-synthetic case")
        for name, content in example["inputs"].items():
            target = inside(case / "inputs", name)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists() and target.read_text(encoding="utf-8") != content:
                raise ValueError("Existing input differs from the synthetic fixture: " + str(target))
            if not target.exists():
                target.write_text(content, encoding="utf-8")
        raw = case / "inputs" / example["raw_file"]
        generated = case / "generated"
        if not generated.exists():
            generate(raw, generated, scenario)
            (generated / "testdata/files/sample-upload.txt").write_text("Synthetic upload fixture.\n", encoding="utf-8")
        refined = case / "refined"
        if not refined.exists():
            shutil.copytree(generated, refined)
        for relative, content in (("cucumber.js", config), ("support/recorded_journey.steps.ts", steps)):
            target = refined / relative
            if sync_runtime and target.read_text(encoding="utf-8") != content:
                archive = root / "archive" / ("runtime-before-" + uuid4().hex) / environment / scenario / relative
                archive.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, archive)
                target.write_text(content, encoding="utf-8")
        (refined / "reports").mkdir(exist_ok=True)
        (refined / "validation").mkdir(exist_ok=True)
        (case / "execution").mkdir(exist_ok=True)
        review = {"status": "review_pending", "scope": "synthetic_demo_only", "semantic_review_completed": False}
        if not (refined / "validation/review.json").exists():
            save(refined / "validation/review.json", review)
        if not manifest:
            manifest = {"synthetic": True, "environment": environment, "scenario": scenario,
                        "stage_status": {"inputs": "synthetic_examples", "generated": "generated_from_synthetic_input",
                                         "refined": "copied_pending_review", "execution": "not_run"}}
            save(manifest_file, manifest)
        print("Prepared synthetic case: " + environment + "/" + scenario)
    database = root / "validation/knowledge.sqlite"
    if not database.exists():
        database.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(database) as connection:
            connection.execute("CREATE TABLE schema_info (name TEXT PRIMARY KEY, value TEXT NOT NULL)")
            connection.execute("INSERT INTO schema_info VALUES (?, ?)", ("scope", "synthetic_scaffold_only"))
            connection.execute("CREATE TABLE review_notes (environment TEXT, scenario TEXT, status TEXT, note TEXT)")
            connection.executemany("INSERT INTO review_notes VALUES (?, ?, ?, ?)", [
                (item["environment"], item["scenario"], "review_pending", "Synthetic scaffold case; semantic review is pending.")
                for item in definitions(root)
            ])


def selected_jobs(root, args):
    suite = getattr(args, "suite", "local")
    environment = args.environment or SUITES[suite]["environment"]
    scenarios = args.scenarios or SUITES[suite]["scenarios"]
    available = {(item["environment"], item["scenario"]) for item in definitions(root, suite)}
    if len(set(scenarios)) != len(scenarios) or len(set(args.browsers)) != len(args.browsers):
        raise ValueError("Duplicate scenario or browser selection")
    jobs = []
    for scenario in scenarios:
        if not re.fullmatch(r"[A-Z][A-Z0-9_]{1,39}", scenario) or (environment, scenario) not in available:
            raise ValueError("Unknown scenario for selected suite/environment: " + scenario)
        for profile in args.browsers:
            jobs.append({"id": "-".join((environment, scenario, profile, args.mode)),
                         "suite": suite, "environment": environment, "scenario": scenario,
                         "browser": profile, "mode": args.mode})
    if not jobs or len(jobs) > 256:
        raise ValueError("Select between 1 and 256 combinations")
    return jobs


def report_counts(file):
    features = read(file)
    if not isinstance(features, list) or any(not isinstance(feature, dict) for feature in features):
        raise ValueError("Unexpected Cucumber JSON shape")
    for feature in features:
        elements = feature.get("elements", [])
        if not isinstance(elements, list) or any(not isinstance(item, dict) for item in elements):
            raise ValueError("Unexpected Cucumber scenario shape")
        for item in elements:
            steps = item.get("steps", [])
            if not isinstance(steps, list) or any(not isinstance(step, dict) or not isinstance(step.get("result", {}), dict) for step in steps):
                raise ValueError("Unexpected Cucumber step shape")
    scenarios = [item for feature in features for item in feature.get("elements", []) if item.get("type") == "scenario"]
    statuses = [step.get("result", {}).get("status", "missing")
                for scenario in scenarios for step in scenario.get("steps", [])]
    return {"scenarios": len(scenarios), "steps": len(statuses),
            "passed_steps": statuses.count("passed"), "failed_steps": statuses.count("failed"),
            "other_steps": sum(status != "passed" and status != "failed" for status in statuses)}


def run_one(root, job, args, run_id, base_url, runner):
    case = inside(root, job["environment"] + "_scn_logs/" + job["scenario"])
    attempt = case / "execution" / (run_id + "-" + job["browser"] + "-" + job["mode"])
    suite = job.get("suite", "local")
    record = dict(job, started_at=timestamp(), start_monotonic=time.monotonic(), status="running",
                  validation_scope=SUITES[suite]["scope"], failure_probe=args.failure_probe, exit_code=None)
    try:
        manifest = read(case / "manifest.json")
        if suite == "local" and manifest.get("synthetic") is not True:
            raise ValueError("The local suite accepts only synthetic cases")
        if suite == "saucedemo" and (manifest.get("fixture_kind") != "public_saucedemo" or manifest.get("target_url") != SAUCEDEMO_URL):
            raise ValueError("The SauceDemo suite accepts only the allowlisted public-demo fixtures")
        attempt.mkdir(parents=True, exist_ok=False)
        if suite == "saucedemo" and any(not os.environ.get(key) for key in ("SAUCEDEMO_USERNAME", "SAUCEDEMO_PASSWORD")):
            raise ValueError("Set SAUCEDEMO_USERNAME and SAUCEDEMO_PASSWORD in this shell before execution")
        bundle = attempt / "bundle-before"
        shutil.copytree(case / "refined", bundle)
        for required in ("cucumber.js", "tsconfig.json", "locators.json", "support/recorded_journey.steps.ts",
                         "features/recorded_journey.feature"):
            if not (bundle / required).is_file():
                raise ValueError("Missing required bundle file: " + required)
        if suite == "saucedemo" and read(bundle / "locators.json").get("start_url") != SAUCEDEMO_URL:
            raise ValueError("SauceDemo locator target does not match the public demo")
        if args.failure_probe:
            feature = bundle / "features/recorded_journey.feature"
            text = feature.read_text(encoding="utf-8")
            if "    Examples:" not in text:
                raise ValueError("Failure probe expects the supplied Scenario Outline")
            feature.write_text(text.replace("    Examples:", "    And the local failure probe fails\n\n    Examples:", 1), encoding="utf-8")
        record["bundle_hashes"] = {
            file.relative_to(bundle).as_posix(): hashlib.sha256(file.read_bytes()).hexdigest()
            for file in sorted(bundle.rglob("*")) if file.is_file() and "reports" not in file.relative_to(bundle).parts
        }
        reports = attempt / "reports"
        reports.mkdir()
        code = runner(bundle, job["mode"] == "headless", base_url, str(args.qe_home) if args.qe_home else None,
                      browser=job["browser"], reports=reports, console=attempt / "console.log", timeout=args.timeout)
        if (reports / "launch.json").is_file():
            record["launch"] = read(reports / "launch.json")
        record["exit_code"] = code
        record["status"] = "passed" if code == 0 else "failed"
        if (reports / "runtime.json").is_file():
            record["runtime"] = read(reports / "runtime.json")
        elif code:
            record["status"] = "setup_error"
        if (reports / "cucumber.json").is_file():
            record["counts"] = report_counts(reports / "cucumber.json")
        else:
            record["evidence_error"] = "Cucumber JSON is missing"
        if not (reports / "cucumber.html").is_file():
            record["evidence_error"] = "Cucumber HTML is missing"
        if code == 0 and (not record.get("counts", {}).get("scenarios") or record.get("evidence_error")
                          or record.get("counts", {}).get("failed_steps") or record.get("counts", {}).get("other_steps")):
            record["status"] = "incomplete"
        runtime = record.get("runtime", {})
        expected_engine = "chromium" if job["browser"] in ("chrome", "msedge") else job["browser"]
        if code == 0 and (runtime.get("requestedProfile") != job["browser"]
                          or runtime.get("actualEngine") != expected_engine
                          or runtime.get("headless") is not (job["mode"] == "headless")
                          or not runtime.get("version")):
            record["status"] = "incomplete"
            record["evidence_error"] = "Browser metadata is missing or does not match the selection"
        if (reports / "evidence.json").is_file():
            record["screenshots"] = read(reports / "evidence.json")
        elif code:
            record["screenshots"] = [{"captured": False, "reason": "No screenshot record; inspect launch and console errors"}]
    except subprocess.TimeoutExpired:
        record["status"] = "incomplete"
        record["error"] = "Execution exceeded its timeout"
    except (Exception, SystemExit) as error:
        record["status"] = "setup_error"
        record["error"] = str(error)
    record["ended_at"] = timestamp()
    record["end_monotonic"] = time.monotonic()
    record["duration_seconds"] = round(record["end_monotonic"] - record["start_monotonic"], 3)
    if attempt.exists():
        save(attempt / "run-metadata.json", record)
        (attempt / "result.txt").write_text("status={}\nexit_code={}\n".format(record["status"], record["exit_code"]), encoding="utf-8")
    return record, attempt


def render_summary(directory, records, expected):
    directory.mkdir(parents=True, exist_ok=True)
    indexed = {item["id"]: item for item in records}
    rows = []
    for job in expected:
        row = indexed.get(job["id"], dict(job, status="incomplete", error="No result was received"))
        if row["status"] == "passed":
            try:
                reports = inside(directory, row["artifact_path"]) / "reports"
                counts = report_counts(reports / "cucumber.json")
                if not (reports / "cucumber.html").is_file() or not counts["scenarios"] or counts["failed_steps"] or counts["other_steps"]:
                    raise ValueError("Required execution report is missing, empty, or unsuccessful")
            except (OSError, KeyError, ValueError, TypeError) as error:
                row = dict(row, status="incomplete", evidence_error=str(error))
        rows.append(row)
    complete = len(indexed) == len(records) and len(rows) == len(records) and all(
        item["status"] == "passed" and not item.get("evidence_error") for item in rows
    )
    suites = sorted({item.get("suite", "local") for item in expected})
    summary = {"scope": "journey-automation-v1", "suites": suites, "status": "passed" if complete else "unsuccessful",
               "expected_count": len(expected), "received_count": len(records), "jobs": rows}
    save(directory / "summary.json", summary)
    body = []
    for item in rows:
        relative = item.get("artifact_path")
        html = directory / relative / "reports/cucumber.html" if relative else None
        link = '<a href="{}">Cucumber HTML</a>'.format(escape(relative + "/reports/cucumber.html", quote=True)) if html and html.is_file() else "Report unavailable"
        screenshots = item.get("screenshots", [])
        evidence = "{} screenshot(s)".format(sum(bool(image.get("captured")) for image in screenshots))
        details = item.get("error") or item.get("evidence_error") or ""
        version = item.get("runtime", {}).get("version", "unavailable")
        body.append("<tr>" + "".join("<td>{}</td>".format(escape(str(value))) for value in (
            item["environment"], item["scenario"], item["browser"], item["mode"], version,
            item["status"], item.get("duration_seconds", ""), evidence)) + "<td>" + link + "</td><td>" + escape(details) + "</td></tr>")
    content = '<!doctype html><html lang="en"><meta charset="utf-8"><title>Automation results</title>'
    content += '<style>body{font:16px system-ui;margin:32px}table{border-collapse:collapse}th,td{border:1px solid #ccc;padding:10px;text-align:left}</style>'
    content += '<h1>Automation results</h1><p>Suite: ' + escape(', '.join(suites)) + '. No production review approval is implied.</p>'
    content += '<p>Status: {}. Received {} of {} requested combinations.</p>'.format(escape(summary["status"]), len(records), len(expected))
    content += '<table><thead><tr>' + ''.join('<th>' + label + '</th>' for label in (
        'Environment', 'Scenario', 'Browser', 'Mode', 'Version', 'Outcome', 'Seconds', 'Evidence', 'Report', 'Details')) + '</tr></thead><tbody>'
    content += ''.join(body) + '</tbody></table></html>\n'
    (directory / "index.html").write_text(content, encoding="utf-8")
    return 0 if complete else 1


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def run_suite(root, args, runner):
    if not 1 <= args.workers <= 8 or not 10 <= args.timeout <= 3600:
        raise ValueError("Workers must be 1..8 and timeout 10..3600 seconds")
    jobs = selected_jobs(root, args)
    run_id = args.run_id or (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid4().hex[:8])
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,100}", run_id):
        raise ValueError("Invalid run identity")
    output = root / "artifacts" / run_id
    output.mkdir(parents=True, exist_ok=False)
    save(output / "expected.json", jobs)
    suite = getattr(args, "suite", "local")
    server = None
    if suite == "local":
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(root / "reference")))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base_url = "http://127.0.0.1:{}/index.html".format(server.server_address[1])
    else:
        base_url = SAUCEDEMO_URL
    results = []
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(run_one, root, job, args, run_id, base_url, runner) for job in jobs]
            for future in as_completed(futures):
                record, attempt = future.result()
                relative = record["id"]
                if attempt.is_dir():
                    shutil.copytree(attempt, output / relative)
                    record["artifact_path"] = relative
                results.append(record)
                render_summary(output, results, jobs)
                print(record["id"] + ": " + record["status"])
    finally:
        if server:
            server.shutdown()
            server.server_close()
    code = render_summary(output, results, jobs)
    save(root / "artifacts/latest-run.json", {"path": output.relative_to(root).as_posix()})
    for environment, scenario in sorted({(job["environment"], job["scenario"]) for job in jobs}):
        case = root / (environment + "_scn_logs") / scenario
        manifest = read(case / "manifest.json")
        manifest.setdefault("stage_status", {})["execution"] = "public_demo_executed" if suite == "saucedemo" else "synthetic_demo_executed"
        manifest["latest_demo_run"] = {"id": run_id, "scope": SUITES[suite]["scope"], "production_review_approved": False,
                                       "jobs": [{"id": item["id"], "browser": item["browser"], "mode": item["mode"],
                                                 "status": item["status"], "exit_code": item["exit_code"],
                                                 "attempt_path": "execution/" + run_id + "-" + item["browser"] + "-" + item["mode"]}
                                                for item in results if item["scenario"] == scenario]}
        save(case / "manifest.json", manifest)
    print("Overall report: " + str(output / "index.html"))
    return code


def add_commands(sub):
    prepare = sub.add_parser("prepare-demo", help="Prepare or inspect the supplied synthetic local cases")
    prepare.add_argument("--sync-runtime", action="store_true", help="Archive and update refined demo runtime/config only")
    public = sub.add_parser("prepare-saucedemo", help="Create the hand-authored public SauceDemo fixture bundles")
    public.add_argument("--sync-runtime", action="store_true")
    for command in ("list-jobs", "run-suite"):
        parser = sub.add_parser(command, help="Select or execute allowlisted example scenario/browser combinations")
        parser.add_argument("--suite", choices=tuple(SUITES), default="local")
        parser.add_argument("--environment", choices=("dev", "par"))
        parser.add_argument("--scenarios", nargs="+")
        parser.add_argument("--browsers", nargs="+", choices=PROFILES, default=["firefox", "chromium"])
        parser.add_argument("--mode", choices=("headless", "headed"), default="headless")
        if command == "list-jobs":
            parser.add_argument("--github-output", type=Path)
        else:
            parser.add_argument("--workers", type=int, default=2)
            parser.add_argument("--timeout", type=int, default=300)
            parser.add_argument("--qe-home", type=Path)
            parser.add_argument("--run-id")
            parser.add_argument("--failure-probe", action="store_true")
    collect = sub.add_parser("collect", help="Collect downloaded synthetic-run artifacts")
    collect.add_argument("--inputs", required=True, type=Path)
    collect.add_argument("--output", required=True, type=Path)
    collect.add_argument("--expected-env", default="AUTOMATION_EXPECTED_MATRIX")
    export = sub.add_parser("export-starter", help="Create a source-only ZIP for a new GitHub repository")
    export.add_argument("--output", type=Path, default=Path("artifacts/saucedemo-starter.zip"))


def execute_command(args, root, runner, generate, config, steps, tsconfig):
    try:
        if args.cmd == "prepare-demo":
            prepare_demo(root, generate, config, steps, args.sync_runtime)
            return 0
        if args.cmd == "prepare-saucedemo":
            prepare_saucedemo(root, config, steps, tsconfig, args.sync_runtime)
            return 0
        if args.cmd == "export-starter":
            output = inside(root, args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            files = [root / name for name in ("AGENTS.md", ".gitignore", "README.md", "WALKTHROUGH.md", "SAUCEDEMO_GUIDE.md",
                     "IMPLEMENTATION_STATUS.md", "package.json", "package-lock.json", "recorded_journey_pipeline.py", "_automation_support.py",
                     "ci_checks.py", "playwright.journey.config.ts", "PLAYWRIGHT_HTML_GUIDE.md")]
            for folder in (".github", "reference", "tools", "tests", "docs", "reporting"):
                files.extend(file for file in (root / folder).rglob("*") if file.is_file() and "__pycache__" not in file.parts)
            with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
                for file in files:
                    if file.is_symlink():
                        raise ValueError("Source export does not accept symbolic links")
                    archive.write(file, file.relative_to(root).as_posix())
            print("Source-only export: " + str(output))
            return 0
        if args.cmd == "list-jobs":
            matrix = {"include": selected_jobs(root, args)}
            value = json.dumps(matrix, separators=(",", ":"))
            if args.github_output:
                with args.github_output.open("a", encoding="utf-8") as stream:
                    stream.write("matrix=" + value + "\n")
            else:
                print(value)
            return 0
        if args.cmd == "run-suite":
            return run_suite(root, args, runner)
        expected = json.loads(os.environ[args.expected_env])["include"]
        records = []
        args.output.mkdir(parents=True, exist_ok=False)
        for file in args.inputs.rglob("summary.json"):
            summary = read(file)
            if summary.get("scope") not in ("synthetic-local-demo", "journey-automation-v1"):
                raise ValueError("Unexpected artifact scope")
            for record in summary["jobs"]:
                if "artifact_path" in record:
                    source = inside(file.parent, record["artifact_path"])
                    destination = args.output / record["id"]
                    if not re.fullmatch(r"[a-zA-Z0-9_-]+", record["id"]) or destination.exists():
                        raise ValueError("Duplicate or invalid artifact identity")
                    shutil.copytree(source, destination)
                    record["artifact_path"] = record["id"]
                records.append(record)
        code = render_summary(args.output, records, expected)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
                stream.write("### Automation results\n\nReceived {} of {} combinations. Overall: {}. Download the combined report artifact.\n".format(
                    len(records), len(expected), "passed" if code == 0 else "unsuccessful"))
        return code
    except (ValueError, OSError, KeyError, TypeError) as error:
        print("Automation setup error: " + str(error))
        return 2
