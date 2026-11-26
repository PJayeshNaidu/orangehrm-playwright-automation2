import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import importlib.util
import shutil


ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "qe_enhancements_bundle" / "feature_self_healing_runner.py"
SPEC = importlib.util.spec_from_file_location("healing_runner", RUNNER)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class CucumberEvidenceTest(unittest.TestCase):
    def run_feature(self, step):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text(f"Feature: example\n  Scenario: example\n    Given {step}\n", encoding="utf-8")
            definition = project / "steps.js"
            definition.write_text(
                f"const {{ Given }} = require({json.dumps(str(ROOT / 'node_modules' / '@cucumber' / 'cucumber'))});\n"
                "Given('a passing step', function () {});\n"
                "Given('a passing browser step', function () { this.page = { "
                "context: () => ({storageState: async () => ({cookies: [], origins: []})}), "
                "evaluate: async () => ({key: 'value'}), url: () => 'https://example.test/' }; });\n"
                "Given('a failing browser step', function () { "
                "this.page = {screenshot: async ({path}) => require('fs').writeFileSync(path, 'png'), "
                "content: async () => '<html>failure</html>'}; throw Error('test failure'); });\n", encoding="utf-8")
            (project / "cucumber.js").write_text(
                "module.exports = {default: {require: [" + json.dumps(str(definition)) + "], paths: []}};\n",
                encoding="utf-8")
            result = subprocess.run([sys.executable, str(RUNNER), "--feature", str(feature),
                                     "--project", str(project), "--no-repair"], capture_output=True, text=True)
            attempts = list((project / "execution").iterdir())
            self.assertEqual(len(attempts), 1, result.stdout + result.stderr)
            attempt = attempts[0]
            self.assertEqual(feature.read_bytes(), (attempt / "feature_file_before_the_changes.feature").read_bytes())
            self.assertTrue((attempt / "reports" / "cucumber.json").exists(), result.stdout + result.stderr)
            self.assertTrue((attempt / "result.txt").exists(), result.stdout + result.stderr)
            return (result.returncode, (attempt / "result.txt").read_text(),
                    (attempt / "failure_analysis.md").exists(),
                    (attempt / "reports" / "failure.html").exists(),
                    (attempt / "reports" / "failure.png").exists(),
                    (attempt / "reports" / "checkpoints" / "scenario_001.json").exists())

    def test_success(self):
        code, result, failure, _, _, _ = self.run_feature("a passing step")
        self.assertEqual(code, 0)
        self.assertIn("PASSED", result)
        self.assertFalse(failure)

    def test_undefined_step_stops_without_repair(self):
        code, result, failure, _, _, _ = self.run_feature("an unknown step")
        self.assertNotEqual(code, 0)
        self.assertIn("FAILED", result)
        self.assertTrue(failure)

    def test_failed_step_captures_browser_evidence(self):
        code, _, failure, dom, screenshot, _ = self.run_feature("a failing browser step")
        self.assertNotEqual(code, 0)
        self.assertTrue(failure and dom and screenshot)

    def test_passed_scenario_captures_checkpoint(self):
        code, _, _, _, _, checkpoint = self.run_feature("a passing browser step")
        self.assertEqual(code, 0)
        self.assertTrue(checkpoint)

    def test_empty_scenario_is_not_a_pass(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("self_healing_runner", RUNNER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        report = [{"elements": [{"type": "scenario", "name": "empty", "steps": []}]}]
        self.assertIn("no executable steps", module.incomplete_report(report))

    def test_hooks_do_not_count_as_scenario_steps(self):
        report = [{"elements": [{"type": "scenario", "name": "empty", "steps": [
            {"keyword": "Before", "hidden": True, "result": {"status": "passed"}},
            {"keyword": "After", "result": {"status": "passed"}}]}]}]
        self.assertIn("no executable steps", runner.incomplete_report(report))

    def test_base_url_resolution(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            (project / "playwright.config.ts").write_text('use: { baseURL: process.env.BASE_URL || "https://example.test" }', encoding="utf-8")
            self.assertEqual(runner.resolve_base_url(project, None), "https://example.test")
            self.assertEqual(runner.resolve_base_url(project, "https://override.test"), "https://override.test")

    def test_locator_timeout_does_not_become_feature_repair(self):
        self.assertEqual(runner.classify_failure({"status": "failed", "error": "locator timeout: control not found"}), "locator_or_runtime")

    def test_missing_page_is_classified(self):
        self.assertEqual(runner.classify_failure({"status": "failed", "error": "Page 'MissingPage' not found in World.pages"}), "missing_page_or_control")

    def test_custom_step_checker_rejects_top_level_code(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            candidate = Path(temp) / "unsafe.ts"
            candidate.write_text("process.exit();\nGiven('x', function() {});\n", encoding="utf-8")
            check = subprocess.run([shutil.which("node"), str(RUNNER.with_name("self_healing_step_check.js")), str(candidate)])
            self.assertNotEqual(check.returncode, 0)


class RepairLoopTest(unittest.TestCase):
    def test_existing_custom_repair_rejects_changed_binding(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            support = project / "src/steps/support"
            support.mkdir(parents=True)
            custom = project / "src/steps/custom_steps.ts"
            original = "Given('original', async function(this: TestWorld) { await this.page.click('#old'); });\n"
            custom.write_text(original, encoding="utf-8")
            feature = project / "sample.feature"
            feature.write_text("Feature: x\nScenario: x\n Given original\n", encoding="utf-8")
            attempt = project / "attempt"
            attempt.mkdir()
            failure = {"definition_location": "src/steps/custom_steps.ts:1", "error": "custom_steps.ts:1:1", "line": 3}
            response = {"choices": [{"message": {"content": "Given('changed', async function(this: TestWorld) { await this.page.click('#new'); });"}}]}
            with patch("src._llm_client_impl.LLMClient") as client:
                client.return_value.chat.return_value = response
                with self.assertRaisesRegex(ValueError, "changed the step binding"):
                    runner.repair_existing_custom_step(feature, project, shutil.which('node'), ROOT / 'node_modules/@cucumber/cucumber/bin/cucumber.js', failure, attempt)
            self.assertEqual(custom.read_text(), original)

    def test_existing_custom_step_is_repaired_and_retried(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text("Feature: x\n  Scenario: x\n    Given novel interaction\n", encoding="utf-8")
            support = project / "src/steps/support"
            support.mkdir(parents=True)
            (support / "world.ts").write_text("import { World, setWorldConstructor } from '@cucumber/cucumber';\nexport class TestWorld extends World { page = { click: async (selector: string) => {} }; }\nsetWorldConstructor(TestWorld);\n", encoding="utf-8")
            custom = project / "src/steps/custom_steps.ts"
            custom.write_text("import { Given } from '@cucumber/cucumber';\nimport { TestWorld } from './support/world';\n\nGiven('novel interaction', async function(this: TestWorld) { throw new Error('broken custom logic'); });\n", encoding="utf-8")
            (project / "cucumber.js").write_text("module.exports = {default: {requireModule: ['ts-node/register'], require: ['src/steps/**/*.ts'], paths: []}};", encoding="utf-8")
            repaired = "Given('novel interaction', async function(this: TestWorld) { await this.page.click('#submit'); });"
            response = {"choices": [{"message": {"content": repaired}}]}
            with patch.object(sys, "argv", [str(RUNNER), "--feature", str(feature), "--project", str(project)]), \
                 patch("src._llm_client_impl.LLMClient") as client:
                client.return_value.chat.return_value = response
                self.assertEqual(runner.main(), 0)
            attempts = sorted((project / "execution").iterdir())
            self.assertEqual(len(attempts), 2)
            self.assertIn(repaired, custom.read_text())
            self.assertIn("broken custom logic", (attempts[0] / "repair_diff.patch").read_text())

    def test_examples_cell_patch_preserves_other_cells(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_bytes(b'Feature: x\r\n  Scenario Outline: x\r\n    Given value "<item>"\r\n    Examples:\r\n      | item | other |\r\n      | bad  | keep  |\r\n')
            step = project / "steps.js"
            step.write_text(f"const {{ Given }} = require({json.dumps(str(ROOT / 'node_modules/@cucumber/cucumber'))});\nGiven('value {{string}}', function (value) {{}});\n", encoding="utf-8")
            (project / "cucumber.js").write_text("module.exports = {default: {require: [" + json.dumps(str(step)) + "], paths: []}};", encoding="utf-8")
            attempt = project / "execution/attempt"
            attempt.mkdir(parents=True)
            runner.patch_example_cell(feature, project, shutil.which("node"), ROOT / "node_modules/@cucumber/cucumber/bin/cucumber.js",
                                      {"scenario_line": 6, "error": "invalid input value 'bad'"}, attempt, "good")
            self.assertEqual(feature.read_bytes(), b'Feature: x\r\n  Scenario Outline: x\r\n    Given value "<item>"\r\n    Examples:\r\n      | item | other |\r\n      | good  | keep  |\r\n')

    def test_custom_step_is_validated_and_appended(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text("Feature: x\n  Scenario: x\n    Given novel interaction\n", encoding="utf-8")
            support = project / "src/steps/support"
            support.mkdir(parents=True)
            (support / "world.ts").write_text("export class TestWorld { page: any; }\n", encoding="utf-8")
            (project / "cucumber.js").write_text("module.exports = {default: {requireModule: ['ts-node/register'], require: ['src/steps/**/*.ts'], paths: []}};", encoding="utf-8")
            attempt = project / "execution/attempt"
            attempt.mkdir(parents=True)
            definition = "Given('novel interaction', async function(this: TestWorld) { await this.page.click('#submit'); });"
            runner.add_custom_step(feature, project, shutil.which("node"), ROOT / "node_modules/@cucumber/cucumber/bin/cucumber.js",
                                   {"line": 3}, attempt, definition)
            self.assertIn(definition, (project / "src/steps/custom_steps.ts").read_text())
            self.assertIn("+Given('novel interaction'", (attempt / "repair_diff.patch").read_text())
            actual = subprocess.run([shutil.which("node"), str(ROOT / "node_modules/@cucumber/cucumber/bin/cucumber.js"),
                                     str(feature), "--config", "cucumber.js", "--dry-run"],
                                    cwd=project, capture_output=True, text=True)
            self.assertEqual(actual.returncode, 0, actual.stdout + actual.stderr)

    def test_checkpoint_restored_before_resumed_scenario(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text("Feature: x\n  Scenario: earlier\n    Given it must not run\n  Scenario: resumed\n    Given restored state\n", encoding="utf-8")
            checkpoint = project / "checkpoint.json"
            checkpoint.write_text(json.dumps({"url": "https://example.test/next", "storageState": {"cookies": [{"name": "a"}], "origins": [{"origin": "https://example.test", "localStorage": [{"name": "key", "value": "value"}]}]}, "sessionStorage": {"session": "yes"}}), encoding="utf-8")
            step = project / "steps.js"
            step.write_text(f"const {{ Before, Given }} = require({json.dumps(str(ROOT / 'node_modules/@cucumber/cucumber'))});\n" +
                "Before(function () { let events = []; this.events = events; this.page = { context: () => ({clearCookies: async () => events.push('clear'), addCookies: async c => events.push(c[0].name)}), goto: async u => events.push(u), evaluate: async (fn, a) => a && events.push(Array.isArray(a) ? a[0].value : a.session), reload: async () => events.push('reload') }; });\n"
                "Given('restored state', function () { if (this.events.join('|') !== 'clear|a|https://example.test|value|https://example.test/next|yes|reload') throw Error(this.events.join('|')); });\n", encoding="utf-8")
            (project / "cucumber.js").write_text("module.exports = {default: {require: [" + json.dumps(str(step)) + "], paths: []}};", encoding="utf-8")
            cli = ROOT / "node_modules/@cucumber/cucumber/bin/cucumber.js"
            ok, _, _ = runner.run_attempt(feature, project, shutil.which("node"), cli, 1, 4, checkpoint)
            self.assertTrue(ok)

    def exercise_guard(self, repeated):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text("Feature: x\nScenario: x\n Given x\n", encoding="utf-8")
            (project / "cucumber.js").write_text("", encoding="utf-8")
            attempts = []
            def fake_attempt(feature, project, node, cli, number, resume, checkpoint, base_url):
                attempt = project / f"attempt_{number}"
                attempt.mkdir()
                (attempt / "failure_analysis.md").write_text("", encoding="utf-8")
                (attempt / "result.txt").write_text("", encoding="utf-8")
                attempts.append(attempt)
                return False, {"status": "undefined", "line": 3, "error": "same" if repeated else str(number)}, attempt
            with patch.object(sys, "argv", [str(RUNNER), "--feature", str(feature), "--project", str(project)]), \
                 patch.object(runner, "run_attempt", side_effect=fake_attempt), \
                 patch.object(runner, "propose_repair", return_value="Given y"), \
                 patch.object(runner, "validate_and_patch"), \
                 patch.object(runner, "scenario_lines", return_value=[{"line": 2}]):
                self.assertEqual(runner.main(), 1)
            return len(attempts), (attempts[-1] / "result.txt").read_text()

    def test_repeated_failure_stops_early(self):
        count, message = self.exercise_guard(True)
        self.assertEqual(count, 2)
        self.assertIn("Repeated identical", message)

    def test_attempt_limit_stops(self):
        count, message = self.exercise_guard(False)
        self.assertEqual(count, 5)
        self.assertIn("Exhausted retries", message)

    def test_corrects_undefined_step_and_continues(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            feature.write_text("Feature: example\n  Scenario: first\n    Given a typo\n  Scenario: second\n    Given a passing step\n", encoding="utf-8")
            original = feature.read_bytes()
            step = project / "steps.js"
            step.write_text(f"const {{ Given }} = require({json.dumps(str(ROOT / 'node_modules/@cucumber/cucumber'))});\n"
                            "Given('a passing step', function () {});\n", encoding="utf-8")
            (project / "cucumber.js").write_text("module.exports = {default: {require: [" + json.dumps(str(step)) + "], paths: []}};", encoding="utf-8")
            with patch.object(sys, "argv", [str(RUNNER), "--feature", str(feature), "--project", str(project)]), \
                 patch.object(runner, "propose_repair", return_value="Given a passing step"):
                self.assertEqual(runner.main(), 0)
            attempts = sorted((project / "execution").iterdir())
            self.assertEqual(len(attempts), 2)
            self.assertEqual((attempts[0] / "feature_file_before_the_changes.feature").read_bytes(), original)
            self.assertIn("-    Given a typo", (attempts[0] / "repair_diff.patch").read_text())
            self.assertIn("+    Given a passing step", (attempts[0] / "repair_diff.patch").read_text())
            self.assertIn("PASSED", (attempts[1] / "result.txt").read_text())

    def test_corrects_gherkin_parse_error_in_table(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            project = Path(temp)
            feature = project / "sample.feature"
            broken_feature = (
                "Feature: parse repair\n"
                "  Scenario Outline: table test\n"
                "    Given a step with \"<value>\"\n"
                "\n"
                "    Examples:\n"
                "      | value | other |\n"
                "      | multi\n"
                "      line | cell |\n"
            )
            feature.write_text(broken_feature, encoding="utf-8")
            original = feature.read_bytes()
            step = project / "steps.js"
            step.write_text(
                f"const {{ Given }} = require({json.dumps(str(ROOT / 'node_modules/@cucumber/cucumber'))});\n"
                "Given('a step with {string}', function (val) {});\n",
                encoding="utf-8"
            )
            (project / "cucumber.js").write_text(
                "module.exports = {default: {require: [" + json.dumps(str(step)) + "], paths: []}};",
                encoding="utf-8"
            )
            with patch.object(sys, "argv", [str(RUNNER), "--feature", str(feature), "--project", str(project)]):
                self.assertEqual(runner.main(), 0)
            attempts = sorted((project / "execution").iterdir())
            self.assertEqual(len(attempts), 2)
            self.assertEqual((attempts[0] / "feature_file_before_the_changes.feature").read_bytes(), original)
            self.assertTrue((attempts[0] / "repair_diff.patch").exists())
            self.assertIn("+      | multi line | cell |", (attempts[0] / "repair_diff.patch").read_text())
            self.assertIn("PASSED", (attempts[1] / "result.txt").read_text())


if __name__ == "__main__":
    unittest.main()
