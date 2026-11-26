# Recorded journey framework

## Purpose and lifecycle

This framework turns recorded scenario evidence into a maintainable Cucumber
feature and its Playwright step implementation. Its lifecycle is:

**Raw logs and reports -> generated journey -> agent pre-execution refinement ->
agent execution and evidence-backed repair.**

The objective is repeatable end-to-end behavior, with traceability back to the
recorded scenario. A generated feature is a starting point. A reviewed feature is
ready for execution only after its unresolved requirements and prerequisites are
handled. A successful run requires evidence from a fresh uninterrupted replay.

`recorded_journey_pipeline.py` is the main entry point. Reuse it and the review
tools; there is no need for another generator, runner, or orchestration layer.
The CLI implements generation and execution. Agents perform semantic review,
coordinate their work, and diagnose and repair failures. Running the Python CLI
does not itself spawn agents or start an automatic repair loop.

This guide is authoritative for repository organization and contributor workflow.
[AGENTS.md](../AGENTS.md) contains the concise operating rules for coding agents.
Browser execution remains paused for the current task. Execution commands below
are instructions for a later authorized execution session.

## Commands in order: user walkthrough

Follow this sequence from the repository root in **one PowerShell terminal**, so
the variables remain available. These are instructions, not an automatic script:
stop at the agent handoffs. The example uses Parity `PS_02`; change the environment,
scenario, and input filenames to match your artifacts. Detailed phase explanations
follow this walkthrough. Do not run both sets of examples as separate workflows.

### 1. Install dependencies once

```powershell
npm ci
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed" }
npx playwright install firefox
if ($LASTEXITCODE -ne 0) { throw "Browser installation failed" }
```

Skip installation when this repository already has the required dependencies
and browser binaries. These commands install tools; they do not run a scenario.

### 2. Select the environment and prepare the scenario folders

```powershell
$EnvironmentFolder = "par_scn_logs" # Or "dev_scn_logs"
$Scenario = "PS_02"
$Case = Join-Path $EnvironmentFolder $Scenario
$Raw = Join-Path $Case "inputs/app_json_PS-02.json"
$Report = Join-Path $Case "inputs/report.json"
$HtmlReport = Join-Path $Case "inputs/report.html"
foreach ($Stage in @("inputs", "generated", "refined", "execution")) {
    New-Item -ItemType Directory -Force (Join-Path $Case $Stage) | Out-Null
}
```

Place the raw JSON and the HTML/JSON reports in `$Case/inputs/` using File Explorer,
preserving their names and associated assets. If already present, do not copy them
again. Adjust `$Raw`, `$Report`, and `$HtmlReport` to their actual names, then check:

```powershell
foreach ($InputPath in @($Raw, $Report, $HtmlReport)) {
    if (-not (Test-Path -LiteralPath $InputPath -PathType Leaf)) {
        throw "Missing scenario input: $InputPath"
    }
}
Get-FileHash -Algorithm SHA256 -LiteralPath $Raw, $Report, $HtmlReport
```

Record the selected paths and hashes in the scenario's `manifest.json`, or ask
the review agent to create/update it. Verify the environment and recording/report
identity before proceeding.

### 3. Generate the initial feature and runtime

For a new baseline:

```powershell
if (Test-Path "$Case/generated/cucumber.js") {
    throw "Baseline already exists. Skip generation or preserve it before replacing it."
}
python recorded_journey_pipeline.py generate --raw-log "$Raw" --scenario "$Scenario" --out "$Case/generated"
if ($LASTEXITCODE -ne 0) { throw "Generation failed" }
```

Read generation warnings and `generated/report.json`. If continuing an existing
scenario, use its saved baseline; do not regenerate merely to rerun it.

### 4. Prepare the refinement copy and inventory

Copy only when there is no saved refined bundle:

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

Exit 2 means review/findings remain. Continue to the agent review, not execution.

### 5. Ask the agents to refine the feature; wait for their result

Send this request in the coding-agent conversation, **not the terminal**. Replace
the example path if you selected another scenario:

> Follow AGENTS.md and docs/FRAMEWORK.md. Perform pre-execution refinement for
> par_scn_logs/PS_02. Spawn reviewers for requirements coverage, sequence/data,
> and locator/runtime behavior. Use the selected raw JSON and both reports in
> inputs, plus prior knowledge. Preserve generated; consolidate fixes into refined.
> Save the inventory, semantic-review.json, correction audit/diffs, and update
> manifest.json. Report unresolved blockers. Do not execute the scenario yet.

The CLI does not spawn these agents. Wait for their reviewed bundle and artifacts;
do not create an empty semantic review to bypass this phase.

### 6. Check the refined bundle and its review

```powershell
node tools/review/journey_static_check.js "$Case/refined/features/recorded_journey.feature" "$Case/refined/support/recorded_journey.steps.ts" "$Case/refined/locators.json"
if ($LASTEXITCODE -ne 0) { throw "Static checks failed" }
node node_modules/typescript/bin/tsc --noEmit --project "$Case/refined/tsconfig.json"
if ($LASTEXITCODE -ne 0) { throw "TypeScript compilation failed" }
python tools/review/validate_journey.py --feature "$Case/refined/features/recorded_journey.feature" --raw "$Raw" --report "$Report" --output "$Case/refined/validation/review.json" --semantic-review "$Case/refined/validation/semantic-review.json"
if ($LASTEXITCODE -ne 0) { throw "Review is blocked or stale. Return to the review agent." }
```

When a correction audit exists, add
`--corrections "$Case/refined/validation/corrections.json"` to the validator
command to include it in shared history. Continue only after a current review
returns `preexecution_reviewed` and required test data/fixtures are available.
An unresolved manual OTP checkpoint remains blocked under this validator; the
agent must report that boundary rather than claim full execution readiness.

### 7. Hand the refined bundle to the execution agent

When ready to resume execution, send this request in the agent conversation:

> Execute the reviewed par_scn_logs/PS_02/refined bundle following FRAMEWORK.md.
> Preserve each attempt under execution/<attempt-id>, inspect failures, and make
> evidence-backed repairs with diffs. Reuse existing steps/helpers, refresh review
> after changes, and verify a fresh replay when safe. Update manifest.json and
> reusable review history. Report operator-input boundaries and application
> blockers separately from test defects; do not claim success from a continuation.

The agent should use the **Phase 4** command block below to snapshot the bundle,
run `python recorded_journey_pipeline.py run --out "$Case/refined"`, and retain
console output, exit code, and reports. For a user-operated run, follow that same
block yourself. A bare `run` command executes once; it does not start agent repair.
Supply any required environment variables in the shell that actually launches
the runner; variables set in your terminal may not reach an agent's separate shell.

### 8. Inspect the result and continue from the appropriate phase

Read the attempt's result and evidence under `$Case/execution/`, and the agent's
summary in `manifest.json`. On a repair, repeat refinement checks and execute a
new attempt when safe. On an application or operator-input blocker, resolve that
prerequisite first. Do not restart generation to address every runtime failure.

## Repository structure

```text
repository/
|-- AGENTS.md                         Persistent coding-agent instructions
|-- README.md                         Starting point
|-- recorded_journey_pipeline.py      Recorder, generator, runtime template, runner
|-- package.json / package-lock.json  Node dependencies
|-- dev_scn_logs/                     Dev scenario workspaces
|   `-- PS_01/
|       |-- inputs/                   Original raw logs, HTML/JSON reports, screenshots
|       |-- generated/                Initial generated runnable bundle
|       |-- refined/                  Reviewed and subsequently repaired runnable bundle
|       |   |-- features/recorded_journey.feature
|       |   |-- support/recorded_journey.steps.ts
|       |   |-- locators.json
|       |   |-- cucumber.js / tsconfig.json
|       |   |-- report.json           Generation summary, not an execution result
|       |   |-- testdata/files/       Upload fixtures
|       |   |-- validation/           Inventory, semantic review, correction diffs
|       |   `-- reports/              Runner output; may be overwritten by next run
|       |-- execution/                Preserved evidence for each execution attempt
|       `-- manifest.json             Scenario provenance and stage status
|-- par_scn_logs/                     Same layout for Parity: PS_01, PS_02, PS_05, ...
|-- tools/review/
|   |-- validate_journey.py           Evidence inventory, semantic-review checks, SQLite history
|   |-- journey_static_check.js       Gherkin, binding, locator and Examples checks
|   `-- knowledge.py                  Search existing review history
|-- tests/                            Offline and browser regression tests
|-- docs/
|   |-- FRAMEWORK.md                  This guide
|   |-- validation_workflow.md        Detailed review schema and evidence rules
|   |-- recorded_pipeline_reference.md Recorder/generator reference
|   `-- dropdown_runtime_history.md   Historical implementation notes
|-- validation/knowledge.sqlite       Shared local review history
|-- reference/                        Additional supplied examples (Adr, Jay)
|-- archive/                          Historical snapshots and relocation records
|-- raw_logs/                         Legacy recorder defaults and compatibility paths
|-- recorded_journey/                 Legacy CLI defaults and compatibility paths
|-- node_modules/                     Installed dependencies
`-- ms-playwright/                    Local browser binaries, when installed
```

Each environment owns its scenario folders. Preserve the `PS_01`, `PS_02`, etc.
identifier across all stages; never mix Dev and Parity evidence just because the
scenario number matches. Source documents may use `PS-01`; retain their original
names/content and record that identifier alongside the canonical `PS_01` name.
Empty stages are placeholders, not evidence that the phase has completed.

Each `generated/` or `refined/` directory is a complete runnable bundle. A feature
alone is insufficient: it needs its matching locators, support definitions,
configuration, and fixtures. Keep the generator's internal filenames unchanged.

For existing commands, `recorded_journey/ps01` points to
`par_scn_logs/PS_01/refined` through a Windows junction. The old
`raw_logs/dev_scn_logs/PS_NN` and `raw_logs/par_scn_logs/PS_NN` paths use
scenario-level junctions to the corresponding `inputs/` folders, preserving
previous direct artifact paths.
The two original top-level raw JSON paths are hard links to the consolidated
Parity inputs. These are compatibility paths, not separate editable copies;
new work should use canonical environment paths. Local junctions/hard links are
not portable Git configuration and are not required by the new commands.
Historical reports retain their original path strings. Relocations are recorded
in `archive/20261120-before-simplification/reorganization.json`.

## Setup and component responsibilities

Run commands in PowerShell from the repository root. Python uses the standard
library; Node dependencies are declared in `package.json`.

```powershell
npm ci
npx playwright install firefox
```

When using browser binaries already installed in this repository:

```powershell
$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\ms-playwright"
```

The main CLI exposes `learn`, `generate`, `run`, `all`, and `self-test`.
`learn` records interactions; `generate` converts recorded JSON events to a
feature, locators, runtime, and configuration; `run` executes the saved bundle
through Cucumber and Playwright. `all` combines learning and generation; use the
explicit phase commands for reviewed scenarios. Check `--help` for each command.
Without explicit paths, the legacy `--project`/`--scenario` defaults still use
`raw_logs/` and `recorded_journey/`. Use `--raw-log` and `--out` for this layout.

`STEPS_TS` in the Python file is the runtime template. Each generated
`support/recorded_journey.steps.ts` is a copy. Reusable runtime fixes must be
applied to the template and the affected saved bundle, with relevant regression
checks. Do not regenerate a refined bundle to synchronize its runtime: generation
also overwrites the feature and locators.

## Phase 1: place and identify raw evidence

Create `dev_scn_logs/PS_NN/inputs/` for Dev, or
`par_scn_logs/PS_NN/inputs/` for Parity. Place the scenario's recorder JSON, HTML
report, JSON report, and associated screenshots/assets there. Preserve original
filenames and relative asset paths. Keep separate recordings in named subfolders
if filenames collide; never silently overwrite a prior recording.

The recorder JSON contains an `events` array. A report JSON describes objectives,
actions, expected results, and evidence; it is not interchangeable with recorder
JSON. The current review tool supports the existing learn-report JSON schema.
Other schemas need explicit investigation, not assumed compatibility.

Before generating, identify the source URL/environment, scenario identifier,
recording time, report time, and which raw JSON is the selected generation input.
A report from another run is supplementary evidence. Matching filenames or dates
alone do not establish that it describes the same recording. Keep conflicting or
unresolved provenance visible for review.

Maintain a small `manifest.json` at the scenario root. Record environment and
scenario, selected input paths and SHA-256 hashes, report paths, the generation
command, generated/refined feature paths, review paths, and execution evidence
paths with honest status. Paths in the manifest are relative to the scenario
folder. This is a contributor-maintained record, not a new runtime dependency.
Do not store credentials or OTP values in it. Original inputs remain unchanged.

## Phase 2: generate the initial journey

The generator consumes **recorder JSON only**. HTML and JSON reports are used in
the next phase; the generator does not interpret their business expectations.
It converts recorded actions into Gherkin and Examples, builds locator mappings,
and emits the existing TypeScript runtime and configuration.

For example, the supplied Parity PS_02 inputs use these names:

```powershell
$EnvironmentFolder = "par_scn_logs" # Use dev_scn_logs for Dev
$Scenario = "PS_02"
$Case = Join-Path $EnvironmentFolder $Scenario
$Raw = Join-Path $Case "inputs/app_json_PS-02.json"
$Report = Join-Path $Case "inputs/report.json"
if (Test-Path "$Case/generated/cucumber.js") {
    throw "A generated baseline already exists. Preserve it before regenerating."
}
python recorded_journey_pipeline.py generate --raw-log "$Raw" --scenario "$Scenario" --out "$Case/generated"
if ($LASTEXITCODE -ne 0) { throw "Generation failed" }
```

Substitute the actual filenames for other scenarios. Generation opens no browser.
Inspect `generated/report.json` and terminal warnings for omitted actions, missing
recorded interactions, masked data, and unresolved checks. Generation success does
not mean the feature is ready to run. Add required upload fixtures to the bundle
and record their origin.

Keep `generated/` as the baseline for this input/version. To start refinement,
copy the entire bundle once:

```powershell
if (Test-Path "$Case/refined/cucumber.js") {
    throw "A refined bundle already exists. Review it without overwriting it."
}
New-Item -ItemType Directory -Force "$Case/refined" | Out-Null
Copy-Item -Path "$Case/generated/*" -Destination "$Case/refined" -Recurse
New-Item -ItemType Directory -Force "$Case/refined/validation" | Out-Null
```

If the baseline must be regenerated later, preserve its previous version and
associated hashes first. Do not overwrite the refined feature or its fixes.
A newly generated baseline is not necessarily the historical baseline of an
imported refined feature; record that distinction in the manifest.

## Phase 3: agent pre-execution refinement

Give the coordinating agent the environment/scenario folder, selected raw JSON,
HTML and JSON reports, generated bundle, refined bundle, and this guide. Request
pre-execution refinement explicitly. When multi-agent tools are available, the
coordinator can spawn reviewers for evidence/requirements coverage, sequence/data
consistency, and locator/runtime checks. Each reviewer returns findings and
references; one coordinator owns edits to the shared refined bundle. Assign
separate output files to prevent concurrent overwrites. If agent spawning is not
available, perform these same reviews sequentially and state that limitation.

A suitable request is:

> Review par_scn_logs/PS_02 before execution. Use inputs as evidence and generated
> as the baseline. Spawn reviewers for coverage, sequence/data, and runtime
> checks. Consolidate evidence-backed corrections into refined, preserve review
> artifacts and diffs, and report unresolved blockers. Do not execute yet.

Start with the existing evidence inventory:

```powershell
python tools/review/validate_journey.py --feature "$Case/refined/features/recorded_journey.feature" --raw "$Raw" --report "$Report" --output "$Case/refined/validation/inventory.json"
```

Exit code 2 means findings or semantic review remain; it is not a browser failure.
The inventory does not launch a browser. It parses Gherkin, bindings, Examples,
locators, and report evidence, and stores a review snapshot in the shared local
`validation/knowledge.sqlite` by default.

Agents must read the HTML and JSON reports as well as the raw events. Check the
scenario objective, expected outcomes, negative cases, action order, dialogs,
dropdown state, upload completion, dynamic selectors, data dependencies, and
missing assertions. Preserve links to raw event IDs and report evidence. Recorded
exploration or an application error must not become an assumed successful step.

Search prior findings before proposing a reusable correction:

```powershell
python tools/review/knowledge.py --query "dropdown" --output "$Case/refined/validation/knowledge-search.json"
```

Previous findings are hypotheses to validate against this environment and runtime.
The tool does not automatically apply fixes. Agents edit the refined feature,
locators, or support definitions only when evidence supports the change. Save
before/after diffs, rationale, source references, and unresolved questions under
`refined/validation/`. Keep generated and inputs unchanged.

Re-inventory after edits. Produce `semantic-review.json` bound to the current
feature hash and the inventory's complete input hash map, with one decision per
step and explicit coverage gaps. [The detailed review procedure](validation_workflow.md)
describes the schema and allowed dispositions. Then validate the decisions:

```powershell
python tools/review/validate_journey.py --feature "$Case/refined/features/recorded_journey.feature" --raw "$Raw" --report "$Report" --output "$Case/refined/validation/review.json" --semantic-review "$Case/refined/validation/semantic-review.json" --corrections "$Case/refined/validation/corrections.json"
```

Create the correction audit before using `--corrections`; omit that argument if
there were no corrections. Only `preexecution_reviewed` exits 0. Unresolved
findings, unsupported steps, coverage gaps, and operator checkpoints remain
blockers under the current validator. Do not falsify dispositions to pass it.
A reviewed feature is evidence-supported, not yet verified by live execution.

The phase output is the refined runnable bundle, current inventory and semantic
review, correction audit/diff, and an explicit readiness or blocked decision in
the scenario manifest. Changed inputs invalidate the prior review.

## Phase 4: agent execution and repair

Once execution is requested and prerequisites are resolved, the agent executes
the refined bundle, observes failures, repairs supported defects, and verifies
the result. Supply real test credentials, required fixtures, the intended
application environment, and any operator input arrangements. Avoid persisting
secrets in the feature or logs. For the existing email placeholder:

```powershell
$env:PS01_ENROLLMENT_EMAIL = Read-Host "Accessible test mailbox"
```

The variable applies to that PowerShell session. A dummy address cannot receive
an OTP. The current manual-checkpoint step raises an operator-input error; it
does not interactively wait for an OTP. Reaching that boundary is distinct from
completed submission. Keep manual intervention visible in the result.

Create a unique evidence folder before each attempt, and preserve the exact
bundle about to run. These commands use the `$Case` variable from above:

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

The runner uses the saved feature and definitions; it does not regenerate them
or automatically repair failures. `--headless` and `--base-url` are available,
but an environment override needs matching evidence and data. Runner output is
normally `refined/reports/cucumber.json` and a failure screenshot when available.
Preserve it after every attempt because subsequent runs may overwrite it. Label
old screenshots or copied reports by their timestamps/run identity; their mere
presence does not prove they belong to the latest attempt. The optional validator
`--run` provides a strict review gate and stores a run under `refined/reports/`;
see the review guide. Direct `run` does not enforce that gate.

On failure, the execution agent should:

1. Identify the failed step and inspect its actual runtime state and evidence.
   Distinguish application/data issues from feature, locator, timing, or helper defects.
2. Preserve the failure, then make the smallest evidence-backed correction in
   `refined/`. Update or create a Gherkin definition when necessary; reuse existing
   helpers and synchronize shared fixes into the generator template.
3. Save the diff, reason, affected steps, and validation under the attempt folder.
   Re-run static checks and refresh semantic review where the change invalidates it.
4. Check whether another replay is safe for the scenario's existing state. Never
   blindly repeat submission, registration, or other state-changing actions.
5. Perform a fresh replay when appropriate. Record any diagnostic continuation
   separately; it does not establish an uninterrupted pass.

Keep correction audits in the existing review-history workflow with input hashes
and evidence, so later agents can search them before execution. This is an
agent-maintained loop using existing components, not a hidden autonomous service.
If blocked by the application, missing data, or operator input, record the precise
boundary rather than removing assertions or claiming completion.

Each attempt should retain its input/bundle hashes, command, exit code, Cucumber
result, available screenshots, correction diff, and outcome summary. Update
`manifest.json` with the attempt path and status. Mark a scenario verified only
when a fresh run satisfies the required terminal assertions. Checkpoint
reachability, diagnostic recovery, and skipped steps are not an end-to-end pass.

## Verification and maintenance

These checks do not launch the application:

```powershell
python recorded_journey_pipeline.py self-test
python -m unittest discover -s tests -p test_validate_journey.py
node tools/review/journey_static_check.js "$Case/refined/features/recorded_journey.feature" "$Case/refined/support/recorded_journey.steps.ts" "$Case/refined/locators.json"
node node_modules/typescript/bin/tsc --noEmit --project "$Case/refined/tsconfig.json"
```

The JavaScript runtime/dropdown tests in `tests/` launch browsers; the dropdown
test also loads the portal widget library. Run them only in an appropriate
execution session. Passing static checks proves neither live selector behavior
nor successful submission.

Reuse the existing pipeline, validator, static checker, and knowledge store.
Inspect their implementation before changing behavior. Avoid additional runners
or duplicate helper scripts. Preserve existing working behavior and keep fixes
focused. Archive experiments separately; archived automation is not an active
entry point. Input artifacts, generated data, execution evidence and local
knowledge may contain client data and remain ignored by Git; sanitized manifests
and directory placeholders describe the layout for new contributors.

Keep this guide, AGENTS.md, and executable examples aligned whenever paths or
behavior change. Historical supplementary documents describe their original
context; this guide defines the current lifecycle.
 