# Playwright HTML alongside Cucumber reports

The OrangeHRM workflow now has two browser jobs and one report-merging job:

```text
Firefox  -> existing Cucumber pipeline -> Cucumber HTML/JSON + Playwright blob
Chromium -> existing Cucumber pipeline -> Cucumber HTML/JSON + Playwright blob
                                      -> merge-reports -> Playwright HTML
```

`playwright.journey.config.ts` selects the reusable reporting adapter at
`reporting/cucumber-journey.spec.ts`. Each Playwright project executes that adapter
once. The adapter snapshots your selected bundle, calls the existing Python
pipeline's `run` command, checks its exit code and execution evidence, and attaches
Cucumber reports, console output, metadata and available failure PNGs. It does
not request Playwright's `page` fixture or execute the browser journey a second
time. The Cucumber step runtime remains responsible for browser automation.

The wrapper uses Playwright Test 1.56.1, matching the existing Playwright version.
`npm ci` installs the added dependency from the updated package-lock.json.

## What the reports show

- Cucumber HTML/JSON: the real scenarios, Examples rows, steps and their outcomes.
- Playwright HTML: one result per selected bundle/browser execution, its three
  wrapper stages, attachments, duration and overall outcome.
- Playwright blob: the native report data and attachments used for merging.

A bundle with six Cucumber scenarios appears as one bundle execution in each
Playwright browser project. It does not become six native Playwright tests.
Screenshots are attached from the Cucumber runtime. Automatic Playwright Test
traces, videos, action timings and page-fixture screenshots are not captured for
the browser owned by the Cucumber child process.

This change adds reporting to the existing browser matrix. It does not add
`--shard=1/3` to the Cucumber suite. Native sharding divides Playwright Test tests;
the reusable adapter currently defines one test per project. Scenario-level
distribution would need additional scenario selection and isolated bundle handling.

## Run OrangeHRM on GitHub

Commit the updated root `.github/workflows/orangehrm-tests.yml` and the updated
framework files, including the dependency manifests, `ci_checks.py`, configuration
and `reporting` folder. For a standalone exported starter, the nested workflow is
already at the correct path after extraction.

Use the same scenario and mode choices in **Actions > OrangeHRM Cross-Browser
Automation > Run workflow**. Existing push and pull-request triggers and the
existing default scenario are retained. Your reviewed scenario bundle must be
present on the checked-out branch.

After execution, the run contains browser-specific Cucumber artifacts,
`playwright-blob-*` artifacts and a `playwright-html-report` artifact. Download and
extract the complete HTML artifact, including its `data` folder. The merge job
runs after test failures unless the workflow was cancelled. It generates any
available report, then fails if a Firefox or Chromium blob is missing. A partial
HTML report may still be available; it is not evidence of a complete suite run.

Blob artifacts are retained for one day, Cucumber artifacts for seven days, and
the unified Playwright HTML artifact for fourteen days. Runner setup failures can
prevent report creation altogether. A fully failed Cucumber run that reached the
wrapper still produces a failed Playwright result and attaches available evidence.

## Optional local run

From this framework directory, after normal dependency/browser installation:

```powershell
$env:RJ_BUNDLE = 'orangehrm_project/bundle_OHRM_Login'
$env:RJ_WORKSPACE = (Get-Location).Path
$env:RJ_MODE = 'headless'
npm.cmd run test:report -- --project chromium
```

To run both configured browser projects locally, omit `--project chromium`.
Local execution uses one worker; GitHub provides the two concurrent machines.
Use `RJ_MODE=headed` for a visible local browser. Native `--headed` alone does not
configure the separate Cucumber browser process. Each attempt uses a new snapshot
under the selected bundle's sibling `execution` folder.

Open a generated local report yourself:

```powershell
node node_modules/playwright/cli.js show-report playwright-report
```

The original `python recorded_journey_pipeline.py run ...` command remains
available and produces Cucumber reports only. Use `npm run test:report` when you
also want native Playwright HTML and blob output. `RJ_PYTHON` can select a different
Python executable; `RJ_PLAYWRIGHT_OUTPUT` can select a separate output directory.

The local/SauceDemo `journey-tests.yml` workflow retains its existing Cucumber
summary flow. This guide describes `orangehrm-tests.yml` and the scripts-only
colleague workflow.

The colleague package contains no business cases. Copy its `.github` and
`tools/github_actions` files into the existing repository, select your own reviewed
bundle, and use the same reporting wrapper. Its README includes the commands.

Validation during implementation uses temporary browser-free fixtures and mocked
pipeline commands. These checks verify reporting and failure propagation; they
do not establish that OrangeHRM or any colleague scenario passes.

References: [Playwright blob reports and merging](https://playwright.dev/docs/test-sharding#merging-reports-from-multiple-shards),
[attaching execution evidence](https://playwright.dev/docs/api/class-testinfo#test-info-attach).
