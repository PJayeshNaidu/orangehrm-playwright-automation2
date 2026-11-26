"""Offline checks for coverage accounting and workspace isolation."""

import argparse
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import _automation_support as automation


ROOT = Path(__file__).resolve().parents[1]


class CoverageAndIsolationTests(unittest.TestCase):
    def selection(self, **changes):
        values = dict(environment="par", scenarios=["PS_01", "PS_02"], browsers=["firefox", "chromium"], mode="headless")
        values.update(changes)
        return argparse.Namespace(**values)

    def test_matrix_preserves_distinct_browser_executions(self):
        jobs = automation.selected_jobs(ROOT, self.selection())
        self.assertEqual(len(jobs), 4)
        self.assertEqual(len({job["id"] for job in jobs}), 4)

    def test_duplicate_selection_is_rejected(self):
        with self.assertRaises(ValueError):
            automation.selected_jobs(ROOT, self.selection(scenarios=["PS_01", "PS_01"]))

    def test_unknown_environment_case_is_rejected(self):
        with self.assertRaises(ValueError):
            automation.selected_jobs(ROOT, self.selection(environment="dev", scenarios=["PS_02"]))

    def test_saucedemo_defaults_select_only_public_demo_cases(self):
        jobs = automation.selected_jobs(ROOT, self.selection(suite="saucedemo", environment=None, scenarios=None))
        self.assertEqual({job["scenario"] for job in jobs}, {"SD_01", "SD_02"})
        self.assertEqual({job["environment"] for job in jobs}, {"dev"})
        self.assertEqual({job["suite"] for job in jobs}, {"saucedemo"})
        self.assertEqual(len(jobs), 4)

    def test_local_cases_cannot_be_selected_for_saucedemo(self):
        with self.assertRaises(ValueError):
            automation.selected_jobs(ROOT, self.selection(suite="saucedemo", environment="dev", scenarios=["PS_01"]))

    def test_saucedemo_target_override_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reference").mkdir()
            (root / "reference/saucedemo-cases.json").write_text(json.dumps({
                "kind": "public-saucedemo", "target_url": "https://example.com/", "cases": []}))
            with self.assertRaises(ValueError):
                automation.definitions(root, "saucedemo")

    def test_saucedemo_missing_credentials_blocks_before_browser_run(self):
        job = automation.selected_jobs(ROOT, self.selection(suite="saucedemo", environment=None, scenarios=["SD_01"], browsers=["firefox"]))[0]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            case = root / "dev_scn_logs/SD_01"
            case.mkdir(parents=True)
            (case / "manifest.json").write_text(json.dumps({"fixture_kind": "public_saucedemo", "target_url": automation.SAUCEDEMO_URL}))
            runner = mock.Mock()
            args = argparse.Namespace(failure_probe=False, qe_home=None, timeout=10)
            with mock.patch.dict(os.environ, {}, clear=True):
                record, attempt = automation.run_one(root, job, args, "missing-credentials", automation.SAUCEDEMO_URL, runner)
            self.assertEqual(record["status"], "setup_error")
            self.assertIn("SAUCEDEMO_USERNAME", record["error"])
            self.assertTrue((attempt / "run-metadata.json").is_file())
            runner.assert_not_called()

    def test_path_cannot_escape_workspace(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                automation.inside(Path(directory), "../outside")

    def test_missing_job_cannot_produce_success(self):
        expected = automation.selected_jobs(ROOT, self.selection(scenarios=["PS_01"], browsers=["firefox"]))
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            self.assertEqual(automation.render_summary(target, [], expected), 1)
            summary = json.loads((target / "summary.json").read_text())
            self.assertEqual(summary["jobs"][0]["status"], "incomplete")

    def test_passed_record_without_reports_is_incomplete(self):
        expected = automation.selected_jobs(ROOT, self.selection(scenarios=["PS_01"], browsers=["firefox"]))
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            record = dict(expected[0], status="passed", artifact_path=expected[0]["id"])
            self.assertEqual(automation.render_summary(target, [record], expected), 1)
            summary = json.loads((target / "summary.json").read_text())
            self.assertEqual(summary["jobs"][0]["status"], "incomplete")

    def test_zero_executed_scenarios_cannot_produce_success(self):
        expected = automation.selected_jobs(ROOT, self.selection(scenarios=["PS_01"], browsers=["firefox"]))
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            reports = target / expected[0]["id"] / "reports"
            reports.mkdir(parents=True)
            (reports / "cucumber.json").write_text("[]")
            (reports / "cucumber.html").write_text("<!doctype html><title>Empty</title>")
            record = dict(expected[0], status="passed", artifact_path=expected[0]["id"])
            self.assertEqual(automation.render_summary(target, [record], expected), 1)

    def test_malformed_cucumber_structure_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "cucumber.json"
            file.write_text('[{"elements": [null]}]')
            with self.assertRaises(ValueError):
                automation.report_counts(file)

    def test_runner_setup_exit_is_preserved_as_an_outcome(self):
        job = automation.selected_jobs(ROOT, self.selection(scenarios=["PS_01"], browsers=["firefox"]))[0]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            case = root / "par_scn_logs/PS_01"
            for relative in ("cucumber.js", "tsconfig.json", "locators.json", "support/recorded_journey.steps.ts", "features/recorded_journey.feature"):
                file = case / "refined" / relative
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("synthetic fixture")
            (case / "manifest.json").write_text('{"synthetic": true}')

            def unavailable_runner(*args, **kwargs):
                raise SystemExit("Required dependencies are missing")

            args = argparse.Namespace(failure_probe=False, qe_home=None, timeout=10)
            record, attempt = automation.run_one(root, job, args, "test-setup-failure", "http://127.0.0.1/", unavailable_runner)
            self.assertEqual(record["status"], "setup_error")
            self.assertIn("dependencies", record["error"])
            self.assertTrue((attempt / "run-metadata.json").is_file())


if __name__ == "__main__":
    unittest.main()
