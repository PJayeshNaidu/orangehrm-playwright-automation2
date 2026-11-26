# The recorded journey framework, explained simply

This guide explains your mentor's `docs/FRAMEWORK.md`: what everything is, where it lives, and what every command does and why. If this guide and `FRAMEWORK.md` ever disagree, **`FRAMEWORK.md` wins**.

Contents:

1. The idea in 30 seconds
2. Words you will see
3. The folders (full map)
4. Who does what
5. Five PowerShell basics you need
6. Steps 0 to 8, every command explained
7. Before a rerun: the checklist
8. Rules you must not break
9. Exit codes at a glance
10. When you're done for the day

---

## 1. The idea in 30 seconds

Someone recorded a journey in the app (for example "enroll a provider"). The framework turns that recording into an automated test, checks it, runs it, and fixes it until it passes from start to finish.

```
inputs/      the recording (raw JSON) + what should happen (report.json, report.html)
   |
   |  GENERATE: the script turns the recording into a test (no AI)
   v
generated/   the first version of the test. NEVER edited: it's the "before" picture
   |
   |  COPY once
   v
refined/     the working copy. Codex reviews it and fixes it HERE
   |
   |  CHECK: 3 automatic checks must pass (the "gate")
   |  RUN: the script runs the test in a browser
   v
execution/   one folder per run, holding the proof of that run
```

A scenario counts as **passed** only when a **fresh run from the very first step** passes. "It got further after I fixed something and continued" does **not** count.

---

## 2. Words you will see

| Word | Plain meaning |
|---|---|
| **Raw JSON** (`app_json_PS-02.json`) | The recording: every click, typed value and page change. Made by the recorder (`learn`) |
| **Report** (`report.json`, `report.html`) | A separate description of the scenario: the goal, the steps, the **expected results**. Codex uses it to check the test also checks the right things |
| **Feature file** (`recorded_journey.feature`) | The test in plain sentences: `When I click "..."`, `Then I should be on "..."`. One sentence = one step |
| **Examples row** | The table at the bottom of the feature file holding the test data (names, emails, dates). Change the data here |
| **Locators** (`locators.json`) | How to find each button or field on the page (by id, name, text...), best way first |
| **Step definitions** (`recorded_journey.steps.ts`) | The code that does what each sentence says: click, type, check |
| **Bundle** | One complete runnable test folder: feature + locators + step definitions + settings. A feature file alone can't run |
| **Codex** | The AI coding agent on the AVD. It reviews and repairs, **only when you ask it** in its chat |
| **Gate** | The 3 checks that must pass before running |
| **Exit code** | A number a command leaves behind when it finishes. **0 = success**. Anything else = a problem or "attention needed" |
| **Hash** (SHA256) | A fingerprint of a file. Changing even one character changes the fingerprint, so it proves which exact file was used |
| **manifest.json** | The scenario's logbook: which input files (with hashes), which commands, which runs, current status |
| **OTP** | A one-time code sent by email during enrollment. A person has to read it; the test can't invent it |
| **Dev / Parity** | Two GW environments. `dev_scn_logs` holds Dev scenarios, `par_scn_logs` holds Parity ones. **Never mix them** |

---

## 3. The folders (full map)

From the top of the repository (the "repo root"):

```
repository/
|-- AGENTS.md                          Rules Codex follows
|-- README.md                          Starting point for new people
|-- recorded_journey_pipeline.py       THE SCRIPT: records, generates, runs
|-- package.json / package-lock.json   List of Node packages (Playwright, Cucumber...)
|
|-- dev_scn_logs/                      All DEV scenarios
|   `-- PS_01/                         One scenario (layout below)
|-- par_scn_logs/                      All PARITY scenarios: PS_01, PS_02, PS_05, ...
|
|-- tools/review/
|   |-- validate_journey.py            Checks the test against the recording and the report; keeps history
|   |-- journey_static_check.js        Checks every sentence has code, every locator and data column exists
|   `-- knowledge.py                   Searches fixes made before ("has this dropdown problem happened before?")
|
|-- tests/                             Tests for the tools themselves
|-- docs/
|   |-- FRAMEWORK.md                   Your mentor's full guide
|   |-- validation_workflow.md         Details of the review (what Codex must write)
|   |-- recorded_pipeline_reference.md How the script works inside
|   `-- dropdown_runtime_history.md    Notes on past dropdown fixes
|-- validation/knowledge.sqlite        Shared memory of all past reviews and fixes
|
|-- reference/                         Extra examples (Adr, Jay)
|-- archive/                           Old snapshots. Not used any more
|-- raw_logs/                          OLD location, kept so old commands still work
|-- recorded_journey/                  OLD location, kept so old commands still work
|-- node_modules/                      Installed packages (made by npm ci)
`-- ms-playwright/                     The Firefox that tests use
```

**Inside one scenario**, e.g. `par_scn_logs/PS_02/`:

```
PS_02/
|-- inputs/                 Original files: raw JSON, report.json, report.html, screenshots
|-- generated/              First version of the test (made by the script). NEVER edit
|-- refined/                The working copy. ALL fixes go here
|   |-- features/recorded_journey.feature    The test sentences + Examples (test data)
|   |-- support/recorded_journey.steps.ts    The code behind the sentences
|   |-- locators.json                        How to find each button/field
|   |-- cucumber.js / tsconfig.json          Settings for running and compiling
|   |-- report.json                          What GENERATE produced (not a run result!)
|   |-- testdata/files/                      Files the test uploads
|   |-- validation/                          Codex's review: inventory, review, fixes and their diffs
|   `-- reports/                             Output of the LAST run (the next run overwrites it)
|-- execution/              One folder per run, kept forever (the proof)
`-- manifest.json           The scenario logbook
```

| Folder | Who writes in it | Can you edit it? |
|---|---|---|
| `inputs/` | You, once (copying the files in) | No, never change originals |
| `generated/` | The script (`generate`) | **No, never** |
| `refined/` | Codex (and you, with care) | Yes: this is the only place for fixes |
| `refined/reports/` | The script (`run`) | No; it's overwritten on every run |
| `execution/` | The run block (Step 7) | No: it's evidence |
| `manifest.json` | Codex, or you | Yes, keep it honest. **No passwords or codes** |

**The "OLD location" shortcuts.** `recorded_journey/ps01` is a Windows shortcut (a "junction") pointing at `par_scn_logs/PS_01/refined`. Similar shortcuts exist under `raw_logs/`. They only keep older commands working. **Always use the real folders** (`par_scn_logs/...`, `dev_scn_logs/...`). Editing through a shortcut changes the real files, so don't treat it as a separate copy.

**Scenario names:** folders use `PS_01` (underscore). Original files may say `PS-01` (dash). It's the same scenario; leave the original file names alone.

---

## 4. Who does what

| Who | What they do | What they never do |
|---|---|---|
| **The script** `recorded_journey_pipeline.py` | `generate`: recording → test. `run`: runs the test once | Think, review, fix, or start Codex |
| **Review tools** (`tools/review/`) | Check the test and store the history | Fix anything themselves |
| **Codex** | Reviews the test against the report, fixes it, explains each fix | Anything you didn't ask in its chat |
| **You** | Put files in place, run the commands, paste requests to Codex, give the test email/OTP, decide | Edit `inputs/` or `generated/`, fake a review to pass the gate |

---

## 5. Five PowerShell basics you need

1. **Variables start with `$`.** `$Scenario = "PS_02"` stores the text `PS_02` under the name `$Scenario`. Commands then use `$Scenario` instead of retyping it. **Variables live only in the window where you set them.** Close the window and they're gone. That's why you stay in one window.
2. **`"text $Var"`** (double quotes) puts the variable's value inside the text: `"$Case/inputs"` becomes `par_scn_logs\PS_02/inputs`.
3. **`$LASTEXITCODE`** holds the exit code of the last program that ran (python, node). 0 = it worked.
4. **`|` (pipe)** passes the output of one command into the next one.
5. **`if (...) { ... } else { ... }`** does one thing or the other. `-ne` means "not equal", `-notin` means "not one of".

Also: **`throw "message"`** stops the block and shows the message in red. In this guide it's used as a safety stop. Typing **`cls`** clears the screen.

---

## 6. Steps 0 to 8, every command explained

### Step 0: open the right window in the right place (every time)

**Why:** every command works with paths relative to the repo root. Run them anywhere else and they won't find anything.

1. In File Explorer, open the repository folder: the one that contains `AGENTS.md` and `recorded_journey_pipeline.py`.
2. Click the address bar, type `powershell`, press Enter. A PowerShell window opens **already in that folder**.
3. Check you're in the right place:

```powershell
Test-Path .\recorded_journey_pipeline.py
```

| Piece | What it does |
|---|---|
| `Test-Path` | Answers `True` if a file or folder exists, `False` if not |
| `.\recorded_journey_pipeline.py` | `.\` means "in the folder I'm in now" |

It must print **`True`**. If it prints `False`, you're in the wrong folder: close the window and repeat 1 and 2.

### Step 0b: tell the window which scenario you're working on (every new window)

**Why:** all later commands are built from these values, so you type the scenario name once instead of 15 times, and can't mistype it halfway through.

**Edit only these three lines**, then paste them:

```powershell
$EnvironmentFolder = "par_scn_logs"
$Scenario = "PS_02"
$RawName = "app_json_PS-02.json"
```

| Line | What it means |
|---|---|
| `$EnvironmentFolder = "par_scn_logs"` | Parity. For Dev write `"dev_scn_logs"` |
| `$Scenario = "PS_02"` | The scenario folder name (with underscore) |
| `$RawName = "app_json_PS-02.json"` | The exact file name of the recording inside `inputs/` |

Then paste this block **unchanged**:

```powershell
$Case = Join-Path $EnvironmentFolder $Scenario
$Raw = Join-Path $Case "inputs/$RawName"
$Report = Join-Path $Case "inputs/report.json"
$HtmlReport = Join-Path $Case "inputs/report.html"
$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\ms-playwright"
```

| Line | What it does | Why |
|---|---|---|
| `$Case = Join-Path $EnvironmentFolder $Scenario` | Joins the two into one path: `par_scn_logs\PS_02` | `$Case` = "this scenario's folder", used everywhere after |
| `$Raw = Join-Path $Case "inputs/$RawName"` | Path to the recording | The script and the checker read it |
| `$Report = ...report.json` | Path to the JSON report | The checker compares the test with it |
| `$HtmlReport = ...report.html` | Path to the HTML report | Codex reads it; you hash it |
| `$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\ms-playwright"` | Tells Playwright to use the Firefox in the repo's `ms-playwright` folder. `$PWD` = the current folder | Without it, Playwright looks for Firefox elsewhere and may say "browser not installed". Like all variables, it lasts only for this window |

If your report files have other names, change `$Report` / `$HtmlReport` to the real names.

### Step 0c: where am I? (my helper; not in FRAMEWORK.md)

**Why:** it tells you which step the scenario has reached, so you never redo a step that's done.

```powershell
"inputs     : " + (Test-Path $Raw)
"generated  : " + (Test-Path "$Case/generated/cucumber.js")
"refined    : " + (Test-Path "$Case/refined/cucumber.js")
"reviewed   : " + (Test-Path "$Case/refined/validation/semantic-review.json")
$Last = Get-ChildItem "$Case/execution" -Directory -ErrorAction SilentlyContinue | Sort-Object Name | Select-Object -Last 1
"last run   : " + $(if ($Last) { "$($Last.Name)  " + (Get-Content "$($Last.FullName)/result.txt" -ErrorAction SilentlyContinue) } else { "none" })
```

| Line | What it checks |
|---|---|
| `inputs` | Is the recording in `inputs/`? |
| `generated` | Does `generated/` have a test? (`cucumber.js` exists only in a complete bundle) |
| `refined` | Does the working copy exist? |
| `reviewed` | Has Codex written its review (`semantic-review.json`)? |
| `$Last = Get-ChildItem ...` | Lists the run folders in `execution/`, sorts them by name (names are dates, so this sorts by time), keeps the newest. `-ErrorAction SilentlyContinue` = no red error if `execution/` doesn't exist yet |
| `last run` | Shows that run's folder name and its `result.txt` (`exit_code=0` or `1`), or `none` |

**The first `False` is your next step:**

| Shows | Go to |
|---|---|
| `inputs : False` | Step 2 |
| `generated : False` | Step 3 |
| `refined : False` | Step 4 |
| `reviewed : False` | Step 5 |
| All `True`, `last run : none` | Step 6 (gate), then Step 7 (run) |
| `last run : ... exit_code=1` | Step 8 (the last run failed) |
| `last run : ... exit_code=0` | Step 8 (check it was a full fresh run) |

### Step 1: install tools (once per machine; usually already done)

**Why:** the tests need Node packages and a Firefox. **On your mentor's AVD these are almost certainly installed already. Skip this step** unless a command says something is missing.

```powershell
npm ci
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed" }
npx playwright install firefox
if ($LASTEXITCODE -ne 0) { throw "Browser installation failed" }
```

| Piece | What it does | Why |
|---|---|---|
| `npm ci` | **Deletes** `node_modules/` and reinstalls the exact package versions in `package-lock.json` | Everyone gets identical versions. Because it deletes first, don't run it "just in case" |
| `if ($LASTEXITCODE -ne 0) { throw ... }` | If npm didn't finish with 0, stop and say so | So you don't carry on with a broken install |
| `npx playwright install firefox` | Downloads the Firefox version Playwright needs | Tests run in that Firefox, not your normal browser |

### Step 2: put the input files in place (once per scenario)

**Why:** everything starts from these files. Wrong or mixed-up files mean the whole test is built on the wrong recording.

**2a. Make the four stage folders:**

```powershell
foreach ($Stage in @("inputs", "generated", "refined", "execution")) {
    New-Item -ItemType Directory -Force (Join-Path $Case $Stage) | Out-Null
}
```

| Piece | What it does | Why |
|---|---|---|
| `foreach ($Stage in @(...)) { ... }` | Repeats the inside once for each name in the list | 4 folders, one command |
| `New-Item -ItemType Directory` | Creates a folder | |
| `-Force` | No error if the folder already exists (and creates the parent folders too) | Safe to run twice; **it never deletes anything** |
| `\| Out-Null` | Hides the output | Keeps the screen clean |

**2b. Copy the files in** with File Explorer into `par_scn_logs\PS_02\inputs\`: the raw JSON, `report.json`, `report.html`, and their screenshot/asset folders. **Keep the original names.** If they're already there, don't copy again.

**2c. Check they're found:**

```powershell
foreach ($InputPath in @($Raw, $Report, $HtmlReport)) {
    if (-not (Test-Path -LiteralPath $InputPath -PathType Leaf)) {
        throw "Missing scenario input: $InputPath"
    }
}
Get-FileHash -Algorithm SHA256 -LiteralPath $Raw, $Report, $HtmlReport
```

| Piece | What it does | Why |
|---|---|---|
| `-not (Test-Path ...)` | True when the file is missing | Stop early with a clear message |
| `-LiteralPath` | Takes the name exactly as written | File names with `[` `]` would otherwise be read as patterns |
| `-PathType Leaf` | "Leaf" = a file, not a folder | A folder with that name doesn't count |
| `throw "Missing scenario input: ..."` | Stops and names the missing file | Nothing should run on missing input |
| `Get-FileHash -Algorithm SHA256` | Prints the fingerprint of each file | Goes into `manifest.json` to prove which exact files were used. If someone later replaces a file, the hash shows it |

The hashes go into `manifest.json`. Codex can do that for you in Step 5.

**Before moving on, make sure** the recording and the reports are from the **same** scenario run and the **same** environment (Dev vs Parity). A matching file name or date alone doesn't prove it.

### Step 3: generate the first version of the test (once)

**Why:** this turns the recording into a runnable test automatically. It's the starting point that Codex then improves.

```powershell
if (Test-Path "$Case/generated/cucumber.js") {
    throw "Baseline already exists. Skip generation or preserve it before replacing it."
}
python recorded_journey_pipeline.py generate --raw-log "$Raw" --scenario "$Scenario" --out "$Case/generated"
if ($LASTEXITCODE -ne 0) { throw "Generation failed" }
```

| Piece | What it does | Why |
|---|---|---|
| `if (Test-Path ...cucumber.js) { throw ... }` | If a test was already generated, **stop** | Regenerating would overwrite the "before" picture |
| `python recorded_journey_pipeline.py generate` | Runs the script's generate command | Recording → test. No browser opens, no AI |
| `--raw-log "$Raw"` | Which recording to read | |
| `--scenario "$Scenario"` | The scenario name used inside the test | |
| `--out "$Case/generated"` | Where to write the test | Into `generated/`, the baseline |
| `if ($LASTEXITCODE -ne 0) ...` | Stops if generation failed | |

**What it creates in `generated/`:** `features/recorded_journey.feature`, `locators.json`, `support/recorded_journey.steps.ts`, `cucumber.js`, `tsconfig.json`, `report.json`, `testdata/files/`.

**Read what it prints**, for example:
- `423 steps from 423 recorded actions (100.0%)`: every recorded action became a step.
- `N test value(s) need a real value`: masked passwords or half-typed values. They get fixed in the Examples row (Codex or you).
- `skipped:` lines: actions that didn't become steps, with the reason.

"Generated" does **not** mean "ready to run". It still has to be reviewed.

If the journey uploads files, they go in `testdata/files/` under the recorded names.

### Step 4: make the working copy + first inventory (once)

**Why:** fixes must never touch `generated/`, so you work on a copy. The inventory is a first automatic check of the copy.

```powershell
if (-not (Test-Path "$Case/refined/cucumber.js")) {
    if (-not (Test-Path "$Case/generated/cucumber.js")) {
        throw "Generate the baseline first"
    }
    Copy-Item "$Case/generated/*" "$Case/refined" -Recurse
}
New-Item -ItemType Directory -Force "$Case/refined/validation" | Out-Null
python tools/review/validate_journey.py --feature "$Case/refined/features/recorded_journey.feature" --raw "$Raw" --report "$Report" --output "$Case/refined/validation/inventory.json"
if ($LASTEXITCODE -notin @(0, 2)) { throw "Inventory command failed" }
```

| Piece | What it does | Why |
|---|---|---|
| `if (-not (Test-Path refined/cucumber.js))` | Only copies when there's no working copy yet | **Copying again would wipe all of Codex's fixes** |
| inner `if ... throw "Generate the baseline first"` | Stops if Step 3 wasn't done | Nothing to copy yet |
| `Copy-Item "$Case/generated/*" "$Case/refined" -Recurse` | Copies everything in `generated/` (`*` = all of it) into `refined/`, sub-folders included (`-Recurse`) | Makes the working copy |
| `New-Item ... refined/validation` | Makes the folder for Codex's review files | |
| `validate_journey.py --feature ...` | Reads the feature, the recording and the report, lists what it finds and what doesn't match, and writes `inventory.json`. **No browser** | First automatic check; it also stores a record in `validation/knowledge.sqlite` |
| `--output .../inventory.json` | Where to save that list | Codex reads it in Step 5 |
| `if ($LASTEXITCODE -notin @(0, 2))` | 0 or 2 are fine; anything else means the tool itself failed | **2 = "review needed"** (normal at this point) |

### Step 5: Codex reviews the test (no browser yet)

**Why:** the script copies exactly what was clicked; it doesn't know what *should* happen. Codex compares the test with the **report** (the goal and expected results) and the recording, and fixes problems **before** anything runs. Examples:
- a missing check;
- steps in the wrong order;
- test data that only works once;
- a fragile locator;
- a dropdown or upload that needs special handling.

**Paste this into the Codex chat (not the terminal).** Change `par_scn_logs/PS_02` to your scenario:

> Follow AGENTS.md and docs/FRAMEWORK.md. Perform pre-execution refinement for par_scn_logs/PS_02. Spawn reviewers for requirements coverage, sequence/data, and locator/runtime behavior. Use the selected raw JSON and both reports in inputs, plus prior knowledge. Preserve generated; consolidate fixes into refined. Save the inventory, semantic-review.json, correction audit/diffs, and update manifest.json. Report unresolved blockers. Do not execute the scenario yet.

What that request asks for, in plain words:

| Phrase | Meaning |
|---|---|
| "pre-execution refinement" | Review and fix **before** running |
| "Spawn reviewers for ..." | Three separate checks: (1) does the test cover every expected result, (2) are the order and data right, (3) will the locators and runtime work |
| "plus prior knowledge" | Search earlier fixes (`knowledge.sqlite`) first |
| "Preserve generated; consolidate fixes into refined" | Don't touch `generated/`; all fixes go in `refined/` |
| "semantic-review.json" | One decision per step (OK / fixed / blocked), with the reason |
| "correction audit/diffs" | A record of each change: before, after, why |
| "Report unresolved blockers" | Tell me what still blocks a run (e.g. the email code) |
| "Do not execute the scenario yet" | No browser run yet |

**Wait for Codex to finish**, then read its list of **blockers**. Never create an empty or fake review file to get past the gate.

Optional: to search earlier fixes yourself:

```powershell
python tools/review/knowledge.py --query "dropdown" --output "$Case/refined/validation/knowledge-search.json"
```

It searches the shared history for "dropdown" and saves the matches. Results are **hints to verify, not fixes**; nothing gets applied automatically.

### Step 6: the gate (3 checks before running)

**Why:** a run on the live environment can create real records. These checks catch broken tests **without** opening a browser.

```powershell
node tools/review/journey_static_check.js "$Case/refined/features/recorded_journey.feature" "$Case/refined/support/recorded_journey.steps.ts" "$Case/refined/locators.json"
if ($LASTEXITCODE -ne 0) { throw "Static checks failed" }
node node_modules/typescript/bin/tsc --noEmit --project "$Case/refined/tsconfig.json"
if ($LASTEXITCODE -ne 0) { throw "TypeScript compilation failed" }
python tools/review/validate_journey.py --feature "$Case/refined/features/recorded_journey.feature" --raw "$Raw" --report "$Report" --output "$Case/refined/validation/review.json" --semantic-review "$Case/refined/validation/semantic-review.json"
if ($LASTEXITCODE -ne 0) { throw "Review is blocked or stale. Return to the review agent." }
```

| Check | What it does | Why |
|---|---|---|
| **1. `journey_static_check.js`** (given the feature, step code and locators) | Checks that every sentence has matching code, every control named in a step exists in `locators.json`, and every `<value>` has a column in the Examples row | Catches a typo or missing piece in seconds instead of minutes into a run |
| **2. `tsc --noEmit --project .../tsconfig.json`** | Compiles the step code without producing files (`--noEmit`) | Catches code errors Codex may have introduced |
| **3. `validate_journey.py ... --semantic-review ...`** | Checks Codex's review is complete and up to date with the current feature and input files. Writes `review.json` | **Exit 0 only when the review status is `preexecution_reviewed`** (fully reviewed). If the feature or inputs changed after the review, it's "stale" and you go back to Codex |

If Codex made corrections, add this to the end of the **third** command (Codex should have created the file):

```
--corrections "$Case/refined/validation/corrections.json"
```

**All three must pass.** If one fails, go back to Step 5 and tell Codex which one failed and what it printed.

**About the email code (OTP):** if the scenario has the email-code step, the third check stays **blocked**. That's expected: a person has to provide the code. Codex should report it as an "operator checkpoint", not hide it.

Passing the gate means "the test is well-formed and reviewed". It does **not** mean it works on the live site; only Step 7 proves that.

### Step 7: run the test

**Why:** this is the real proof. Each run gets its own folder, so no run's evidence is ever overwritten.

**7a. Give the test email (if the scenario needs the email code):**

```powershell
$env:PS01_ENROLLMENT_EMAIL = Read-Host "Accessible test mailbox"
```

| Piece | What it does | Why |
|---|---|---|
| `Read-Host "..."` | Asks you to type something | So the email is never written into a file |
| `$env:PS01_ENROLLMENT_EMAIL = ...` | Stores it for this window only | The test reads it from there. Gone when the window closes |

Use a mailbox you can **actually open**: a made-up address can't receive the code. When the test reaches the code step it **stops with an "operator input" error**; it doesn't wait for you. Reaching that point is **not** a pass.

**7b. Run it, keeping the evidence:**

```powershell
$Attempt = Get-Date -Format "yyyyMMdd-HHmmss-fff"
$Run = Join-Path $Case "execution/$Attempt"
New-Item -ItemType Directory "$Run" -ErrorAction Stop | Out-Null
Copy-Item "$Case/refined" "$Run/bundle-before" -Recurse
python recorded_journey_pipeline.py run --out "$Case/refined" 2>&1 | Tee-Object "$Run/console.log"
$RunExitCode = $LASTEXITCODE
if (Test-Path "$Case/refined/reports") {
    Copy-Item "$Case/refined/reports" "$Run/reports" -Recurse
}
"exit_code=$RunExitCode" | Set-Content "$Run/result.txt"
```

| Line | What it does | Why |
|---|---|---|
| `$Attempt = Get-Date -Format "yyyyMMdd-HHmmss-fff"` | Makes a name from the date and time, down to milliseconds, e.g. `20261121-153012-457` | Every run gets a unique folder, and sorting by name = sorting by time |
| `$Run = Join-Path $Case "execution/$Attempt"` | The path of this run's folder | |
| `New-Item ... -ErrorAction Stop` | Creates it; **stops** if it already exists | Never overwrite an earlier run's evidence |
| `Copy-Item "$Case/refined" "$Run/bundle-before" -Recurse` | Snapshot of the exact test about to run | Proof of which version ran, even if Codex changes `refined/` later |
| `python recorded_journey_pipeline.py run --out "$Case/refined"` | Runs the test in `refined/` once, in Firefox | The real run. It doesn't regenerate or fix anything |
| `2>&1` | Merges error messages into the normal output | So both end up in the log. On older PowerShell, warnings may show in **red**: that alone is not a failure |
| `\| Tee-Object "$Run/console.log"` | Shows the output on screen **and** saves it to a file | You watch it live and still have a copy |
| `$RunExitCode = $LASTEXITCODE` | Saves the run's result (0 = all steps passed) right away | The next command would overwrite `$LASTEXITCODE` |
| `if (Test-Path ...reports) { Copy-Item ... }` | Copies the run's reports (Cucumber results, failure screenshot) into this run's folder | `refined/reports/` is overwritten by the next run |
| `"exit_code=..." \| Set-Content "$Run/result.txt"` | Writes the result into a small text file | Step 0c reads it later |

Options you can add after `run`:
- `--headless`: no visible browser.
- `--base-url URL`: run against another address. Only use it when the test data matches that environment.

### Step 8: read the result and decide

Look in the newest `execution\<date>\` folder: `result.txt`, `console.log`, `reports\` (with `failure.png` if a step failed).

| Result | What it means | What to do |
|---|---|---|
| `exit_code=0`, ran from the first step without stopping | **Passed** | Codex (or you) records it in `manifest.json` |
| `exit_code=1` | A step failed | Find the `×` line in `console.log`: that's the failed step, with its error under it. Then paste the request below into Codex |
| Stopped at the email-code step ("operator input") | Needs a person | Not a test defect. Provide a real mailbox/code arrangement, then run again |
| The app showed an error or refused the data | An application or data problem | Not a test defect. Fix the data or environment first (see section 7) |

**Request for Codex after a failure** (change the scenario):

> Execute the reviewed par_scn_logs/PS_02/refined bundle following FRAMEWORK.md. Preserve each attempt under execution/<attempt-id>, inspect failures, and make evidence-backed repairs with diffs. Reuse existing steps/helpers, refresh review after changes, and verify a fresh replay when safe. Update manifest.json and reusable review history. Report operator-input boundaries and application blockers separately from test defects; do not claim success from a continuation.

| Phrase | Meaning |
|---|---|
| "inspect failures" | Look at the failed step and why |
| "evidence-backed repairs with diffs" | Only fix what the evidence supports; save before/after |
| "Reuse existing steps/helpers" | Don't invent new code when something exists |
| "refresh review after changes" | Changing the test makes the old review out of date: redo the gate |
| "verify a fresh replay when safe" | Rerun from the start, but only if repeating it won't break things (e.g. registering twice) |
| "operator-input boundaries and application blockers separately" | Keep "needs a person" and "the app is broken" apart from "the test is wrong" |
| "do not claim success from a continuation" | Continuing from the middle is not a pass |

After Codex repairs: **Step 6 (gate) → Step 7 (run)** again. **Don't go back to Step 3** to fix a failure: regenerating throws away the review and the fixes.

---

## 7. Before a rerun: the checklist

Your mentor's run passed once, then got stuck on the rerun. That's normal: **the first run changes the app**, so the second run meets a different situation. Before running again, check:

| Check | What goes wrong | What to do |
|---|---|---|
| **One-time values** (email, username, NPI, tax id) | "Already registered" / "already exists" | In the Examples row, put `{unique}` in the value, e.g. `rjtest{unique}@...`: each run gets a new short id. Numbers with a fixed format or check digit need a fresh **valid** value |
| **Email code (OTP)** | The old code is used up; a new one goes to the mailbox | A mailbox you can open, and a new code every run |
| **Same user / provider as last run** | The app continues where run 1 ended; pages no longer match | Use a fresh user, or cancel/delete the old record first |
| **Dates** | A date that was in the future is now in the past | Update it in the Examples row |
| **Old tokens/ids in a page address** | "Session expired" / "invalid token" | Ask Codex to reach that page by clicking instead of opening the address |

**When it gets stuck, note two things:** the **step number** and the **message on screen**. That usually tells you which row above it is.

---

## 8. Rules you must not break

1. `inputs/` and `generated/` are **never** edited. All fixes go in `refined/`.
2. **Never** re-run Step 3 or Step 4 over an existing `refined/`: it wipes the fixes.
3. Don't repeat a submit or registration without checking what the last run left behind.
4. **No passwords or email codes** in the feature, `manifest.json`, notes or chat.
5. Never fake a review or delete a check to get a pass.
6. Don't mix Dev and Parity files, even if the scenario number matches.
7. **Client data stays on the AVD:** recordings, reports, screenshots, features with real values.
8. Keep `manifest.json` honest: "blocked" is a valid status.

---

## 9. Exit codes at a glance

| Command | 0 | 2 | Anything else |
|---|---|---|---|
| `npm ci`, `npx playwright install` | Installed | n/a | Install problem |
| `generate` | Test created | n/a | Generation failed: read the message |
| `validate_journey.py` (Step 4, inventory) | Clean | **Review needed (normal)** | The tool failed |
| `journey_static_check.js` | Pass | n/a | Something doesn't match: back to Codex |
| `tsc` | Compiles | n/a | Code error: back to Codex |
| `validate_journey.py` (Step 6, review) | **Ready to run** | Blocked or stale: back to Codex | (same) |
| `run` | Every step passed | n/a | A step failed: Step 8 |

---

## 10. When you're done for the day

1. Let any run finish, or stop it with **Ctrl+C**. Don't leave a half-done submit.
2. Make sure Codex has saved its work and updated `manifest.json` (where you stopped, what's blocked).
3. Close files and browser windows showing client data.
4. **Sign out** (Start → your name → Sign out). **Don't just close the AVD window:** that leaves your session running and can block the next person.
