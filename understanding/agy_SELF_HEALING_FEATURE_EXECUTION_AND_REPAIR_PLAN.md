# Architecture & Implementation Plan: Autonomous Feature Execution & Surgical Self-Healing Loop

> **Document Location**: `understanding/SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN.md`  
> **Status**: Design & Architectural Blueprint (Pending User Approval Before Implementation)  
> **Target Script**: `feature_self_healing_runner.py` (to be bundled in `qe_enhancements_bundle/`)  
> **Target Companion Protocol**: `AGENT.md` (Governing rules for autonomous surgical repair)  

---

## 1. Executive Summary & Vision

When automated Quality Engineering pipelines generate Cucumber feature files from recorded journeys, certain scenarios fail during initial execution due to:
* Step text or regex binding mismatches with step definitions.
* Dynamic locator changes or missing accessibility roles.
* Asynchronous timing issues (DOM elements rendering after an animation or AJAX call).
* Input format discrepancies (e.g., date formats, masked phone numbers).

Currently, fixing these requires either manually editing the feature file or regenerating the entire scenario, which risks overwriting previously working steps.

### The Proposed Solution
An **Autonomous, Surgical Self-Healing Runner** that:
1. **Executes** the feature file step-by-step.
2. **Detects** the exact failing step, isolating its line number, step text, DOM snapshot, and failure error.
3. **Freezes and logs** the execution state up to the failure in a dedicated forensic attempt directory.
4. **Performs a surgical repair** strictly on the failing step (or its immediate pre-condition/locator) without altering any other part of the feature file.
5. **Resumes execution** from the point of failure (or fast-forwards through already-passed steps using saved session state).
6. **Repeats** this process until the scenario passes end-to-end or reaches a hard application boundary.
7. **Maintains a dedicated `execution/` history** with isolated failure logs, diff patches, and console recordings for every attempt.

---

## 2. First Principles of Surgical Self-Healing

```mermaid
flowchart TD
    A["Start Feature Execution"] --> B["Execute Feature Step-by-Step"]
    B --> C{"Step Status?"}
    C -- "PASS" --> D{"More Steps?"}
    D -- "YES" --> B
    D -- "NO" --> E["Scenario PASSED End-to-End"]
    C -- "FAIL" --> F["Snapshot State to execution/<feature>_attempt_<N>/"]
    F --> G["Write Isolated failure.log & console.log"]
    F --> H["Surgically Analyze Failing Step Only"]
    H --> I["Apply Surgical Patch to Feature File"]
    I --> J["Save repair_diff.patch & updated feature"]
    J --> K["Resume Execution from Failed Step (or Fast-Forward)"]
    K --> B
```

### The 4 Fundamental Axioms:
1. **Axiom of Locality (Minimal Surgical Blast Radius)**:
   Never regenerate or touch steps $1$ to $N-1$ that have already proven to work. Only modify step $N$.
2. **Axiom of Provenance (Forensic Preservation)**:
   Every execution attempt is immutable. Before a single character in the feature file is changed, the original feature file, terminal output, failure stack trace, and Cucumber JSON report must be snapshotted in a timestamped attempt directory.
3. **Axiom of Isolated Failure Analysis**:
   Standard terminal logs mix informative output with raw stack traces. The system must generate a separate, clean `failure_analysis.md` isolating:
   - Failing Gherkin Step & Line Number
   - Expected vs. Actual State
   - Playwright Action Error (e.g. `Element not attached`, `Timeout 2500ms exceeded`)
   - Proposed Surgical Fix
4. **Axiom of Verified Progression**:
   A fix is only considered successful if the repaired step passes and execution advances to subsequent steps.

---

## 3. Forensic Folder & Logging Architecture

For every feature file, a dedicated `execution/` folder will be maintained alongside the feature file (or inside the scenario folder). Inside `execution/`, every repair iteration creates an isolated attempt subfolder.

### Directory Structure Blueprint:
```text
<project_root>/
└── <scenario_or_feature_dir>/
    ├── features/
    │   └── UserRegistration.feature             <-- Live feature file (surgically updated)
    │
    └── execution/                               <-- Master execution history
        ├── UserRegistration_attempt_01/        <-- First attempt (failed on Step 4)
        │   ├── feature_file_before_changes.feature  <-- Copy of original feature file
        │   ├── console.log                     <-- Raw terminal output up to failure
        │   ├── failure.log                     <-- Clean isolated stack trace & error text
        │   ├── failure_analysis.md             <-- Diagnostic report (DOM snippet, root cause, repair plan)
        │   ├── repair_diff.patch               <-- Exact unified diff showing the surgical fix
        │   ├── reports/
        │   │   ├── cucumber.json               <-- Official Cucumber JSON output
        │   │   └── screenshot_step_4.png       <-- Playwright failure screenshot
        │   └── result.txt                      <-- Status: FAILED | Failing Line: 14 | Error: Timeout
        │
        ├── UserRegistration_attempt_02/        <-- Second attempt (repaired Step 4, failed on Step 8)
        │   ├── feature_file_before_changes.feature  <-- Feature file as it was before attempt 2
        │   ├── console.log
        │   ├── failure.log
        │   ├── failure_analysis.md
        │   ├── repair_diff.patch
        │   ├── reports/
        │   │   ├── cucumber.json
        │   │   └── screenshot_step_8.png
        │   └── result.txt                      <-- Status: FAILED | Failing Line: 26
        │
        └── UserRegistration_attempt_03/        <-- Third attempt (repaired Step 8 -> PASSED)
            ├── feature_file_before_changes.feature
            ├── console.log
            ├── reports/
            │   └── cucumber.json
            └── result.txt                      <-- Status: PASSED (All 12 steps passed)
```

---

## 4. Mechanics of "Resume from Where It Stopped"

A core challenge in browser-based test automation is: *How do you resume execution from step $N$ without re-doing steps $1$ to $N-1$ from scratch?*

We design a **hybrid 3-tier resume architecture**:

### Tier 1: In-Flight Live Browser Context (Fastest — 0 Reload)
* When a step fails, the Playwright browser page is **kept open in an idle pause state** for 15 seconds.
* The script diagnoses the failure, applies the surgical fix to the locator or step definition in memory, and immediately retries the action on the **live, already-authenticated DOM**.
* If successful, execution proceeds seamlessly to Step $N+1$ without refreshing or restarting the browser.

### Tier 2: Storage State & Cookie Rehydration (Fast Resume)
* If the browser process crashed or page navigation broke, the runner uses Playwright's `storageState` (saved cookies, local storage, session storage) captured after the last successful step.
* It launches the browser, loads the saved authentication state, navigates directly to the current URL of step $N$, and executes the repaired step.

### Tier 3: Deterministic Fast-Forward Replay (100% Reliable Fallback)
* If the application state cannot be resumed via cookies (e.g. multi-step transactional wizards where backend state progresses per step):
  - Steps $1$ through $N-1$ are marked as **fast-forward steps** (timeouts lowered to 1000ms, animations disabled).
  - The runner rapidly replays the proven prefix in 2–3 seconds to reach step $N$.
  - It then executes the surgically repaired step $N$ and continues normally.

---

## 5. Surgical Repair Heuristics & Decision Tree

When step $N$ fails, the repair engine analyzes the error using 4 specialized repair heuristics:

```mermaid
graph TD
    Err["Step N Fails"] --> Detect{"Analyze Error Type"}
    
    Detect -- "Undefined Step / Regex Mismatch" --> H1["Heuristic 1: Step Normalization<br/>Align phrasing with generic.steps.ts regex"]
    Detect -- "Element Not Found / Timeout" --> H2["Heuristic 2: Locator & Alias Repair<br/>Probe secondary strategies or adjust field alias"]
    Detect -- "Element Blocked / Overlay" --> H3["Heuristic 3: Visibility & Overlay Wait<br/>Inject explicit wait-for-detachment or scroll"]
    Detect -- "Data Validation / Format Error" --> H4["Heuristic 4: Test Data Surgical Tuning<br/>Normalize format (e.g. quotes, date format)"]
    
    H1 --> Diff["Generate repair_diff.patch"]
    H2 --> Diff
    H3 --> Diff
    H4 --> Diff
```

### Heuristic 1: Phrasing & Parameter Normalization
* *Problem*: Generator writes `When I fill "John" into field "first_name"`, but step definitions expect `When I enter "John" into "first_name" on "Registration" page`.
* *Surgical Fix*: Re-maps the Gherkin step text on Line $N$ to match canonical step definition patterns in `generic.steps.ts`.

### Heuristic 2: Dynamic Locator & Container Scoping
* *Problem*: Locator `#submit` timed out because the form is nested in an iframe or a tab container `#tab-billing`.
* *Surgical Fix*: Updates the field's strategy in `locators.json` or adds container scoping to the step on Line $N$:
  `When I click "Submit" within "#tab-billing" on "Checkout" page`.

### Heuristic 3: Auto-Scroll & Overlay Detachment
* *Problem*: Action failed because a fixed footer or spinner overlay intercepted the click.
* *Surgical Fix*: Injects a pre-condition step right before Line $N$:
  `And I wait for loading overlay to disappear`.

### Heuristic 4: Data Parameter Normalization
* *Problem*: Input failed because the field requires `11/25/2026` but step passed `2026-11-25`.
* *Surgical Fix*: Adjusts the string literal in the Gherkin step on Line $N$ to match the required DOM input mask.

---

## 6. The `AGENT.md` Protocol Specification

We will create a comprehensive, authoritative `AGENT.md` document that defines the operating rules for the AI coding agent and runner script.

### Key Sections to be Included in `AGENT.md`:
1. **Mission Statement**: Autonomously achieve 100% green feature execution through surgical repair.
2. **Cardinal Rules of Repair**:
   - 🚫 **Rule of Non-Destruction**: NEVER delete a failing `Then I should see ...` assertion step just to make the test pass. The assertion is the specification.
   - 🚫 **Rule of Localization**: NEVER edit lines outside the failing step's immediate scope.
   - 🚫 **Rule of Non-Force**: NEVER inject `{ force: true }` blindly. Address the underlying actionability issue (scroll, detachment, visibility).
   - ✅ **Rule of Snapshotting**: ALWAYS create the `execution/<attempt_id>/` folder and store the original feature file *before* applying any edit.
   - ✅ **Rule of Clean Termination**: If a step fails 3 consecutive times with the same error, halt, classify it as an **Application Blocker** or **Prerequisite Defect**, and document it in `result.txt`.
3. **Diagnostic Checklist**: Step-by-step procedure for analyzing `console.log`, `failure.log`, and `cucumber.json`.
4. **Resumption & Verification Procedure**: How to confirm that the repaired step passed before declaring success.

---

## 7. The Runner Script: `feature_self_healing_runner.py`

A new standalone Python script to be placed in `qe_enhancements_bundle/` and the project root.

### CLI Interface:
```powershell
python feature_self_healing_runner.py `
    --feature <path_to_feature_file.feature> `
    --project <project_name> `
    --max-attempts 5 `
    --resume-mode hybrid `
    --browser firefox
```

### Script Modules & Architecture:
* **`FeatureParser`**: Parses `.feature` files into discrete step ASTs, preserving line numbers, whitespace, and comments.
* **`CucumberExecutor`**: Runs the feature file via `cucumber-js`, streaming console output and emitting structured JSON reports.
* **`ForensicArchiver`**: Manages the `execution/<feature>_attempt_<N>/` folders, copying files, generating `console.log`, `failure.log`, and `result.txt`.
* **`FailureAnalyzer`**: Extracts the exact failing step, line number, error code, and failure screenshot.
* **`SurgicalPatcher`**: Applies line-specific replacements to the feature file and emits a unified diff patch.
* **`StatefulResumeController`**: Coordinates live-page retry, cookie rehydration, or deterministic fast-forward replay.

---

## 8. Implementation Roadmap (Phases)

| Phase | Milestone | Deliverables |
| :---: | :--- | :--- |
| **Phase 1** *(Current)* | **Architectural Blueprint & Plan Review** | This document in `understanding/` for user review and approval. |
| **Phase 2** | **Protocol Definition (`AGENT.md`)** | Create `AGENT.md` defining strict operating rules, failure heuristics, and audit rules. |
| **Phase 3** | **Script Development (`feature_self_healing_runner.py`)** | Build the Python runner with forensic snapshotting, execution loop, and surgical patching. |
| **Phase 4** | **Packaging & Bundle Synchronization** | Place the script and `AGENT.md` in `qe_enhancements_bundle/`, update `README.md`, and re-pack `qe_enhancements_bundle.zip`. |
| **Phase 5** | **Live Validation on Real Scenarios** | Test the runner against a live feature file, trigger a simulated failure, and verify automated surgical repair and resume. |

---

## 9. Questions for User Confirmation

Before we begin coding:
1. **Placement**: Are you happy with `feature_self_healing_runner.py` placed in `qe_enhancements_bundle/` and the project root?
2. **Attempt Limits**: Should the default maximum self-healing attempts be set to **5 attempts per feature file** before declaring a hard block?
3. **Execution Folder Location**: Would you prefer the `execution/` folder placed inside the project's scenario folder (e.g. `restful_booker_app/execution/`), or adjacent to the feature file? (Recommended: alongside the feature file or in the project root).
