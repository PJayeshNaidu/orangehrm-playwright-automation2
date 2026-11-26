# GitHub Actions scripts for an existing recorded-journey repository

This handoff contains automation scripts and dependency files only. Use your own
reviewed test bundles in your existing FRAMEWORK.md repository. No test cases,
recorded journeys, locators, test data, credentials, browser binaries, installed
dependencies or previous execution reports are included.

The workflow runs one selected bundle in Firefox and Chromium, in two independent
jobs. Both jobs can run at the same time. Each produces Cucumber JSON and HTML
reports, with screenshots when the runtime can capture a failed page. A third
job merges native Playwright blob reports into one Playwright HTML report.

## 1. Copy these files into your existing repository

Copy the contents of this handoff folder into your repository root, merging the
`.github` and `tools` folders:

```text
your-existing-repository/
|-- .github/workflows/recorded-journey-tests.yml
|-- tools/github_actions/
|   |-- recorded_journey_pipeline.py
|   |-- _automation_support.py
|   |-- ci_checks.py
|   |-- playwright.journey.config.ts
|   |-- reporting/cucumber-journey.spec.ts
|   |-- package.json
|   |-- package-lock.json
|   `-- .gitignore
|-- recorded_journey_pipeline.py          Your existing root script stays in place
|-- package.json / package-lock.json       Your existing dependencies stay in place
|-- dev_scn_logs/                          Your existing cases
`-- par_scn_logs/                          Your existing cases
```

Copy only the supplied workflow file into `.github/workflows`; keep your existing
workflows. Keep the two supplied pipeline/helper files together inside
`tools/github_actions`. The workflow explicitly uses this copy, so it does not
depend on which pipeline version is at your repository root.

The handoff README is for your reference; it does not need to replace your current
repository README. If you received the ZIP, extract it before copying the files.
Copy the `.github` folder too, even if your file browser hides dot-prefixed folders.
Do not upload only the ZIP to GitHub: GitHub needs the extracted workflow at the
repository root's `.github/workflows/recorded-journey-tests.yml` path.

## 2. Select a compatible, reviewed bundle

Use your real bundle path, such as `par_scn_logs/PS_02/refined` or
`dev_scn_logs/PS_01/refined`. These are path examples, not supplied test cases.
Each bundle needs its matching files:

```text
refined/
|-- features/recorded_journey.feature
|-- support/recorded_journey.steps.ts
|-- locators.json
|-- cucumber.js
|-- tsconfig.json
`-- testdata/files/                        If the scenario uses upload fixtures
```

Complete your repository's normal review and prerequisite checks before execution.
The supplied structural checks do not perform semantic review or grant approval.
Tests needing manual OTP or operator input need their existing handling in place;
the workflow does not supply it.

**Older generated bundles need attention.** Their step runtime may still launch
Firefox unconditionally, even when the Python launcher requests Chromium. The
workflow checks for the updated browser, screenshot and reporting runtime and
fails early if it is missing.

For a new bundle, use the supplied pipeline's normal `generate` command as part of
your existing generation/refinement process. For an existing bundle, compare
`cucumber.js` and `support/recorded_journey.steps.ts` with the `CUCUMBER_JS` and
`STEPS_TS` templates in the supplied pipeline. Preserve custom step definitions,
review the changes and refresh the bundle review. Running a newer Python script
does not automatically update previously generated TypeScript or configuration.

The workflow preserves the selected bundle under
`<scenario>/execution/<attempt-id>/bundle-before`, excluding previous reports and
installed dependencies, then executes that copy. It leaves your selected refined
bundle unchanged and does not regenerate its feature or repair failed tests.
Use real repository files rather than local junctions or symlinks in the bundle.

## 3. Commit the automation files and make your own bundle available

From your existing repository root:

```powershell
git add .github/workflows/recorded-journey-tests.yml tools/github_actions
git commit -m "Add parallel recorded-journey GitHub Actions"
git push
```

Your selected test bundle and required fixtures must also exist in the branch
checked out by GitHub. A folder that exists only on your laptop is unavailable to
the runner. Existing `.gitignore` rules may exclude `refined` or its test data;
check those rules and publish the appropriate bundle through your team's existing
process. Keep required secrets in GitHub Actions secrets and pass them through the
workflow's `env` section. The generated runtime supports `${ENV:NAME}` placeholders
in test values. Local `.env` files are not loaded by this pipeline automatically.

The supplied Node dependency files live in `tools/github_actions`, so no changes
to your existing root dependency files are required. Python uses only its standard
library for these scripts; no `pip install` is needed.

## 4. Run the workflow yourself

1. Put the workflow on your repository's default branch.
2. Open **Actions > Recorded Journey - Parallel Browser Tests > Run workflow**.
3. Select the branch containing your own bundle.
4. Enter its repository-relative path in `bundle_path`, for example
   `par_scn_logs/PS_02/refined`.
5. Choose `headless` or `headed` and click **Run workflow**.

The workflow is manually triggered. It has no push or pull-request trigger because
each colleague must select a real bundle path in their own repository. GitHub
requires the workflow to be on the default branch for manual triggering:
[GitHub documentation](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

The workflow uses a Windows GitHub-hosted runner, Python 3.12 and project Node.js
22. The GitHub actions use Node.js 24-based action versions (`@v6`); their internal
runtime is separate from project Node.js. See the official
[setup-node](https://github.com/actions/setup-node/tree/v6) and
[upload-artifact](https://github.com/actions/upload-artifact/tree/v6) definitions.

`max-parallel: 2` is under `jobs.test.strategy`. It permits the Firefox and
Chromium jobs to run concurrently, subject to GitHub runner availability and
account limits. Scenarios inside each job follow the selected Cucumber config;
this workflow does not split them among Cucumber workers. Use independent test
data for both browser jobs when a scenario creates or modifies shared records.

Headed mode opens the browser on the remote Windows runner. It is not a live
browser window on your laptop. Use local headed execution for interactive viewing.
The browser job timeout is 20 minutes; the supplied pipeline's individual run
timeout is 300 seconds and the Playwright wrapper allows 360 seconds. Review that limit before using unusually long journeys.

## 5. Inspect the result

Each successful browser job must have at least one scenario, passing steps/hooks,
nonempty HTML/JSON reports, and actual browser metadata matching the requested
browser and mode. The extra evidence check fails the job when those checks fail.

Download the browser-specific artifact from the workflow run summary. Each contains
the fresh `reports` folder:

- `cucumber.html`: open locally to inspect the Cucumber HTML report.
- `cucumber.json`: machine-readable Cucumber report.
- `runtime.json` and `launch.json`: browser/mode and launch information.
- `screenshots/` and `evidence.json`: failure screenshots and capture information,
  when applicable. PNGs are also attached to Cucumber reports by the runtime.

Artifacts are retained for seven days. Screenshots are expected only on failures;
if no page opened or the browser crashed, a screenshot may be unavailable. Inspect
the job logs and evidence metadata. An installation failure before execution can
leave no Cucumber reports to upload.

The third job downloads each browser's native Playwright blob and publishes
`playwright-html-report` with 14-day retention. Download and extract the complete
artifact, including its `data` folder. The merger runs after test failures unless
the workflow is cancelled. If a browser produces no blob, any available HTML is
published but the merge job fails to flag the incomplete run. Blob artifacts have
one-day retention; browser-specific Cucumber artifacts remain available for seven
days.

**Report scope:** Playwright HTML shows one bundle execution per browser, with
wrapper stages, attached Cucumber HTML/JSON, console output and available failure
PNGs. Individual Cucumber scenarios and steps remain in the Cucumber reports; a
six-scenario bundle is not presented as six native Playwright tests. Cucumber
still owns the browser, so native Playwright Test traces/videos/action timings are
not automatically captured. The adapter invokes the Python pipeline once; it
does not execute a second copy of the journey.

The reusable `reporting/cucumber-journey.spec.ts` is reporting infrastructure, not
a supplied business test case. Your selected `.feature` file supplies the cases.
This adds blob merging to the browser matrix. It does not apply native
`--shard=1/3` to Cucumber scenarios. See the official
[Playwright reporting and merge documentation](https://playwright.dev/docs/test-sharding#merging-reports-from-multiple-shards).

## Optional local check and execution

Use Python 3.12, Node.js 22 and PowerShell on Windows, from your repository root.
This check reads your existing bundle without launching a browser or copying it:

```powershell
python tools/github_actions/ci_checks.py prepare --root . --bundle par_scn_logs/PS_02/refined --check-only
```

Install the isolated dependencies and browsers when you are ready:

```powershell
Push-Location tools/github_actions
npm.cmd ci --ignore-scripts --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed" }
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) 'ms-playwright'
node node_modules/playwright/cli.js install firefox chromium
if ($LASTEXITCODE -ne 0) { throw "Browser installation failed" }
Pop-Location
```

Prepare an execution copy of your chosen bundle. The output gives absolute `bundle`
and `reports` paths. Use those returned values in the next commands:

```powershell
python tools/github_actions/ci_checks.py prepare --root . --bundle par_scn_logs/PS_02/refined
```

```powershell
$ExecutionBundle = Read-Host 'Paste the returned bundle path'
$ExecutionReports = Join-Path $ExecutionBundle 'reports'
python tools/github_actions/recorded_journey_pipeline.py run --out "$ExecutionBundle" --browser chromium --headless --qe-home tools/github_actions
if ($LASTEXITCODE -ne 0) { throw "Journey execution failed; inspect its reports" }
python tools/github_actions/ci_checks.py reports --path "$ExecutionReports" --browser chromium --mode headless
```

Remove `--headless` and verify with `--mode headed` to see the local browser.
Prepare a fresh execution copy before another attempt or browser. These local
commands run one browser at a time; GitHub supplies the two parallel jobs.

To produce Playwright HTML as well as Cucumber reports locally, use the adapter
instead of the direct Python execution command above. It creates its own fresh
execution snapshot. From the repository root:

```powershell
$env:RJ_WORKSPACE = (Get-Location).Path
$env:RJ_BUNDLE = 'par_scn_logs/PS_02/refined'
$env:RJ_MODE = 'headless'
node tools/github_actions/node_modules/playwright/cli.js test --config tools/github_actions/playwright.journey.config.ts --project chromium
```

Set `RJ_MODE` to `headed` for a visible local browser. The HTML and blob output
folders are inside `tools/github_actions`. Open the local report yourself:

```powershell
node tools/github_actions/node_modules/playwright/cli.js show-report tools/github_actions/playwright-report
```

The workflow already uses this adapter. The direct Python command still produces
Cucumber reports only. `RJ_PYTHON` can select your Python executable.

## File responsibilities

- `recorded_journey_pipeline.py`: the existing automation-enhanced recorder,
  generator and runner, reused without a second browser runner.
- `_automation_support.py`: required import of that pipeline. Its optional demo
  suite/collection commands rely on demo assets from the full starter, which are
  not included here. The reporting adapter calls the direct `run` command.
- `ci_checks.py`: checks bundle compatibility, preserves an execution copy, and
  verifies completed reports. It does not launch browsers or modify the runtime.
- `playwright.journey.config.ts` and `reporting/cucumber-journey.spec.ts`: native
  Playwright reporting wrapper around the existing Cucumber runner.
- `package.json` / `package-lock.json`: reproducible, isolated Node dependencies,
  including matching `playwright` and `@playwright/test` versions (1.56.1).
- `.gitignore`: excludes installed dependencies, browser binaries, local caches
  and generated Playwright reports inside this automation tools folder. Preserve
  your existing execution/report ignore rules at repository level.

The handoff was prepared with offline checks only. No colleague test case or hosted
GitHub Actions run has been executed as part of preparing this package.
