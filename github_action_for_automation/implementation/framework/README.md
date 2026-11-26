# Recorded journey starter repository

This folder reproduces the layout in [docs/FRAMEWORK.md](docs/FRAMEWORK.md) with local examples and a public SauceDemo suite. It implements the automation described in [the approved plan](docs/github_actions_plan.md).

For the public website, start with [SAUCEDEMO_GUIDE.md](SAUCEDEMO_GUIDE.md). Use [WALKTHROUGH.md](WALKTHROUGH.md) for the original local page. See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for completed checks and integration boundaries.

The public SauceDemo suite adds Dev cases `SD_01` and `SD_02`, selected explicitly through `--suite saucedemo`. Their authored source is `reference/saucedemo-cases.json`. They use the real public website, with their origin recorded separately from the synthetic local examples below.

There are four example cases: Dev `PS_01` and Parity `PS_01`, `PS_02`, and `PS_05`. Every case has original sample inputs, an actually generated bundle, a separate refinement copy, and an execution folder. Each sample enters a different name into the local page and checks the displayed value. Actual local demo attempts are preserved as the implementation is verified.

The sample input URLs use `http://127.0.0.1:8765/index.html`. The suite command starts its own local server on an available loopback port. No client application, account, or external service is used by the journeys. Raw logs and input HTML/JSON reports are synthetic examples, not evidence from a live browser recording. Semantic review remains pending; any actual demo execution is recorded separately without claiming production review approval.

1. **Inspect the layout.**

   ```text
   framework/
     AGENTS.md
     README.md
     recorded_journey_pipeline.py
     package.json
     package-lock.json
     dev_scn_logs/PS_01/
     par_scn_logs/PS_01/
     par_scn_logs/PS_02/
     par_scn_logs/PS_05/
     tools/review/
     tests/
     docs/
     validation/knowledge.sqlite
     reference/index.html
     archive/
     raw_logs/
     recorded_journey/
     node_modules/
     ms-playwright/
   ```

   `node_modules/` and `ms-playwright/` are the dependency and local browser installation locations. The local checks can also reuse the parent repository's installed Node dependencies through `--qe-home`. Browser installation and local demo verification are separate from semantic review. The SQLite file is a small real example database containing only pending scaffold review notes.

2. **Inspect an example case.**

   ```text
   dev_scn_logs/PS_01/
     inputs/
       app_json_PS-01.json
       report.json
       report.html
       README.md
     generated/
       features/recorded_journey.feature
       support/recorded_journey.steps.ts
       locators.json
       cucumber.js
       tsconfig.json
       report.json
       testdata/files/sample-upload.txt
     refined/
       same runnable files as generated/
       validation/README.md
       validation/review.json
       reports/README.md
     execution/README.md
     manifest.json
   ```

   The same internal filenames are used for every case. The environment and scenario folders distinguish them. Upload files are examples only; the current sample journey does not upload a file.

3. **Run offline checks.**

   From this folder:

   ```powershell
   python .\recorded_journey_pipeline.py self-test
   node .\tools\review\journey_static_check.js .\dev_scn_logs\PS_01\refined\features\recorded_journey.feature .\dev_scn_logs\PS_01\refined\support\recorded_journey.steps.ts .\dev_scn_logs\PS_01\refined\locators.json
   python .\tools\review\knowledge.py --query scaffold
   ```

   The self-test is the existing generator's offline regression check. The JavaScript checker verifies basic file structure only. Neither proves live behavior or execution readiness.

   The example Python review tool writes a non-approving report:

   ```powershell
   python .\tools\review\validate_journey.py --feature .\dev_scn_logs\PS_01\refined\features\recorded_journey.feature --raw .\dev_scn_logs\PS_01\inputs\app_json_PS-01.json --report .\dev_scn_logs\PS_01\inputs\report.json --output .\dev_scn_logs\PS_01\refined\validation\review.json
   ```

   Expect exit code **2** and `review_pending`. This deliberately cannot return `preexecution_reviewed`; it is a clearly labelled example, not the full framework's semantic-review validator. Do not create an empty semantic review to bypass this boundary.

4. **Understand the copied pipeline.**

   `recorded_journey_pipeline.py` began as a working copy of the existing source from `test_files/recorded_journey_pipeline.py`. It now includes browser selection, explicit mode propagation, Cucumber HTML/JSON reporting, and screenshot attachments. Its additional demo commands delegate to `_automation_support.py`, which calls the same existing run function. The original source file outside this starter is unchanged.

   The generated bundles preserve the initial baseline. `prepare-demo --sync-runtime` archives prior refined runtime/configuration files before synchronizing the local implementation. `prepare-saucedemo --sync-runtime` does the same for the public-demo runtime. The named suites are limited to their supplied fixtures; real client suites require the full framework's readiness tools and approved assets.

5. **Keep setup and execution separate.**

   `package.json` and `package-lock.json` describe the local Node setup. A later dependency setup step can use `npm.cmd ci`. The sample page can then be served with `npm.cmd run serve:sample` or the equivalent Python command. Serving the page alone does not execute a test.

   Follow [WALKTHROUGH.md](WALKTHROUGH.md) for the actual implementation commands, report locations, and GitHub activation steps. Local demo execution does not grant semantic approval for client journeys. The prepared workflow remains inside this starter repository until it is placed at the GitHub repository root.

Scenario stage assets and local knowledge stay ignored by Git by default, matching the framework's treatment of local evidence. Manifests and source/configuration files can be tracked. Supply sanitized fixtures or approved private assets deliberately when preparing CI; an empty folder or copied file is not proof of a completed lifecycle stage.


## Playwright HTML reporting

The OrangeHRM workflow now keeps Cucumber HTML/JSON reports and adds native
Playwright blob merging into one cross-browser HTML report. See
[PLAYWRIGHT_HTML_GUIDE.md](PLAYWRIGHT_HTML_GUIDE.md) for report scope, artifacts and
local commands. The scripts-only colleague handoff supports the same adapter.
