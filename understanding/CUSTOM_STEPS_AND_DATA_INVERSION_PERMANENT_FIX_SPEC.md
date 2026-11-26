# QE Automation Architecture & Permanent Remediation Specification

**Document Title**: Architecture Specification: Novel Step Quarantine (`custom_steps.ts`), Semantic Data Key Normalization, and Permanent Pipeline Remediation  
**File Location**: `understanding/CUSTOM_STEPS_AND_DATA_INVERSION_PERMANENT_FIX_SPEC.md`  
**Status**: DRAFT FOR OPERATOR REVIEW  
**Date**: November 26, 2026  
**Target Platform Version**: QE Framework Modernization Bundle v2.1.0  

---

## 📋 Table of Contents
1. [Executive Summary & Purpose](#1-executive-summary--purpose)
2. [Section 1: Novel Step Definition Quarantine (`custom_steps.ts`)](#2-section-1-novel-step-definition-quarantine-custom_stepsts)
   - [1.1 The Architectural Need](#11-the-architectural-need)
   - [1.2 Why Core Files Must Never Be Dynamically Edited](#12-why-core-files-must-never-be-dynamically-edited)
   - [1.3 The 5-Stage Activation Lifecycle](#13-the-5-stage-activation-lifecycle)
   - [1.4 Security & Structural AST Guardrails (`self_healing_step_check.js`)](#14-security--structural-ast-guardrails-self_healing_step_checkjs)
   - [1.5 Complete Sequence Flow Diagram](#15-complete-sequence-flow-diagram)
3. [Section 2: Forensic Analysis of Key/Value Data Inversion](#3-section-2-forensic-analysis-of-keyvalue-data-inversion)
   - [2.1 The Phenomenon Observed](#21-the-phenomenon-observed)
   - [2.2 The 4-Stage Domino Effect Across the Pipeline](#22-the-4-stage-domino-effect-across-the-pipeline)
   - [2.3 Why Empty Strings Were Emitted into Test Data](#23-why-empty-strings-were-emitted-into-test-data)
   - [2.4 Why Delayed Runtime Failures Masked the Root Cause](#24-why-delayed-runtime-failures-masked-the-root-cause)
4. [Section 3: The 4-Layer Permanent Solution](#4-section-3-the-4-layer-permanent-solution)
   - [3.1 Layer 1: Prompt Contract in `prompts/ts_tc_enriched_prompt.jinja`](#31-layer-1-prompt-contract-in-promptsts_tc_enriched_promptjinja)
   - [3.2 Layer 2: Resilient Value Fallback in `src/rawlog_data_extractor.py`](#32-layer-2-resilient-value-fallback-in-srcrawlog_data_extractorpy)
   - [3.3 Layer 3: Semantic Normalization in `workflow_from_tstc.py` & `gherkin_from_workflow.py`](#33-layer-3-semantic-normalization-in-workflow_from_tstcpy--gherkin_from_workflowpy)
   - [3.4 Layer 4: Runtime Defense in `testdata-loader-inline.ts`](#34-layer-4-runtime-defense-in-testdata-loader-inlinets)
5. [Section 4: Verification & Validation Roadmap](#5-section-4-verification--validation-roadmap)

---

## 1. Executive Summary & Purpose

During live end-to-end evaluations across public web platforms (**Restful Booker B&B** and **OrangeHRM Open Source Demo**), two critical structural phenomena were discovered:

1. **Undefined / Novel Step Handling**: When an application requires specialized or unconventional user interactions (complex date pickers, signature canvases, multi-box verification inputs, or drag-and-drop operations), the standard step definition catalog (`generic.steps.ts`) is insufficient. A structured, safe mechanism is needed to synthesize novel step definitions without contaminating or breaking foundational framework code.
2. **Key / Value Data Inversion**: Across multi-scenario features, the AI pipeline routinely inverted data keys and literal values (e.g., using `<Admin>` and `<admin123>` as parameter keys instead of `<username>` and `<password>`). Downstream, this generated blank test data (`""`), leading to unauthenticated sessions, silent form rejections, and cascading locator failures.

This specification document details the exact architectural mechanics of both systems and presents an exhaustive, 4-layer permanent solution to eliminate data inversion across all future test generations.

---

## 2. Section 1: Novel Step Definition Quarantine (`custom_steps.ts`)

### 1.1 The Architectural Need

In a production Cucumber-Playwright framework, standard user interactions are pre-implemented in `engine/core/generic.steps.ts`:
* `Given I am on "{string}" page`
* `When I fill "{string}" into "{string}" on "{string}"`
* `When I click "{string}" on "{string}"`
* `Then I expect_visible "{string}" on "{string}"`

However, real-world enterprise web applications frequently feature interactions that cannot be mapped cleanly into standard clicks or fills:
* **Rich Component Libraries**: Drag-and-drop file upload zones, signature drawing canvases, slider range selectors, OTP multi-box code inputs.
* **Non-Standard Gherkin Phrasing**: Generated scenarios that introduce domain-specific verbs (e.g., `When I authorize payment token "XYZ" on "CheckoutPage"`).

When Cucumber encounters a step without a matching TypeScript binding, execution crashes immediately with an `Undefined Step` error. A resilient platform must have the capacity to autonomously author and execute a missing step definition.

---

### 1.2 Why Core Files Must Never Be Dynamically Edited

A common anti-pattern in AI agent development is permitting an LLM to dynamically rewrite `BasePage.ts` or `generic.steps.ts` when a test fails. **This is strictly prohibited under our platform rules ([AGENT.md](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/qe_enhancements_bundle/AGENT.md)):**

```
+---------------------------------------------------------------------------------+
|                                 BLAST RADIUS RISK                               |
|                                                                                 |
|   [BasePage.ts / generic.steps.ts] ──> Inherited by ALL 50+ Page Objects & Tests |
|   * Editing core files creates massive regression risk across the entire suite. |
|   * A single TypeScript syntax error stops all tests from compiling.            |
|                                                                                 |
|   [src/steps/custom_steps.ts] ───────> Isolated Quarantine Landing Zone         |
|   * Append-only; zero risk to existing generic steps.                           |
|   * Audited by structural AST checks before compilation.                        |
|   * Easily reviewed in version control via unified diffs.                       |
+---------------------------------------------------------------------------------+
```

1. **Massive Blast Radius**: `BasePage.ts` is the root class of every single Page Object in the repository. A modification designed to solve a quirk on one page can silently break dozens of unrelated passing scenarios.
2. **Compilation Cascades**: Any TypeScript syntax, scoping, or import error in `BasePage.ts` causes `ts-node` to abort compilation, taking down the entire test run.
3. **Auditability & Traceability**: Human QA leads and security auditors cannot easily verify whether a framework engine edit was authentic or a hallucinated shortcut.

**The Solution**: All novel step definitions authored by the self-healing runner are quarantined in a dedicated, isolated file:
`<project>/src/steps/custom_steps.ts`.

---

### 1.3 The 5-Stage Activation Lifecycle

`custom_steps.ts` is not invoked during standard pipeline runs. It is activated exclusively through the autonomous repair protocol:

1. **Stage 1: Failure Classification (`undefined_step`)**:
   Cucumber terminates with status `undefined`. The runner extracts the failing step text, keyword (`Given`, `When`, or `Then`), and scenario context from `cucumber.json`.
2. **Stage 2: Generic Step Rephrase Probe**:
   The runner first checks whether the step was simply a slight linguistic variation of an existing generic step. If a rephrase is possible, it patches the `.feature` file instead of authoring code.
3. **Stage 3: Proposal Generation (`propose_custom_step`)**:
   If the interaction is genuinely novel, the runner queries the LLM with:
   * The failing step text and keyword.
   * Available locators from `<project>/locators/`.
   * Existing Page Object methods and signatures.
   The LLM generates a self-contained TypeScript snippet using Cucumber expressions and Playwright APIs.
4. **Stage 4: Structural & Security AST Audit (`self_healing_step_check.js`)**:
   Before writing to disk, the proposal is piped into a standalone Node.js AST parser. It verifies syntax, ensures it resides inside a Cucumber hook, and rejects disallowed operations.
5. **Stage 5: Dry-Run Compilation & Resumption**:
   The snippet is appended to `custom_steps.ts`. The runner executes `npx cucumber-js --dry-run`. If TypeScript compiles with exit code 0, the runner saves `repair_diff.patch` and resumes live execution from the failed scenario forward.

---

### 1.4 Security & Structural AST Guardrails (`self_healing_step_check.js`)

To guarantee that an LLM cannot inject dangerous or non-standard code, the validator enforces 5 non-negotiable AST rules:

| Rule | Enforcement Mechanism | Purpose |
| :--- | :--- | :--- |
| **1. Hook Boundary** | AST checks top-level expression is `Given(...)`, `When(...)`, or `Then(...)`. | Prevents arbitrary code execution outside step bindings. |
| **2. Zero Top-Level Logic** | Rejects top-level variable declarations, loops, or function invocations. | Guarantees code only executes when Cucumber invokes the step. |
| **3. No Process Tampering** | Rejects `process.exit`, `child_process`, `eval()`, or `require('child_process')`. | Prevents process termination or arbitrary shell command execution. |
| **4. Strict Asynchrony** | Validates the handler function signature is `async function (this: TestWorld, ...)`. | Guarantees Playwright asynchronous promises resolve correctly. |
| **5. Strict Compilation** | Must pass `npx cucumber-js --dry-run` with zero TypeScript errors. | Prevents broken code from ever being committed to disk. |

---

### 1.5 Complete Sequence Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Runner as feature_self_healing_runner.py
    participant Cuc as Cucumber CLI (cucumber-js)
    participant LLM as LLM Provider (Azure/OpenAI)
    participant Gate as self_healing_step_check.js
    participant Custom as src/steps/custom_steps.ts

    Runner->>Cuc: Execute feature attempt
    Cuc-->>Runner: Exit 1 (Status: undefined on Step X)
    Runner->>Runner: classify_failure() -> "undefined_step"
    Runner->>LLM: propose_repair() (Check generic match)
    LLM-->>Runner: "INSUFFICIENT_EVIDENCE" (Genuinely novel)
    Runner->>LLM: propose_custom_step(Step X, Locators, POM)
    LLM-->>Runner: TypeScript step definition snippet
    Runner->>Gate: Pipe snippet for AST & Security Verification
    alt Gate Rejects Code (Syntax error / Security violation)
        Gate-->>Runner: Exit 1 + Error Details
        Runner->>Runner: Abort repair -> Log failure_analysis.md -> Stop
    else Gate Approves Code
        Gate-->>Runner: Exit 0 (Valid AST)
        Runner->>Custom: Append snippet to custom_steps.ts
        Runner->>Cuc: Validate via --dry-run
        alt Dry Run Fails
            Cuc-->>Runner: Compilation Error
            Runner->>Custom: Rollback snippet
            Runner->>Runner: Abort repair -> Operator Investigation Required
        else Dry Run Passes
            Cuc-->>Runner: Exit 0 (All steps matched)
            Runner->>Runner: Emit repair_diff.patch
            Runner->>Cuc: Resume live browser execution from Step X forward
        end
    end
```

---

## 3. Section 2: Forensic Analysis of Key/Value Data Inversion

### 2.1 The Phenomenon Observed

In both the `ContactFlow` (Restful Booker) and `LoginAndDashboard` / `AddEmployee` (OrangeHRM) runs, the following breakdown occurred:

1. The Gherkin feature file contained literal values inside parameter brackets:
   ```gherkin
   When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
   And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
   And I fill "<Sarah>" into "First Name" on "WebPhpPimAddEmployeePage"
   ```
2. The `Examples:` table defined the column headers identically to the row values:
   ```gherkin
   Examples:
     | Admin | admin123 | Sarah |
     | Admin | admin123 | Sarah |
   ```
3. The generated test data JSON files (`src/testdata/<Scenario>.json`) contained **empty string values**:
   ```json
   {
     "Admin": "",
     "admin123": "",
     "Sarah": ""
   }
   ```
4. At test runtime, Cucumber extracted `""` and typed empty text into the browser, causing authentication and form submission failures.

---

### 2.2 The 4-Stage Domino Effect Across the Pipeline

```mermaid
flowchart TD
    subgraph S2["Stage 2: Inspect"]
        A["Initial TSTC:<br>'When user enters Admin in username field'<br>'When user enters admin123 in password field'"]
    end

    subgraph S3["Stage 3: Assert (Enrichment)"]
        A --> B["generate_ts_tc_enriched.py using prompt:<br>LLM takes literal 'Admin' & sets as key:<br>[Page | fill | Control | data: Admin]"]
    end

    subgraph S4["Stage 4: Generate (Workflow & Gherkin)"]
        B --> C["workflow_from_tstc.py:<br>Registers data_key = 'Admin'"]
        C --> D["gherkin_from_workflow.py:<br>Emits step: fill &lt;Admin&gt;<br>Emits table: | Admin |"]
        C --> E["rawlog_data_extractor.py:<br>Searches raw log for field named 'Admin'.<br>Real HTML field is named 'username'!<br>Match fails -> writes '{ Admin: '' }'"]
    end

    subgraph S5["Runtime Execution"]
        D & E --> F["Cucumber testdata-loader-inline.ts:<br>Detects SPLIT mode.<br>Looks up key 'Admin' in JSON -> finds ''<br>Types empty string into browser!"]
    end
```

---

### 2.3 Why Empty Strings Were Emitted into Test Data

The failure occurred in `src/rawlog_data_extractor.py`:
1. When user interactions are recorded in Learn mode, the browser captures genuine HTML DOM attributes:
   `<input name="username" class="oxd-input">` &rarr; Recorded as: `{"username": "Admin"}`.
   `<input name="password" type="password">` &rarr; Recorded as: `{"password": "admin123"}`.
2. In Stage 4, `rawlog_data_extractor.py` receives the list of workflow keys to extract test data for:
   `workflow_keys = ["Admin", "admin123", "Sarah", "Jane", "Conor"]`.
3. The extractor runs `match_workflow_keys_to_rawlog()`:
   * It asks: *"Is there an input named `admin` in the raw log?"* &rarr; **No** (only `username`).
   * It asks: *"Is there an input named `admin123` in the raw log?"* &rarr; **No** (only `password`).
   * It asks: *"Is there an input named `sarah` in the raw log?"* &rarr; **No** (only `firstName`).
4. Because the key names (`Admin`, `Sarah`) did not match the HTML attribute names (`username`, `firstName`), the extractor concluded that no test data existed for these parameters.
5. Following its default fallback rule, it populated each key with an empty string: `""`.

---

### 2.4 Why Delayed Runtime Failures Masked the Root Cause

When Cucumber executed the test:
1. `When I fill "<Admin>" into "Username"` typed `""`. Playwright did not throw an error because typing an empty string into an `<input>` is a completely valid browser action!
2. `When I fill "<admin123>" into "Password"` typed `""`. This also reported **Passed**.
3. `When I click "Login"` clicked the button. This also reported **Passed**.
4. The failure only erupted **4 steps later**, when the test expected to be on the Dashboard and attempted to click `Logout`. Because the user was never authenticated, the browser remained on the Login page where no Logout button exists.
5. This created an apparent **locator failure**, masking the true root cause: **empty credential injection from the pipeline generator**.

---

## 4. Section 3: The 4-Layer Permanent Solution

To ensure that key/value data inversions are completely eliminated across all future scenarios and projects, we establish a **4-layer architectural guardrail**:

```
+------------------------------------------------------------------------------------+
|                                 4-LAYER DEFENSE IN DEPTH                           |
|                                                                                    |
|  Layer 1: Prompt Contract (prompts/ts_tc_enriched_prompt.jinja)                    |
|           -> Forbids literal values as keys; mandates semantic variable names.     |
|                                                                                    |
|  Layer 2: Generator Normalization (src/workflow_from_tstc.py)                      |
|           -> Automatically sanitizes data keys matching literal patterns.          |
|                                                                                    |
|  Layer 3: Value-Based Fallback Matching (src/rawlog_data_extractor.py)             |
|           -> If key match fails, matches against recorded input values.            |
|                                                                                    |
|  Layer 4: Runtime Gherkin Inline Priority (engine/core/testdata-loader-inline.ts) |
|           -> If JSON value is empty but Examples table cell has data, use table.   |
+------------------------------------------------------------------------------------+
```

---

### 3.1 Layer 1: Prompt Contract in `prompts/ts_tc_enriched_prompt.jinja`

In Stage 3, we add a strict, binding directive to the system prompt governing how the LLM generates bracket notations:

```jinja
### CRITICAL RULE FOR DATA KEYS (| data: <key>):
When annotating a fill, type, or select action with [Page | action | Control | data: <key>]:
1. NEVER use the literal test value as the data key name!
   - WRONG: [WebPhpLoginPage | fill | Username | data: Admin]
   - WRONG: [WebPhpLoginPage | fill | Password | data: admin123]
   - WRONG: [PimPage | fill | FirstName | data: Sarah]
   - WRONG: [ContactPage | fill | Email | data: john.doe@example.com]

2. ALWAYS use a semantic, lowercase snake_case variable name representing the field purpose:
   - CORRECT: [WebPhpLoginPage | fill | Username | data: username]
   - CORRECT: [WebPhpLoginPage | fill | Password | data: password]
   - CORRECT: [PimPage | fill | FirstName | data: first_name]
   - CORRECT: [ContactPage | fill | Email | data: email]
   - CORRECT: [ContactPage | fill | Phone | data: phone_number]

3. The data key MUST match the conceptual field name, NOT the test input value.
```

**Outcome**: The LLM will consistently emit `data: username` and `data: password`. The Gherkin feature file will be authored cleanly as:
```gherkin
When I fill "<username>" into "Username" on "WebPhpLoginPage"
And I fill "<password>" into "Password" on "WebPhpLoginPage"

Examples:
  | username | password |
  | Admin    | admin123 |
```

---

### 3.2 Layer 2: Resilient Value Fallback in `src/rawlog_data_extractor.py`

In Stage 4, `rawlog_data_extractor.py` must not default to an empty string `""` when key-name matching fails. We upgrade `match_workflow_keys_to_rawlog()` to implement a **2-pass matching algorithm**:

```python
def match_workflow_keys_to_rawlog(workflow_keys: List[str], raw_log_data: Dict[str, str]) -> Dict[str, str]:
    matched = {}
    
    # PASS 1: Standard Key-to-Key matching (e.g., 'username' matches 'txt_username')
    # ... existing normalization logic ...

    # PASS 2: Value-Based Fallback Matching (Anti-Inversion Guard)
    for key in workflow_keys:
        if key not in matched or not matched[key]:
            # Check if the key itself matches a recorded value in the raw log
            # Example: workflow key is "Admin", and raw log recorded value "Admin" for field "username"
            for raw_field, raw_value in raw_log_data.items():
                if raw_value and str(raw_value).strip().lower() == key.strip().lower():
                    print(f"[rawlog_data_extractor] Anti-Inversion Match: Workflow key '{key}' matches recorded value for '{raw_field}'. Using '{raw_value}'.")
                    matched[key] = raw_value
                    break

            # If still unmatched, but the key is a known literal string (e.g., "Admin", "admin123")
            if (key not in matched or not matched[key]) and not key.startswith("value_"):
                # Use the key literal as the fallback value rather than emitting an empty string!
                matched[key] = key

    return matched
```

**Outcome**: Even if an LLM in Stage 3 slips up and emits `data: Admin`, `rawlog_data_extractor.py` will catch it during Pass 2 and populate:
```json
{
  "Admin": "Admin",
  "admin123": "admin123"
}
```
**Empty string generation is permanently eliminated.**

---

### 3.3 Layer 3: Semantic Normalization in `workflow_from_tstc.py` & `gherkin_from_workflow.py`

When `workflow_from_tstc.py` parses step notations:
* If it encounters `[WebPhpLoginPage | fill | Username | data: Admin]`:
* It inspects the target control (`Username`). If the data key (`Admin`) is a value-like string rather than a variable name, it normalizes the workflow data key to the control's canonical name: `username`.

**Outcome**: Gherkin scenario outlines and Examples table headers will consistently read `| username | password | first_name |` instead of displaying raw data strings in column headers.

---

### 3.4 Layer 4: Runtime Defense in `testdata-loader-inline.ts`

In the TypeScript runtime loader (`engine/core/testdata-loader-inline.ts`):
* When Cucumber executes an Example row:
  If the external JSON dataset returns an empty string `""` for a key, but the Gherkin Examples table cell itself contains a non-empty value (e.g., `Admin`), **the loader prioritizes the table's inline value over the empty JSON file**.

```typescript
// Fallback: If JSON loaded value is empty string, use the Gherkin Example table value directly
if ((!resolvedValue || resolvedValue === '""') && exampleValue && exampleValue !== '""') {
  resolvedValue = exampleValue;
}
```

**Outcome**: Total fault tolerance. Even if a bad JSON file exists on disk, the live browser execution will never receive an empty string when valid data is visible in the feature table.

---

## 5. Section 4: Verification & Validation Roadmap

Once you review and approve this specification, we will execute the implementation according to the following phased roadmap:

| Step | Action | Files Affected | Validation Criteria |
| :---: | :--- | :--- | :--- |
| **1** | Update Stage 3 Prompt Template | `prompts/ts_tc_enriched_prompt.jinja` | Prompt explicitly mandates semantic lowercase variable keys. |
| **2** | Add 2-Pass Value Fallback Matcher | `src/rawlog_data_extractor.py` | Unit tests verify that `workflow_keys = ["Admin"]` extracts `"Admin"` instead of `""`. |
| **3** | Add Runtime Table Value Priority | `engine/core/testdata-loader-inline.ts` | Cucumber test loads non-empty value even if JSON contains `""`. |
| **4** | Regression Suite Run | `qe_enhancements_bundle/tests/test_*.py` | All 17 existing unit tests pass with zero regressions. |
| **5** | End-to-End Live Re-run | `orangehrm_app` (`AddEmployee`) | Scenarios execute in live Firefox with proper credentials and full form completion. |

---

*This concludes the architectural specification. Please review and provide feedback or approval before we proceed with implementation.*
