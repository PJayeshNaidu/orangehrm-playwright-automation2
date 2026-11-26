# Recorded Journey Pipeline — How It Works

Nov 18, 2026

## What it is

One Python script, `recorded_journey_pipeline.py`, turns a recorded user journey into a runnable Cucumber + Playwright test. It replays exactly what the tester did, every click and field, with no LLM involved, so the result is the same on every run.

It is a separate pipeline that sits next to the IMAGE pipeline. It does not change any IMAGE file, does not read IMAGE outputs, and works without any patch to the platform.

|  | IMAGE pipeline | Recorded journey pipeline |
| --- | --- | --- |
| Builds the test from | LLM reading the recording + requirements | The recording itself, step by step |
| Covers every recorded action | Depends on the LLM | Yes, 100% by construction |
| Same output on every run | No | Yes |
| Needs an LLM / API key | Yes | No |
| Files to install | The platform | One `.py` file |

## The three steps

Record once, generate a test from the recording, run it as often as needed.

```mermaid
flowchart LR
    A["Tester uses the app<br/>in the browser"] --> L["1. LEARN<br/>lean recorder"]
    L --> R[("raw log ~6 MB<br/>+ screenshots")]
    R --> G["2. GENERATE<br/>no LLM"]
    G --> F["feature + locators<br/>+ own step definitions"]
    F --> X["3. RUN<br/>Cucumber + Playwright"]
    X --> P["pass / fail<br/>+ failure screenshot"]
```

1. **Learn** opens a browser. The tester uses the app as normal and closes the browser when done. The script saves a small, cleaned raw log and screenshots.
2. **Generate** reads that raw log and writes a ready-to-run test: one step per recorded action, plus checks for what the tester marked, the popups that appeared and the pages visited.
3. **Run** replays the test in Firefox and reports each step as passed or failed.

## Quick start

You need the QE install (`C:\QE\QEScriptsGenerator` with its `node_modules` and `ms-playwright` folders), Python 3.9 or newer, and Node.js. Copy the script anywhere and run these in PowerShell:

```powershell
# 0. Check the script works on this machine
python recorded_journey_pipeline.py self-test

# 1. Learn: a browser opens; use the app, then close the browser
python recorded_journey_pipeline.py learn --project C:\QE\QEScriptsGenerator\rj_demo --scenario wizard --url https://demos.telerik.com/aspnet-core/wizard/index

# 2. Generate: turns the recording into a test
python recorded_journey_pipeline.py generate --project C:\QE\QEScriptsGenerator\rj_demo --scenario wizard

# 3. Run: replays the test in a browser
python recorded_journey_pipeline.py run --project C:\QE\QEScriptsGenerator\rj_demo --scenario wizard
```

Useful options:

| Option | Command | What it does |
| --- | --- | --- |
| `--headless` | run | Runs without showing the browser |
| `--base-url URL` | run | Runs against another environment (e.g. QA instead of the recorded one) |
| `--keep-passwords` | learn | Stores typed passwords (default: masked as `****`); use only for demo sites |
| `--full-page-screenshots` | learn | Captures the whole scrolling page instead of the visible screen |
| `--qe-home PATH` | learn, run | QE install in a different folder |
| `all` | (command) | Learn, then generate, in one go |

Tips while recording:

- **Type dates, don't use the calendar popup.** Type the date into the field, then click into the next field (leaving the field saves its final value). Clicks inside a calendar depend on the month it opens on and break on replay; Generate warns if it finds any.
- **Double-click any text you want the test to check** (a confirmation message, a total, a status).
- Use the app at a normal pace; there is no need to wait between actions.

## Step 1 — Learn (the lean recorder)

Learn writes a small raw log directly, so there is no separate prune step. A real client recording that was 311 MB with the original recorder comes out around 6.5 MB.

The recorder is a copy of the platform's `codegen_with_screenshots.js`, carried inside the script and written to `<project>\recorded_journey\_recorder\` when Learn runs. The original recorder file is never touched.

| Change | Why it matters |
| --- | --- |
| Cleans the log before saving (same rules as the prune script; output verified identical) | No 1 GB+ logs, no extra prune step |
| Records each popup or toast once, when it appears | The old recorder re-recorded it on every page change, each with a full screenshot |
| Records clicks on icon-only buttons (trash, edit icons) | These were dropped before, leaving gaps in the journey |
| Starts popup and toast detection on every page | It never started on newly loaded pages |
| Saves a field's final value when you leave it | Date and masked fields used to save half-typed text like `12/2` |
| Masks password fields by input type | Passwords stay out of the log even when the field has an unusual name |
| Screenshots of the visible screen | Full-page captures of long pages were tall and unreadable |
| Accepts self-signed test certificates | Test environments with internal certificates open normally |

Output: `<project>\raw_logs\app_json_<scenario>.json` plus a `_screens` folder, the same place and format the IMAGE Learn uses.

## Step 2 — Generate (recording to test)

Every recorded action becomes one test step, in recorded order, plus checks for what the recording observed. Nothing is guessed: each step carries the locators of the exact element the tester used, stable ones (ids, names) first, generated ones (Kendo GUIDs) removed.

Output folder `<project>\recorded_journey\<scenario>\`:

| File | What it is |
| --- | --- |
| `features\recorded_journey.feature` | The test, as a Scenario Outline; test data sits in its Examples row |
| `locators.json` | Each control and its locators, best first |
| `support\recorded_journey.steps.ts` | The step definitions and the browser runtime (own copy, not the engine's) |
| `cucumber.js`, `tsconfig.json` | Its own runner config |
| `report.json` | Counts: actions, steps, checks, anything skipped or flagged |
| `testdata\files\` | Put files the journey uploads here, under their recorded names |

The steps a feature uses:

| Step | Comes from |
| --- | --- |
| `Given I open the recorded app` | The first recorded URL (or `--base-url`) |
| `When I fill "<value>" into "<control>"` | Typing in a field |
| `When I click "<control>"` | A click |
| `When I pick option "<text>"` | Choosing from a dropdown or autocomplete list |
| `When I select "<value>" in "<control>"` | A native select box |
| `When I choose radio / check / uncheck "<control>"` | Radios and checkboxes |
| `When I hover over "<control>"` | Hovering a menu |
| `Then I should see element "<css>" with text "..."` | Text the tester double-clicked to verify |
| `Then I should see message "..."` | A popup, toast or validation message that appeared |
| `Then I should be on "/route/*"` | A page change (also makes the replay wait for the page) |

The runtime handles Kendo behaviour seen on Gainwell-style apps: autocomplete and masked inputs are typed key by key, hidden styled radios are clicked through their label, a dropdown that closes before the click still gets its option, and disabled controls are skipped as they were during recording.

Handled automatically, on any app (each one is shown in Generate's output or marked in the feature, nothing is silent):

| Situation in the recording | What Generate / Run does |
| --- | --- |
| A page change seconds later with no recorded click (the click on a link was lost) | Adds `When I open the page "/route"` with a `# Note` line; if the URL holds an id, prints a warning instead |
| A quick redirect after an action | Waits for the final page, no extra step |
| A click the app made itself on a generated element (e.g. a download link named by a random id) | Skipped and listed as `skipped: … app-generated element` |
| Clicks inside a date-picker calendar | `WARNING` in Generate's output: record again and type the date |
| A dropdown choice that is an id created per user (an account number) | Run tries the recorded text, then picks the option at the same position in the list, with a `[select]` warning |
| The app shows an error banner ("an error occurred", "something went wrong", "server error") while every click still works | The step fails with the error text. Hidden error templates and errors already seen while recording don't count; `RJ_ALLOW_APP_ERRORS=1` turns it off |
| Phone / email / SMS links (`tel:`, `mailto:`, `sms:`) | Never opened during a run (they would open a blocking browser dialog) |
| Apps that keep loading data in the background | Each step waits at most 2 s for the page to settle, so runs stay fast |
| ASP.NET WebForms / JSF field names (`ctl00$Main$…$BirthDate`) | Readable step and data names (`birth_date_…`); generated `ctl05` parts and ids dropped |

## Before you run: test data the tool flags

Generate prints a short list of values that need a real value. Fix them in the Examples row at the bottom of the feature file (the first line holds the column names, the line under it the values, in the same order).

| Message | Meaning | What to do |
| --- | --- | --- |
| masked in the raw log | A password was masked while recording | Type the real value (for a new account, any password that meets the app's rules) |
| mask placeholder / incomplete year | A date or masked field was saved half-typed (older recordings) | Type the full value, or record again with the new recorder |
| empty value | The field was empty or cleared when recorded | Usually fine: the replay clears it too |

Also check:

- **Upload files:** if the journey uploads files, put them in `testdata\files\` under the recorded names.
- **One-time data:** for values the app accepts only once (a username, a registration email), put `{unique}` in the value, e.g. `rjtest{unique}` or `test+{unique}@example.com`. Every run replaces it with a new short id, so the same feature runs again without edits. Values with a fixed format (ID numbers with a check digit, an emailed verification code) still need a fresh value by hand.
- **Re-generating** rewrites the feature file, so make data edits after the last Generate.

## How it stays separate from the IMAGE pipeline

Nothing in the IMAGE pipeline changes when this script is used, and the script does not need any IMAGE change to work.

|  | Recorded journey pipeline |
| --- | --- |
| Reads | Only the raw log (`raw_logs\app_json_<scenario>.json`) |
| Writes | Only `<project>\recorded_journey\` (plus the raw log and screenshots during Learn, in the usual place) |
| Never touches | `workflows\`, `locators\`, `pom\`, `features\`, the engine, the original recorder, the LLM config |
| Step definitions | Its own copy, loaded by its own Cucumber config, so no clash with the engine's steps |
| Shares | Only the installed packages (Playwright, Cucumber, ts-node) and the bundled Firefox |

A recording made with the lean recorder is also a valid raw log for the IMAGE pipeline: same location, same format, already cleaned.

## Tested on, limits and data safety

Every recorded action became a step on all recordings tried, and the public demo journeys pass end to end.

| Test | Result |
| --- | --- |
| Kendo wizard demo, recorded with Learn (dates typed, country autocomplete, radios, final dialog) | 28/28 steps passed |
| OrangeHRM: log in, add employee, search, delete via the trash icon | 19/19 passed (icon-only button and a lost link click both handled) |
| SauceDemo: failed login, retry, cart, full checkout | 23/23 passed (error message checked; the app's own download click skipped) |
| Telerik ASP.NET AJAX grid: edit a row, type a date, update | 4/4 passed (the earlier calendar-click recording is flagged by Generate) |
| ParaBank end to end: register (name, address, SSN), open account, transfer, bill pay with a validation error, loan, log out | 46/46 passed, twice in a row with `{unique}` usernames (account-number dropdown handled by position) |
| Heroku login with a verified message | 5/5 passed |
| Client enrollment journey (PS-01) | 423/423 actions turned into steps, plus 96 checks; checked without a browser (no access to that environment yet) |
| Lean log vs the prune script, 13 recordings up to 311 MB | Identical output every time (311 MB to 6.5 MB) |
| Python 3.10 and 3.14 | Self-test passes on both |

Known limits:

- Not yet run live against the client environment.
- One-time data (registration details, emailed verification codes) needs fresh values before each run.
- The replay drives one browser tab; actions recorded in a popup window are not replayed.
- An action the recorder never captured cannot be replayed: record again with the lean recorder.

Data safety:

- The console prints only counts and field names, never recorded values.
- Passwords are masked in the log unless `--keep-passwords` is given.
- The script contains no client data and can be shared. Generated folders and raw logs do contain recorded values: keep client ones local.
