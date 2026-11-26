"""Browser-free regression checks for the native reporting bridge using mocked Python commands."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "node_modules/playwright/cli.js"

CHECK_STUB = r'''
import argparse, json, os
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument('command')
parser.add_argument('--root')
parser.add_argument('--bundle')
parser.add_argument('--attempt-id')
parser.add_argument('--path')
parser.add_argument('--browser')
parser.add_argument('--mode')
args = parser.parse_args()
if args.command == 'prepare':
    bundle = Path(args.root) / 'execution' / args.attempt_id / 'bundle-before'
    reports = bundle / 'reports'
    reports.mkdir(parents=True)
    print(json.dumps({'bundle': str(bundle), 'reports': str(reports)}))
else:
    print('Mocked offline evidence check; no browser result is being claimed.')
    raise SystemExit(int(os.environ.get('OFFLINE_VALIDATION_EXIT', '0')))
'''

PIPELINE_STUB = r'''
import argparse, base64, json, os
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument('command')
parser.add_argument('--out')
parser.add_argument('--browser')
parser.add_argument('--qe-home')
parser.add_argument('--headless', action='store_true')
args = parser.parse_args()
reports = Path(args.out) / 'reports'
fixture = {'fixture': 'offline reporting unit test', 'browser_was_launched': False}
for name in ('cucumber.json', 'runtime.json', 'launch.json', 'evidence.json'):
    (reports / name).write_text(json.dumps(fixture), encoding='utf-8')
(reports / 'cucumber.html').write_text('<p>Offline mock; not a browser execution result.</p>', encoding='utf-8')
screenshots = reports / 'screenshots'
screenshots.mkdir()
(screenshots / 'offline-test-attachment.png').write_bytes(base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aXioAAAAASUVORK5CYII='))
print('Mocked pipeline command for reporting verification; no browser was launched.')
raise SystemExit(int(os.environ.get('OFFLINE_PIPELINE_EXIT', '0')))
'''


@unittest.skipUnless(CLI.is_file(), "Install framework Node dependencies first")
class PlaywrightReportingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="journey-reporting-unit-")
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name).resolve()
        (self.work / "reporting").mkdir()
        shutil.copy2(ROOT / "playwright.journey.config.ts", self.work)
        shutil.copy2(ROOT / "reporting/cucumber-journey.spec.ts", self.work / "reporting")
        (self.work / "ci_checks.py").write_text(CHECK_STUB, encoding="utf-8")
        (self.work / "recorded_journey_pipeline.py").write_text(PIPELINE_STUB, encoding="utf-8")
        self.env = dict(os.environ)
        for key in ("GITHUB_OUTPUT", "GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT"):
            self.env.pop(key, None)
        self.env.update({
            "NODE_PATH": str(ROOT / "node_modules"),
            "RJ_PYTHON": sys.executable,
            "RJ_WORKSPACE": str(self.work),
            "RJ_BUNDLE": "offline-mocked-bundle",
            "RJ_MODE": "headless",
            "PLAYWRIGHT_HTML_OPEN": "never",
        })

    def run_bridge(self, browser, pipeline_code=0, validation_code=0, missing_bundle=False):
        env = dict(self.env, RJ_PLAYWRIGHT_OUTPUT=str(self.work / browser),
                   RJ_BLOB_NAME="report-" + browser + ".zip",
                   OFFLINE_PIPELINE_EXIT=str(pipeline_code), OFFLINE_VALIDATION_EXIT=str(validation_code))
        if missing_bundle:
            env.pop("RJ_BUNDLE")
        return subprocess.run(
            ["node", str(CLI), "test", "--config", str(self.work / "playwright.journey.config.ts"), "--project", browser],
            cwd=self.work, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60,
        )

    def test_pass_and_failure_blobs_merge_with_cucumber_and_png_attachments(self):
        passing = self.run_bridge("firefox")
        self.assertEqual(passing.returncode, 0, passing.stdout + passing.stderr)
        failing = self.run_bridge("chromium", pipeline_code=7)
        self.assertNotEqual(failing.returncode, 0, failing.stdout + failing.stderr)
        blobs = self.work / "all-blob-reports"
        blobs.mkdir()
        for browser in ("firefox", "chromium"):
            blob = self.work / browser / "blob-report" / ("report-" + browser + ".zip")
            self.assertTrue(blob.is_file(), str(blob))
            shutil.copy2(blob, blobs)
        env = dict(self.env, PLAYWRIGHT_HTML_OUTPUT_DIR=str(self.work / "merged-html"),
                   PLAYWRIGHT_JSON_OUTPUT_FILE=str(self.work / "merged.json"))
        merged = subprocess.run(
            ["node", str(CLI), "merge-reports", "--reporter=html,json", str(blobs)],
            cwd=self.work, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60,
        )
        self.assertEqual(merged.returncode, 0, merged.stdout + merged.stderr)
        self.assertTrue((self.work / "merged-html/index.html").is_file())
        result = json.loads((self.work / "merged.json").read_text(encoding="utf-8"))
        self.assertEqual(result["stats"]["expected"], 1)
        self.assertEqual(result["stats"]["unexpected"], 1)
        attachments = []

        def visit(suites):
            for suite in suites:
                for spec in suite.get("specs", []):
                    for test in spec["tests"]:
                        for attempt in test["results"]:
                            attachments.extend(attempt["attachments"])
                visit(suite.get("suites", []))

        visit(result["suites"])
        self.assertEqual(sum(item["name"] == "cucumber.html" for item in attachments), 2)
        self.assertEqual(sum(item["contentType"] == "image/png" for item in attachments), 2)
        self.assertTrue(any((self.work / "merged-html/data").glob("*.png")))

    def test_successful_process_with_invalid_evidence_still_fails(self):
        result = self.run_bridge("firefox", validation_code=9)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Verify Cucumber results and actual browser", result.stdout)
        self.assertTrue((self.work / "firefox/blob-report/report-firefox.zip").is_file())

    def test_missing_selection_fails_and_produces_a_report(self):
        result = self.run_bridge("firefox", missing_bundle=True)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Set RJ_BUNDLE", result.stdout)
        self.assertTrue((self.work / "firefox/blob-report/report-firefox.zip").is_file())


if __name__ == "__main__":
    unittest.main()
