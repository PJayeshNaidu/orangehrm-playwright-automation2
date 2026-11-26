# Local automation walkthrough

This starter demonstrates **Parallel + Cross-browser + Headless + Screenshot on failure + HTML/Cucumber report** against synthetic local form journeys. It uses the repository layout in FRAMEWORK.md and extends the copied pipeline rather than replacing its execution path.

All commands below start in this `framework` folder. This guide covers the default `local` suite; use [SAUCEDEMO_GUIDE.md](SAUCEDEMO_GUIDE.md) for the explicitly selected public website suite. Every actual attempt is retained. There is no automatic retry of failed business actions. The production review tools are not present, and no production semantic approval is claimed.

1. **Open the starter repository.**

   From the original workspace root:

   ```powershell
   Set-Location .\github_action_for_automation\implementation\framework
   ```

   `reference/index.html` is the test application. The four sample case folders demonstrate Dev/Parity separation, original inputs, generated baselines, refined copies, and execution evidence.

2. **Prepare Node dependencies.**

   For a standalone setup:

   ```powershell
   npm.cmd ci --ignore-scripts --no-audit --no-fund
   ```

   The committed lockfile pins the selected dependency graph. PowerShell on this machine blocks `npm.ps1`, so commands use `npm.cmd` without changing that policy. The prepared GitHub workflow uses Node 22 and Python 3.12.

   Local validation can reuse the original workspace's dependencies by passing `--qe-home ..\..\..`. The commands below use the self-contained installation through `--qe-home .`, so all new dependencies and output stay in this starter.

3. **Install matching browsers in this folder.**

   Keep this environment variable in the PowerShell session used to run tests:

   ```powershell
   $env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) 'ms-playwright'
   ```

   With dependencies installed inside this starter:

   ```powershell
   node .\node_modules\playwright\cli.js install firefox chromium
   ```

   When reusing the parent installation:

   ```powershell
   node ..\..\..\node_modules\playwright\cli.js install firefox chromium
   ```

   Use the same Playwright version for installation and execution. Add `webkit` only when you want to exercise that profile. Chrome and Edge are separate `chrome` and `msedge` profiles and need their actual supported installations. WebKit results represent WebKit coverage, not installed Safari coverage.

4. **Prepare the synthetic bundles and run offline checks.**

   ```powershell
   python .\recorded_journey_pipeline.py prepare-demo --sync-runtime
   python .\recorded_journey_pipeline.py self-test
   python -m unittest discover -s tests -p test_automation.py -v
   ```

   The source fixtures are in `reference/demo-inputs.json`, so a fresh checkout can reconstruct the ignored sample assets. Existing different inputs are rejected. Generated baselines are preserved. Runtime/configuration synchronization applies to refined demo copies and archives the previous files first.

   The offline tests check matrix selection, duplicate/unknown cases, path containment, missing job accounting, missing reports, and zero executed scenarios. They do not open browsers.

5. **Start with one browser and one worker.**

   ```powershell
   python .\recorded_journey_pipeline.py run-suite --environment par --scenarios PS_01 --browsers firefox --mode headless --workers 1 --qe-home .
   ```

   The command starts the local page server itself on an available loopback port, snapshots the refined bundle, runs the existing Cucumber command, preserves its exit status, collects actual browser metadata, and stops the server. No manual server terminal is needed.

   Exit code 0 means all requested demo executions passed and required reports are present. Exit code 1 means at least one execution or evidence outcome was unsuccessful. Exit code 2 indicates a selection/setup error. The report path is printed at the end.

6. **Enable two independent parallel journeys.**

   ```powershell
   python .\recorded_journey_pipeline.py run-suite --environment par --scenarios PS_01 PS_02 --browsers firefox --mode headless --workers 2 --qe-home .
   ```

   Each journey has its own Cucumber process, browser session, copied bundle, report directory, and execution metadata. The journeys change only their own local page, so they share no application records. Steps within each journey remain sequential. Timing metadata records when each job starts and ends.

7. **Expand to cross-browser execution.**

   ```powershell
   python .\recorded_journey_pipeline.py run-suite --environment par --scenarios PS_01 PS_02 --browsers firefox chromium --mode headless --workers 2 --qe-home .
   ```

   Two scenarios across two browser profiles produce four independent executions. Up to two execute at once. The summary keeps each scenario/browser combination separate and records requested profile, actual engine, version, viewport, locale, timezone, and execution mode.

   Inspect a selection without launching browsers:

   ```powershell
   python .\recorded_journey_pipeline.py list-jobs --environment par --scenarios PS_01 PS_02 --browsers firefox chromium --mode headless
   ```

   Use `--mode headed` for a deliberate diagnostic run. The requested mode is passed explicitly, so an inherited HEADLESS value cannot silently change it. A headed diagnostic result is a separate attempt and does not erase an earlier headless failure.

8. **Verify screenshot capture with an intentional failure.**

   ```powershell
   python .\recorded_journey_pipeline.py run-suite --environment par --scenarios PS_01 --browsers firefox --mode headless --workers 1 --failure-probe --qe-home .
   ```

   This command should return **exit code 1**. It inserts an explicit failure step into the execution snapshot only, leaving the refined feature unchanged. The failure is intentional; it must remain unsuccessful in Cucumber and the overall report.

   Verify that the attempt contains a PNG in `reports/screenshots/`, that `reports/evidence.json` records capture/attachment, and that Cucumber HTML displays the image. If there is no open page or capture fails, the evidence record explains the limitation while preserving the original error. Known password/sensitive fields are masked. This fixture contains no client data.

9. **Find the reports and evidence.**

   The combined HTML index is under `artifacts/<run-id>/index.html`. Its `summary.json` accounts for all requested jobs. `artifacts/latest-run.json` identifies the most recent completed local run.

   Each actual attempt also remains under its canonical case folder:

   ```text
   par_scn_logs/PS_01/execution/<run-id>-firefox-headless/
     bundle-before/
     console.log
     result.txt
     run-metadata.json
     reports/
       runtime.json
       cucumber.json
       cucumber.html
       evidence.json          when a failure is captured or capture is unavailable
       screenshots/           when an image was successfully captured
   ```

   Open the combined index to compare outcomes, then open the per-job Cucumber report for step-level details. HTML and JSON come from the same execution. Input reports under `inputs/` and generation summaries named `report.json` are not execution results.

10. **Understand failure handling.**

    Missing browsers, invalid selections, missing bundle files, runtime errors, and timeouts produce unsuccessful outcomes. A passing process with no executed scenarios, missing required reports, or mismatched browser metadata cannot produce a successful suite. Other independent jobs finish after a failure.

    Screenshots are attempted before browser cleanup. Capture/attachment problems remain separate from the test error. A forcibly terminated runner may prevent cleanup or final upload; the collector identifies missing combinations as incomplete when it can run.

    In this coding environment, the Windows sandbox prevented Firefox from creating tab processes. The synthetic browser checks required elevated execution permission. A normal local terminal or GitHub-hosted runner must still have permission to start browser subprocesses; a launch problem is not a test pass.

11. **Prepare GitHub activation.**

    The workflow source is `.github/workflows/journey-tests.yml` inside this starter. GitHub requires that file under `.github/workflows/` at the actual repository root. Either make this starter the repository root or copy the reviewed workflow into the containing repository's root workflow directory. Its root detection supports either arrangement.

    No workflow has been activated or pushed to GitHub by this implementation. Once the source is committed at the required location, use Actions -> Journey automation -> Run workflow. Select suite `local`, environment `auto`, blank scenarios for the defaults, `firefox,chromium`, headless, and two parallel jobs.

    The workflow prepares a validated matrix, installs the selected browser per job, executes one combination per runner, uploads available evidence even after failure, then collects all reports. The final collector reports missing jobs as incomplete. Reports are downloadable artifacts with seven-day retention; website publishing is separate.

12. **Connect real application journeys as a separate integration step.**

    Replace the example review utilities with the real framework tools and integrate their current hash-bound semantic-review gate. Supply approved assets, credentials, fixtures, data isolation, and application connectivity. Preserve the distinction between environment, scenario, browser, execution mode, and attempt.

    The local suite and public SauceDemo suite deliberately reject unrelated client cases and do not claim production execution readiness. Carry their proven runtime/reporting behavior into the reviewed application workflow without generating fake approvals, weakening assertions, or automatically retrying submissions.
