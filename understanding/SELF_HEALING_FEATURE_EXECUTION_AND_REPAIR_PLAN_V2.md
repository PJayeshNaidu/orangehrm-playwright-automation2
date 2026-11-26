# Architecture & Implementation Plan: Autonomous Feature Execution & Surgical Self-Healing Loop (v2.1)

> **Document Location**: `understanding/SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN_V2.md`  
> **Status**: Fully Resolved & Authoritative Implementation Blueprint  
> **Target Script**: `feature_self_healing_runner.py` (built directly inside `qe_enhancements_bundle/`)  
> **Target Companion Protocol**: `AGENT.md` (Governing rules for autonomous surgical repair)  
> **Target Verification Project**: `restful_booker_app` (`https://automationintesting.online/`)  

---

## 1. Executive Summary & Vision

When automated Quality Engineering pipelines generate Cucumber feature files from recorded journeys, certain scenarios fail during initial execution due to:
* Step text or regex binding mismatches with existing step definitions.
* Dynamic locator changes or missing accessibility roles.
* Asynchronous timing issues (DOM elements rendering after an animation or AJAX call).
* Input format discrepancies (e.g., date formats, masked phone numbers).

Currently, fixing these requires either manually editing the feature file or regenerating the entire scenario, which risks overwriting previously working steps.

### The Self-Healing Architecture
An **Autonomous, Surgical Self-Healing Runner** (`feature_self_healing_runner.py`) governed by strict operating rules in **`AGENT.md`** that:
1. **Executes** the feature file step-by-step.
2. **Detects** the exact failing step, isolating its line number, step text, DOM snapshot, and failure error.
3. **Freezes and logs** the execution state up to the failure in a dedicated forensic attempt directory.
4. **Performs a surgical repair** strictly on the failing step (or its immediate pre-condition/locator) using the configured LLM client with deterministic pre-validation, without altering any other part of the feature file.
5. **Resumes execution** at the failed scenario and continues forward through remaining scenarios.
6. **Handles missing steps** by allowing evidenced, logged step-definition additions for novel interactions while cleanly stopping on internal runtime/locator bugs.
7. **Maintains a dedicated `execution/` history** with isolated failure logs, diff patches, and console recordings for every attempt (capped at 5 attempts).

---

## 2. Core Decisions & Architectural Resolutions

| Decision Area | Selected Resolution | Architectural Mechanism |
| :--- | :--- | :--- |
| **1. Repair Intelligence** | **Yes, use the existing LLM client** | Uses `src/_llm_client_impl.py` to propose minimal surgical edits. The proposed fix is deterministically validated (AST + regex binding test) before applying. If evidence is insufficient, it halts immediately. |
| **2. Undefined Steps vs. Runtime Defects** | **Allow evidenced, logged step-definition additions** | For *undefined step text*, the runner first attempts Gherkin re-phrasing to match `generic.steps.ts`. If truly novel, it appends an evidenced step definition to `project/src/features/steps/custom_steps.ts`. For *underlying locator/POM failures*, it strictly **stops** and preserves evidence. |
| **3. Live End-to-End Verification** | **`restful_booker_app`** | Feature: `restful_booker_app/features/tstc_enriched_ContactUs.feature`<br>Environment: `https://automationintesting.online/`<br>Browser: Firefox |

---

## 3. First Principles of Surgical Self-Healing

```mermaid
flowchart TD
    A["Start Feature Execution"] --> B["Execute Feature via Cucumber-JS"]
    B --> C{"Step Status?"}
    C -- "PASS" --> D{"More Steps in Scenario?"}
    D -- "YES" --> B
    D -- "NO" --> E{"More Scenarios in Feature?"}
    E -- "YES" --> B
    E -- "NO" --> F["Feature File PASSED End-to-End"]
    
    C -- "FAIL" --> G["Forensic Snapshot to execution/<feature>_attempt_<N>/"]
    G --> H["Write Isolated failure.log & console.log"]
    G --> I["Classify Defect Type"]
    
    I --> J{"Defect Classification"}
    J -- "Undefined Gherkin Step" --> K["Can Re-phrase to generic.steps.ts?"]
    K -- "YES" --> L["Surgically Patch Feature Line Only"]
    K -- "NO" --> M["Append Evidenced StepDef to custom_steps.ts"]
    
    J -- "Semantics / Placeholder / Data Error" --> N["LLM Surgical Fix with Deterministic Validation"]
    N --> O{"Valid Gherkin & Binds?"}
    O -- "YES" --> P["Save repair_diff.patch & Update Feature"]
    O -- "NO" --> Q["Stop: Insufficient Evidence"]
    
    J -- "Locator / POM / Runtime / App Defect" --> R["Stop: Outside Feature Scope"]
    J -- "Duplicate Failure Fingerprint" --> S["Stop Early: Avoid Infinite Loop"]
    J -- "Attempt Count >= 5" --> T["Stop: Exhausted Retries"]
    
    L --> U["Resume at Failed Scenario & Continue Forward"]
    M --> U
    P --> U
    U --> B
```

---

## 4. Forensic Folder & Logging Architecture

For every feature file, a dedicated `execution/` folder is maintained. For every repair iteration, an isolated, timestamped subfolder is created:

```text
<scenario_or_project_folder>/
└── execution/
    └── <feature_file_name_execution_number>/
        ├── feature_file_before_the_changes.feature   <-- Exact copy of feature before this attempt
        ├── console.log                               <-- Full terminal output up to failure
        ├── failure.log                               <-- Clean isolated stack trace & error text
        ├── failure_analysis.md                       <-- Diagnostic report (DOM snippet, root cause, repair plan)
        ├── repair_diff.patch                         <-- Unified surgical diff of changes
        ├── reports/
        │   ├── cucumber.json                         <-- Official Cucumber JSON output
        │   └── screenshot_step_<N>.png               <-- Playwright failure screenshot
        └── result.txt                                <-- Status, failing line, error fingerprint
```

---

## 5. Agent Operating Rules (`AGENT.md` Specification)

The autonomous runner and assisting LLM agent must strictly follow the **8 Cardinal Rules of Surgical Repair**:

1. **Sole Task Focus**: Treat the current feature and reported first failure as the sole task.
2. **Minimal Surgical Blast Radius**: Make the smallest possible Gherkin correction that resolves that failure.
3. **Strict Localization**: Edit only the failed scenario, failed step, and its immediately associated Examples cells if applicable.
4. **Byte-for-Byte Preservation**: Preserve all other scenarios byte-for-byte where possible; never refactor, reformat globally, reorder scenarios, or broaden coverage.
5. **Step Definition Extension**: Invent new steps wherever needed and add the new step definition if not present in `generic.steps.ts`.
6. **Feature Semantics Over Infrastructure**: Prefer correcting feature semantics (wrong action, control name, page name, assertion, data placeholder, or unsupported syntax) over changing test infrastructure.
7. **Absolute Rule of Non-Bypassing**: Never delete a scenario, add an ignore/skip tag, weaken an assertion without evidence, or mark a failing action as a comment merely to obtain a pass.
8. **Syntax Verification**: Verify the repaired text remains valid Gherkin before returning it or attempting re-execution.

---

## 6. Failure Classification & Stopping Boundaries

| Classification | Automatic repair action? | Outcome & Result |
| :--- | :---: | :--- |
| **Unsupported/incorrect generated Gherkin step** | **Yes** | Re-phrase step to match `generic.steps.ts`. |
| **Novel interaction pattern not in generic steps** | **Yes** | Add evidenced, typed step definition to `custom_steps.ts`. |
| **Wrong generated page/control text with supporting locator evidence** | **Yes** | Repair that step only (update field key or page name). |
| **Incorrect placeholder or Examples cell** | **Yes** | Repair the related step/table cell only (fix data formatting). |
| **Gherkin parse error localized to one scenario** | **Yes** | Repair that scenario only (fix syntax/table formatting). |
| **Locator/POM/runtime failure (timeout, not visible, intercepted)** | **No** | Preserve evidence and stop; root cause is outside feature scope. |
| **Browser, environment, credentials, network, or app defect** | **No** | Preserve evidence and stop (operator intervention required). |
| **Same failure fingerprint after a repair** | **No** | Stop early to prevent a repair loop. |
| **Repair limit reached (5 attempts)** | **No** | Stop with a clear exhausted-retries result. |

---

## 7. Acceptance Criteria

The work is complete when a user can run one command against a project/scenario and the system:
1. **Creates the current `.feature` file** before execution;
2. **Persists one clean, timestamped evidence directory** for every test attempt;
3. **Stores full console output and a separate, structured failure document** on every failure;
4. **Changes only the reported feature's failing scenario/step area** when a repair is safe;
5. **Resumes at the failed scenario** and then continues forward through remaining scenarios;
6. **Never silently changes other files** or bypasses failures; and
7. **Stops with actionable evidence** when the defect lies outside feature-file scope.

---

## 8. Verification Environment Specifications

* **Project Directory**: `C:\temp\Packaged-mss-qe-scripts-generator-workflow\restful_booker_app`
* **Target Feature File**: `restful_booker_app\features\tstc_enriched_ContactUs.feature`
* **Live Web URL**: `https://automationintesting.online/`
* **Browser Engine**: Firefox (`--project=firefox`)
* **Underlying Runtime**: Page Objects in `restful_booker_app/src/pom/pages/` and step definitions in `engine/core/generic.steps.ts`.
