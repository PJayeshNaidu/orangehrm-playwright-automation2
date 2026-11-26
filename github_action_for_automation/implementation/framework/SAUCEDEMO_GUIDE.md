# SauceDemo: from local files to GitHub Actions

This guide tests the public [SauceDemo application](https://www.saucedemo.com/) through the existing starter. Select `--suite saucedemo` for the public website; `--suite local` retains the original local example.

Sauce Labs maintains the [sample application's source](https://github.com/saucelabs/sample-app-web). Its [published constants](https://raw.githubusercontent.com/saucelabs/sample-app-web/main/src/utils/Constants.js) define the demo account used below. These tests use browser automation directly and need no Sauce Labs cloud account or access key.

| ID | What it checks |
|---|---|
| `SD_01` | Login, verify Products, logout, and verify the login page |
| `SD_02` | Login with an empty session cart, add a backpack, verify it in the cart, remove it, return to inventory, and logout |

Each journey has its own browser context. These are hand-authored public-demo fixtures, not captured recordings or production semantic-review approvals. They do not place orders.

1. **Open the working folder.**

   Open PowerShell:

   ```powershell
   Set-Location 'C:\temp\Packaged-mss-qe-scripts-generator-workflow\github_action_for_automation\implementation\framework'
   ```

   Run local commands below from here. After exporting the project, use its extracted root instead.

2. **Understand which files you are creating.**

   | File | Responsibility |
   |---|---|
   | `reference/saucedemo-cases.json` | Source features, selectors, expected behavior, and target URL |
   | `recorded_journey_pipeline.py` | Existing CLI, shared step template, browser launch, screenshots, and Cucumber execution |
   | `_automation_support.py` | Named suites, preparation, parallel combinations, preserved attempts, and report collection |
   | `package.json` / `package-lock.json` | Dependencies and locked versions |
   | `.github/workflows/journey-tests.yml` | GitHub setup, matrix execution, and report collection |

   I have created the source definitions. Inspect them before running:

   ```powershell
   Get-Content .\reference\saucedemo-cases.json
   ```

   The `feature` fields contain Gherkin. `controls` maps names such as `Username` and `AddBackpack` to selectors. Credentials are represented by environment-variable names in the features.

3. **Verify your tools.**

   ```powershell
   python --version
   node --version
   npm.cmd --version
   git --version
   ```

   The prepared GitHub workflow uses Python 3.12 and Node 22. Local validation also ran with this machine's Python 3.14 and Node 24; the older Cucumber package can warn that Node 24 was not tested by that release.

   On this Windows machine, `npm.cmd` avoids the PowerShell policy blocking `npm.ps1`. You do not need to change that policy for these npm commands.

4. **Install dependencies.**

   ```powershell
   npm.cmd ci --ignore-scripts --no-audit --no-fund
   ```

   This creates `node_modules/` using the lockfile and needs npm registry access. Resolve any installation failure before proceeding. Existing dependencies are already installed in the starter on this machine; a fresh checkout needs this step.

5. **Install matching browsers.**

   ```powershell
   $env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) 'ms-playwright'
   node .\node_modules\playwright\cli.js install firefox chromium
   ```

   Set this variable again in every new PowerShell terminal used for tests. The browser version must match the installed Playwright package. Firefox and Chromium are already installed in the current starter.

6. **Set the public demo credentials.**

   ```powershell
   $env:SAUCEDEMO_USERNAME = 'standard_user'
   $env:SAUCEDEMO_PASSWORD = 'secret_sauce'
   ```

   These are SauceDemo's published credentials, not a personal account. The feature contains `${ENV:SAUCEDEMO_USERNAME}` and `${ENV:SAUCEDEMO_PASSWORD}`; the runtime resolves them when performing the action. A `.env` file is not automatically loaded.

   Missing values produce a setup error. This suite fixes its target to `https://www.saucedemo.com/` and does not silently reuse the local page server or an unrelated BASE_URL.

7. **Create the scenario files.**

   ```powershell
   python .\recorded_journey_pipeline.py prepare-saucedemo --sync-runtime
   ```

   This creates the following structure for both `SD_01` and `SD_02`:

   ```text
   dev_scn_logs/SD_01/
     inputs/
       test_case.json
       report.json
       report.html
     generated/
       features/recorded_journey.feature
       support/recorded_journey.steps.ts
       locators.json
       cucumber.js
       tsconfig.json
       report.json
       testdata/files/
     refined/
       matching feature, support, locators, and configuration
       validation/review.json
       reports/
     execution/
     manifest.json
   ```

   `inputs/test_case.json` records the authored specification. Its reports describe expectations, not execution results. `generated/` preserves the initial authored baseline. Runtime synchronization archives previous refined runtime/configuration before updating it.

   Inspect a created feature and locator file:

   ```powershell
   Get-Content .\dev_scn_logs\SD_01\refined\features\recorded_journey.feature
   Get-Content .\dev_scn_logs\SD_01\refined\locators.json
   ```

   For future test changes, edit the checked-in fixture source deliberately. Preparation refuses to replace a different existing input specification. Preserve the previous case before rebuilding a changed baseline. Changes made only to ignored refined files will not reach GitHub: fresh CI jobs reconstruct cases from `reference/saucedemo-cases.json`.

8. **Run offline checks.**

   ```powershell
   python .\recorded_journey_pipeline.py self-test
   python -m unittest discover -s tests -p test_automation.py -v
   node .\node_modules\typescript\bin\tsc --noEmit --project .\dev_scn_logs\SD_01\refined\tsconfig.json
   ```

   These do not visit SauceDemo. The example review tools cannot grant production semantic approval; this public smoke suite has an explicit fixture scope.

9. **Run one journey in one browser.**

   ```powershell
   python .\recorded_journey_pipeline.py run-suite --suite saucedemo --scenarios SD_01 --browsers firefox --mode headless --workers 1 --qe-home .
   ```

   Firefox visits SauceDemo, logs in, checks inventory, and logs out. A successful run returns exit code 0 and prints a report path. For a deliberate visible diagnostic run, change `--mode headless` to `--mode headed`. Each run is a separate preserved attempt.

10. **Add parallel execution on Firefox.**

    ```powershell
    python .\recorded_journey_pipeline.py run-suite --suite saucedemo --scenarios SD_01 SD_02 --browsers firefox --mode headless --workers 2 --qe-home .
    ```

    Two journeys execute with separate processes, sessions, snapshots, and reports. Their internal steps stay sequential. The cart journey checks its fresh session starts with no cart badge.

11. **Add cross-browser execution.**

    ```powershell
    python .\recorded_journey_pipeline.py run-suite --suite saucedemo --browsers firefox chromium --mode headless --workers 2 --qe-home .
    ```

    The default SauceDemo selection is Dev `SD_01` and `SD_02`. Each runs on each browser, giving four combinations with up to two simultaneous executions. No local web server is needed.

    Preview the selection without running browsers:

    ```powershell
    python .\recorded_journey_pipeline.py list-jobs --suite saucedemo --browsers firefox chromium --mode headless
    ```

12. **Inspect reports and verify screenshots.**

    The final path is `artifacts/<run-id>/index.html`. Open the index and follow the Cucumber HTML links. JSON, logs, actual browser metadata, and the exact bundle remain under each case's `execution/` folder as well.

    To open the most recent report:

    ```powershell
    $LatestSauceDemoRun = Get-Content .\artifacts\latest-run.json | ConvertFrom-Json
    Invoke-Item (Join-Path $LatestSauceDemoRun.path 'index.html')
    ```

    Deliberately exercise failure handling:

    ```powershell
    python .\recorded_journey_pipeline.py run-suite --suite saucedemo --scenarios SD_01 --browsers firefox --mode headless --workers 1 --failure-probe --qe-home .
    ```

    Expect exit code **1**. The probe inserts a failure into the execution snapshot, leaving the refined feature unchanged. Check `reports/screenshots/`, `reports/evidence.json`, and the image attachment in Cucumber HTML.

    After this probe, the latest report is intentionally unsuccessful. Run a normal command again for a normal latest result. Exit codes are 0 for full success, 1 for unsuccessful execution/evidence, and 2 for setup/selection errors. Missing reports or unexecuted combinations do not count as passes.

13. **Export a clean source project.**

    The starter sits inside another Git repository. Extract a separate source-only project to avoid committing that parent's unrelated work.

    ```powershell
    if (-not (Test-Path -LiteralPath '.\artifacts\saucedemo-starter.zip')) {
        python .\recorded_journey_pipeline.py export-starter --output artifacts/saucedemo-starter.zip
        if ($LASTEXITCODE -ne 0) { throw 'Source export failed' }
    }
    $SauceDemoRepo = Join-Path $env:USERPROFILE 'source\saucedemo-github-actions'
    if (Test-Path -LiteralPath $SauceDemoRepo) { throw 'Choose a new empty destination folder' }
    Expand-Archive -LiteralPath '.\artifacts\saucedemo-starter.zip' -DestinationPath $SauceDemoRepo
    Set-Location -LiteralPath $SauceDemoRepo
    ```

    The export includes source, fixture definitions, lockfile, docs, tests, and the root `.github/workflows/journey-tests.yml`. It excludes Git history, dependencies, browser binaries, credentials files, caches, and scenario evidence. For a later updated export, choose a new ZIP filename; existing exports are not overwritten.

    Confirm the extracted root has the required files:

    ```powershell
    Test-Path .\.github\workflows\journey-tests.yml
    Test-Path .\reference\saucedemo-cases.json
    Test-Path .\package-lock.json
    ```

14. **Create a GitHub repository and push the source.**

    In GitHub, create an empty repository called `saucedemo-github-actions`. Choose the owner and visibility. Leave automatic README, .gitignore, and license initialization unchecked because this project supplies its files. [GitHub repository creation instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

    From the extracted project folder:

    ```powershell
    git init
    git add .
    git status --short
    git commit -m "Add SauceDemo cross-browser automation"
    git branch -M main
    $SauceDemoRemote = Read-Host 'Paste the HTTPS clone URL of your new empty GitHub repository'
    git remote add origin $SauceDemoRemote
    git push -u origin main
    ```

    Inspect the staged list before committing. It should show source/configuration and fixture definitions, without installed browsers or reports. Complete GitHub authentication through your configured credential flow. Configure your own Git author name/email if Git requests them.

    These are instructions for you. No repository has been created or pushed by this implementation.

15. **Choose GitHub credential handling.**

    The workflow works with the posted SauceDemo defaults. Optionally add repository Actions secrets `SAUCEDEMO_USERNAME` and `SAUCEDEMO_PASSWORD` under Settings -> Secrets and variables -> Actions. Secret values take precedence over the public defaults.

    Start with `standard_user`. Other demo personas intentionally exercise different behavior. Personal Sauce Labs service credentials are unnecessary for these website tests.

16. **Run GitHub Actions.**

    The workflow must be under `.github/workflows/` on the default branch for its manual trigger to appear. The clean export provides the root layout. [GitHub manual workflow instructions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

    Open Actions -> Journey automation -> Run workflow:

    | Input | First run |
    |---|---|
    | Branch | Default branch, normally `main` |
    | suite | `saucedemo` |
    | environment | `auto` |
    | scenarios | Blank: defaults to `SD_01` and `SD_02` |
    | browsers | `firefox,chromium` |
    | mode | `headless` |
    | parallel_jobs | `2` |
    | failure_probe | `false` |

    Expect one preparation job, four scenario/browser jobs with at most two running together, and one reporting job. Each execution job installs dependencies and its selected browser, reconstructs the fixtures, executes one combination, and uploads available evidence. Failed jobs do not cancel independent siblings.

    To prove screenshot behavior on GitHub, deliberately select `failure_probe=true`. That workflow should be unsuccessful and preserve images. It is not a green-build demonstration.

17. **Download CI reports.**

    Open the completed workflow run. Under Artifacts, download `combined-journey-report-1` for the first attempt, or its corresponding attempt number. Extract it and open `index.html`, then the individual Cucumber reports. Individual `journey-*` artifacts provide logs and evidence too.

    The reporting job accounts for requested combinations, including missing or failed jobs. Setup failures can mean no execution artifact exists; that combination must appear incomplete. The prepared workflow retains artifacts for seven days. Uploading reports does not publish a website.

18. **Troubleshoot before increasing scope.**

    | Symptom | Check |
    |---|---|
    | npm.ps1 is blocked | Use npm.cmd |
    | Missing browser executable | Set PLAYWRIGHT_BROWSERS_PATH in this terminal and install matching browsers |
    | Missing modules | Run npm ci in the repository and use `--qe-home .` |
    | Missing credentials | Set both variables in the shell launching Python |
    | Unknown SD_01 or wrong environment | Use `--suite saucedemo` and its default environment or `--environment dev` |
    | CLI does not recognize --suite | Check that you are using the extended starter pipeline |
    | Login assertion fails | Check the account, site availability, logs, and screenshot |
    | Network/TLS/proxy failure | Confirm public-site access and trusted network configuration on the runner |
    | Selector fails after an app update | Inspect actual runtime evidence and update the authored definition deliberately |
    | Failure probe produces red status | Expected; disable the probe for a normal run |
    | Workflow does not appear | Check root placement, default branch, trigger, and organization Actions policy |
    | Reports absent | Investigate the first setup/execution failure; uploads cannot recover files never produced |

Client-application integration remains separate and requires the actual framework review tools, approved assets, application access, and suitable test data.
