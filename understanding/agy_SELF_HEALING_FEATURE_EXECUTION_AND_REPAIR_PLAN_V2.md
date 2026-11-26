# Architecture & Implementation Plan: Autonomous Feature Execution & Surgical Self-Healing Loop (v2)

> **Document Location**: `understanding/SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN_V2.md`  
> **Status**: Comprehensive Architectural & Operational Blueprint (Awaiting Final User Approval)  
> **Target Script**: `feature_self_healing_runner.py` (to be created directly inside `qe_enhancements_bundle/`)  
> **Target Companion Protocol**: `AGENT.md` (Governing rules for autonomous surgical repair)  
> **Base Document Reference**: Preserves original [`SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN.md`](./SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN.md) untouched.

---

## 1. Executive Summary & Vision

When automated Quality Engineering pipelines generate Cucumber feature files from recorded journeys, certain scenarios fail during initial execution due to:
* Step text or regex binding mismatches with existing step definitions.
* Dynamic locator changes or missing accessibility roles.
* Asynchronous timing issues (DOM elements rendering after an animation or AJAX call).
* Input format discrepancies (e.g., date formats, masked phone numbers).

Currently, fixing these requires either manually editing the feature file or regenerating the entire scenario, which risks overwriting previously working steps.

### The Proposed Solution
An **Autonomous, Surgical Self-Healing Runner** (`feature_self_healing_runner.py`) governed by strict operating rules in **`AGENT.md`** that:
1. **Executes** the feature file step-by-step.
2. **Detects** the exact failing step, isolating its line number, step text, DOM snapshot, and failure error.
3. **Freezes and logs** the execution state up to the failure in a dedicated forensic attempt directory.
4. **Performs a surgical repair** strictly on the failing step (or its immediate pre-condition/locator) without altering any other part of the feature file.
5. **Resumes execution** at the failed scenario and continues forward through remaining scenarios.
6. **Repeats** this process until the scenario passes end-to-end or reaches a hard application boundary (max 5 attempts).
7. **Maintains a dedicated `execution/` history** with isolated failure logs, diff patches, and console recordings for every attempt.

---

## 2. First Principles of Surgical Self-Healing

```mermaid
flowchart TD
    A["Start Feature Execution"] --> B["Execute Feature Step-by-Step"]
    B --> C{"Step Status?"}
    C -- "PASS" --> D{"More Steps in Scenario?"}
    D -- "YES" --> B
    D -- "NO" --> E{"More Scenarios?"}
    E -- "YES" --> B
    E -- "NO" --> F["Feature File PASSED End-to-End"]
    
    C -- "FAIL" --> G["Snapshot State to execution/<feature>_attempt_<N>/"]
    G --> H["Write Isolated failure.log & console.log"]
    G --> I["Classify Defect (Feature vs. External)"]
    I --> J{"Automatic Repair Safe?"}
    J -- "NO (App/Env/POM Defect or Loop)" --> K["Stop with Actionable Evidence"]
    J -- "YES" --> L["Apply Surgical Patch to Failing Step/Scenario Only"]
    L --> M["Verify Valid Gherkin & Save repair_diff.patch"]
    M --> N["Resume at Failed Scenario & Continue Forward"]
    N --> B
```

### The 4 Fundamental Axioms:
1. **Axiom of Locality (Minimal Surgical Blast Radius)**:
   Never regenerate or touch steps that have already proven to work. Only modify the specific failed step, its scenario, and associated Examples cells.
2. **Axiom of Provenance (Forensic Preservation)**:
   Every execution attempt is immutable. Before a single character in the feature file is changed, the original feature file, terminal output, failure stack trace, and Cucumber JSON report must be snapshotted in a timestamped attempt directory.
3. **Axiom of Isolated Failure Analysis**:
   Standard terminal logs mix informative output with raw stack traces. The system must generate a separate, clean `failure.log` and `failure_analysis.md` isolating:
   - Failing Gherkin Step & Line Number
   - Expected vs. Actual State
   - Playwright Action Error (e.g. `Element not attached`, `Timeout 2500ms exceeded`)
   - Proposed Surgical Fix
4. **Axiom of Verified Progression**:
   A fix is only considered successful if the repaired step passes and execution advances to subsequent steps and scenarios.

---

## 3. Forensic Folder & Logging Architecture

For every feature file, a dedicated `execution/` folder will be maintained alongside the feature file (or inside the scenario folder). Inside `execution/`, every repair iteration creates an isolated, timestamped attempt subfolder.

### Directory Structure Blueprint:
```text
<project_root>/
└── <scenario_or_feature_dir>/
    ├── features/
    │   └── UserRegistration.feature             <-- Live feature file (surgically updated)
    │
    └── execution/                               <-- Master execution history
        ├── UserRegistration_attempt_01/        <-- First attempt (failed on Step 4)
        │   ├── feature_file_before_the_changes.feature  <-- Exact copy of feature file before this run
        │   ├── console.log                     <-- Full terminal output up to failure point
        │   ├── failure.log                     <-- Clean isolated stack trace & error text
        │   ├── failure_analysis.md             <-- Diagnostic report (DOM snippet, root cause, repair plan)
        │   ├── repair_diff.patch               <-- Exact unified diff showing the surgical fix
        │   ├── reports/
        │   │   ├── cucumber.json               <-- Official Cucumber JSON output
        │   │   └── screenshot_step_4.png       <-- Playwright failure screenshot
        │   └── result.txt                      <-- Status: FAILED | Failing Line: 14 | Error: Timeout
        │
        ├── UserRegistration_attempt_02/        <-- Second attempt (repaired Step 4, failed on Step 8)
        │   ├── feature_file_before_the_changes.feature  <-- Feature file as it was before attempt 2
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
            ├── feature_file_before_the_changes.feature
            ├── console.log
            ├── reports/
            │   └── cucumber.json
            └── result.txt                      <-- Status: PASSED (All steps passed end-to-end)
```

---

## 4. Mechanics of "Resume at Failed Scenario & Continue Forward"

A core requirement is: *How do you resume execution at the failed scenario and continue forward without unnecessary full-suite reruns?*

We design a **hybrid 3-tier resume architecture**:

### Tier 1: Targeted Scenario Continuation via Cucumber CLI Line/Tag Targeting
* Cucumber-js natively supports executing specific scenarios by line number:
  ```powershell
  npx cucumber-js features/UserRegistration.feature:25 --config=cucumber.js
  ```
* Once step $N$ in scenario $S$ is repaired, the runner invokes Cucumber starting from the failed scenario's line number, executing scenario $S$ and allowing it to flow forward through all subsequent scenarios $S+1, S+2, \dots$ to completion.

### Tier 2: Storage State & Session Rehydration (Fast Resume)
* For multi-page authenticated workflows, Playwright's `storageState` (saved cookies, local storage, session storage) is persisted after each passed scenario.
* The runner loads the active session state, avoiding redundant login and onboarding steps when resuming.

### Tier 3: Deterministic Fast-Forward Replay (100% Reliable Fallback)
* If the scenario involves an in-memory transactional wizard where prior steps must execute to build DOM state:
  - Steps $1$ through $N-1$ of the failed scenario are marked as **fast-forward steps** (reduced timeouts, disabled animations).
  - The runner rapidly replays the proven prefix to reach step $N$.
  - It executes the surgically repaired step $N$ and continues forward through remaining scenarios.

---

## 5. Agent Operating Rules (`AGENT.md` Specification)

The autonomous self-healing runner and any assisting LLM agent must strictly follow the **8 Cardinal Rules of Surgical Repair**:

1. **Sole Task Focus**: Treat the current feature and reported first failure as the sole task.
2. **Minimal Surgical Blast Radius**: Make the smallest possible Gherkin correction that resolves that failure.
3. **Strict Localization**: Edit only the failed scenario, failed step, and its immediately associated Examples cells if applicable.
4. **Byte-for-Byte Preservation**: Preserve all other scenarios byte-for-byte where possible; never refactor, reformat globally, reorder scenarios, or broaden coverage.
5. **Step Definition Extension**: Invent new steps wherever needed and add the new step definition, if they are not present in `generic.steps.ts`.
6. **Feature Semantics Over Infrastructure**: Prefer correcting feature semantics (wrong action, control name, page name, assertion, data placeholder, or unsupported syntax) over changing test infrastructure.
7. **Absolute Rule of Non-Bypassing**: Never delete a scenario, add an ignore/skip tag, weaken an assertion without evidence, or mark a failing action as a comment merely to obtain a pass.
8. **Syntax Verification**: Verify the repaired text remains valid Gherkin before returning it or attempting re-execution.

---

## 6. Failure Classification and Stopping Rules

The self-healing runner operates under strict deterministic stopping boundaries. It must never loop infinitely or guess blindly.

| Classification | Automatic feature repair? | Result |
| :--- | :---: | :--- |
| **Unsupported/incorrect generated Gherkin step** | **Yes** | Repair the failing step only (align with step definitions). |
| **Wrong generated page/control text with supporting locator evidence** | **Yes** | Repair that step only (update field key or page name). |
| **Incorrect placeholder or Examples cell** | **Yes** | Repair the related step/table cell only (fix data formatting/masking). |
| **Gherkin parse error localized to one scenario** | **Yes** | Repair that scenario only (fix syntax/table formatting). |
| **Locator/POM/runtime failure** | **No** | Preserve evidence and stop; root cause is outside the feature file. |
| **Browser, environment, credentials, network, or application defect** | **No** | Preserve evidence and stop (operator intervention required). |
| **Same failure fingerprint after a repair** | **No** | Stop early to prevent a repair loop. |
| **Repair limit reached (Max 5 attempts)** | **No** | Stop with a clear exhausted-retries result. |

---

## 7. The Runner Script: `feature_self_healing_runner.py`

A new standalone Python script to be placed directly in `qe_enhancements_bundle/` and the project root.

### CLI Interface:
```powershell
python qe_enhancements_bundle/feature_self_healing_runner.py `
    --feature <path_to_feature_file.feature> `
    --project <project_name> `
    --max-attempts 5 `
    --resume-mode scenario-forward `
    --browser firefox
```

### Script Modules & Architecture:
* **`FeatureParser`**: Parses `.feature` files into discrete scenario/step ASTs, preserving exact line numbers, comments, and whitespace.
* **`CucumberExecutor`**: Runs the feature file via `cucumber-js`, streaming console output and emitting structured JSON reports.
* **`ForensicArchiver`**: Manages the `execution/<feature>_attempt_<N>/` folders, creating:
  - `feature_file_before_the_changes.feature`
  - `console.log` (full terminal stream)
  - `failure.log` (clean isolated stack trace)
  - `failure_analysis.md` (diagnostic context)
  - `result.txt` (summary metrics)
  - `repair_diff.patch` (exact unified diff)
* **`FailureAnalyzer`**: Extracts the exact failing step, line number, error code, and failure screenshot.
* **`SurgicalPatcher`**: Applies line-specific replacements to the feature file without altering other scenarios.
* **`StepDefManager`**: Automatically appends new step definitions to `generic.steps.ts` or project step files if a missing step is invented.
* **`StoppingGuard`**: Tracks failure fingerprints across attempts. If attempt $N+1$ produces the identical failure signature as attempt $N$, or if attempt count reaches 5, halts immediately.

---

## 8. Acceptance Criteria

The work is complete when a user can run one command against a project/scenario and the system:

1. **Creates the current `.feature` file** before execution;
2. **Persists one clean, timestamped evidence directory** for every test attempt;
3. **Stores full console output and a separate, structured failure document** on every failure;
4. **Changes only the reported feature's failing scenario/step area** when a repair is safe;
5. **Resumes at the failed scenario** and then continues forward through remaining scenarios;
6. **Never silently changes other files** or bypasses failures; and
7. **Stops with actionable evidence** when the defect lies outside feature-file scope.

---

## 9. Implementation Roadmap

| Phase | Milestone | Deliverables |
| :---: | :--- | :--- |
| **Phase 1** *(Current)* | **Architectural Blueprint & Plan Review** | This document in `understanding/SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN_V2.md` for user approval. |
| **Phase 2** | **Protocol Definition (`AGENT.md`)** | Create `AGENT.md` in `qe_enhancements_bundle/` containing the exact 8 rules, stopping table, and repair instructions. |
| **Phase 3** | **Script Development (`feature_self_healing_runner.py`)** | Develop the standalone self-healing runner in `qe_enhancements_bundle/` with forensic archiving, surgical patching, and scenario continuation. |
| **Phase 4** | **Step Definition Auto-Extension** | Implement logic to detect missing steps and append new definitions if absent from `generic.steps.ts`. |
| **Phase 5** | **Live Verification** | Update `README.md` in the bundle folder, and test the complete loop on a live feature file. |
