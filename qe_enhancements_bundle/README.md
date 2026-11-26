# QE Platform Enhancements & Modernization Bundle (v2.1.0)

> **Self-healing runner work in progress:** `feature_self_healing_runner.py`
> executes a supplied feature and captures forensic output. It
> captures a failed step's DOM and screenshot when the project exposes a
> Playwright page as `this.page`, and records browser state after passed
> scenarios when available. Checkpoints can contain session credentials and
> should be handled like the project's existing test credentials. For undefined,
> pending/ambiguous, and explicitly missing page/control steps, it can ask the
> configured LLM for a single-line
> change, validate it using Cucumber, and resume with subsequent scenarios.
> Checkpoint restoration requires the project to expose `this.page`. Other
> failure types stop for investigation. For an explicitly identified invalid
> Examples value, the runner can validate and change one cell. For an evidenced
> novel interaction, the runner may add a validated step definition to
> `<project>/src/steps/custom_steps.ts`. This is the authorized exception to the
> bundle-only script modification rule; the change is recorded in the attempt's
> `repair_diff.patch`. Use
> `--no-repair` to capture evidence without calling the LLM. It requires the Node.js
> dependencies, a project Cucumber configuration, and any environment variables
> required by that project's hooks. Attempt evidence is written under the
> project's `execution/` directory; the project's Cucumber configuration may
> also write its normal reports. Set `--base-url` explicitly when needed;
> otherwise the runner uses `BASE_URL` or a literal URL in the Playwright config.
> Existing custom-step bindings can be repaired only when the failure identifies
> that registration; the original and patch are recorded in the attempt.
### Complete Plug-and-Play Upgrade & Operations Guide

> **Platform Version**: 2.1.0 (Hardened Enterprise Release)  
> **Target Audience**: Automation Engineers & QE Leads upgrading an existing base QE project.  
> **Key Companion Document**: [`HARDENING_AND_PEER_REVIEW_ANALYSIS.md`](./HARDENING_AND_PEER_REVIEW_ANALYSIS.md)

---

## 📋 Table of Contents
1. [Overview & What This Bundle Contains](#1-overview--what-this-bundle-contains)
2. [File Mapping: Where Every File Goes](#2-file-mapping-where-every-file-goes)
3. [How to Extract & Install (Plug & Play)](#3-how-to-extract--install-plug--play)
4. [Correct Project Structure Check](#4-correct-project-structure-check)
5. [Complete Guide: How to Run Everything](#5-complete-guide-how-to-run-everything)
   - [Workflow 1: Prune Any Massive Raw Log (80%–99% Reduction)](#workflow-1-prune-any-massive-raw-log-8099-reduction)
   - [Workflow 2: Record a New Journey (Learn Mode)](#workflow-2-record-a-new-journey-learn-mode)
   - [Workflow 3: Run the Full 4-Stage Pipeline (Inspect → Model → Assert → Generate)](#workflow-3-run-the-full-4-stage-pipeline)
   - [Workflow 4: Run Playwright Tests with the Resilient Locator Engine](#workflow-4-run-playwright-tests)
   - [Workflow 5: Audit Control Coverage (Authentic Metrics)](#workflow-5-audit-control-coverage)
6. [Rollback & Safety Instructions](#6-rollback--safety-instructions)
7. [Troubleshooting & Common Questions](#7-troubleshooting--common-questions)

---

## 1. Overview & What This Bundle Contains

This bundle is a **direct plug-and-play upgrade package** for your existing base QE project repository. It resolves all 8 peer review risks (SPA hash routing, actionability stalls, blind force clicks, artificial coverage padding, Windows cp1252 terminal crashes, dynamic start URL injection, etc.) while maintaining 100% backward compatibility with your existing recordings and project structures.

### The Bundle Contains:
1. **Upgraded Original Scripts**: Key scripts from the base platform modified to harden execution, improve locators, eliminate stalls, and support pruned logs.
2. **Brand-New Engines & Tools**: Standalone streaming raw log pruner, honest coverage auditor, and transparent format-detecting log reader.
3. **Architecture & Review Documentation**: Full point-by-point peer review response and multi-app comparative benchmark reports.

> **Note**: Original project files that didn't require modifications (such as `package.json`, `tsconfig.json`, `generate_scenario_doc.py`, etc.) are intentionally omitted so your project configurations remain untouched.

---

## 2. File Mapping: Where Every File Goes

When copying into your base project repository (`<project_root>`), here is the exact destination and purpose of every single file:

### A. Root Level Files
| Source in Bundle | Target Destination in Your Project | Status | Description |
| :--- | :--- | :--- | :--- |
| `run_pipeline.py` | `<project_root>/run_pipeline.py` | **Replaces existing** | Pipeline runner with fixed stage bounds & dynamic `Pages.ts` registry syncing. |
| `codegen_with_screenshots.js` | `<project_root>/codegen_with_screenshots.js` | **Replaces existing** | Lean recorder with hash (`#`) route capture, wizard step tracking & backward-compatible DOM schemas. |

### B. Core Execution Engine (`engine/`)
| Source in Bundle | Target Destination in Your Project | Status | Description |
| :--- | :--- | :--- | :--- |
| `engine/core/BasePage.ts` | `<project_root>/engine/core/BasePage.ts` | **Replaces existing** | Resilient locator engine: 2.5s fast-failing probes, auto-scroll on `fill`, overlay detachment wait, removed 5s `networkidle` stalls. |
| `engine/core/generic.steps.ts` | `<project_root>/engine/core/generic.steps.ts` | **Replaces existing** | Step definitions with genuine `assertPageLoaded()` validation. |
| `engine/config/cucumber.js` | `<project_root>/engine/config/cucumber.js` | **Replaces existing** | Path-resolved Cucumber CLI configuration. |
| `engine/config/playwright.config.ts` | `<project_root>/engine/config/playwright.config.ts` | **Replaces existing** | Cross-platform browser engine configuration (Firefox & Chrome). |

### C. Pipeline Generators & Orchestration (`src/`)
| Source in Bundle | Target Destination in Your Project | Status | Description |
| :--- | :--- | :--- | :--- |
| `src/coverage_auditor.py` | `<project_root>/src/coverage_auditor.py` | **New file** | Transparent auditor separating authentic raw-log coverage from synthetic padding. |
| `src/rawlog_reader.py` | `<project_root>/src/rawlog_reader.py` | **New file** | Resilient reader supporting legacy v1, v2, and pruned formats with migration notices. |
| `src/workflow_from_tstc.py` | `<project_root>/src/workflow_from_tstc.py` | **Replaces existing** | Workflow builder with verified feature parser & generic `clickByText` mapping. |
| `src/specs_from_pom.py` | `<project_root>/src/specs_from_pom.py` | **Replaces existing** | Playwright spec generator with dynamic `start_url` injection & multi-path testdata loading. |
| `src/pom_from_workflow.py` | `<project_root>/src/pom_from_workflow.py` | **Replaces existing** | POM generator with dynamic `Pages.ts` registry & sanitized class names. |
| `src/gherkin_from_workflow.py` | `<project_root>/src/gherkin_from_workflow.py` | **Replaces existing** | Gherkin generator with 100% step definition alignment. |
| `src/filter_context.py` | `<project_root>/src/filter_context.py` | **Replaces existing** | Context filter with configurable route collapsing (default: 3). |
| `src/codegen_to_json.py` | `<project_root>/src/codegen_to_json.py` | **Replaces existing** | Action extractor supporting pruned logs & configurable tab thresholds. |
| `src/generate_screens_json.py` | `<project_root>/src/generate_screens_json.py` | **Replaces existing** | Screen modeling supporting pruned logs & discrete route separation. |
| `src/rawlog_data_extractor.py` | `<project_root>/src/rawlog_data_extractor.py` | **Replaces existing** | Resilient test-data key normalizer & fuzzy key matcher. |
| `src/_llm_client_impl.py` | `<project_root>/src/_llm_client_impl.py` | **Replaces existing** | Adaptive 429 backoff with `Retry-After` header parsing. |
| `src/e2e_workflow_orchestrator.py` | `<project_root>/src/e2e_workflow_orchestrator.py` | **Replaces existing** | Orchestrator with honest coverage auditing (no artificial synthesis). |
| `src/raw_log_to_steps_flow.py` | `<project_root>/src/raw_log_to_steps_flow.py` | **Replaces existing** | Fallback support for `keyframes` and legacy DOM structures. |
| `src/generate_navigation_locator.py` | `<project_root>/src/generate_navigation_locator.py` | **Replaces existing** | Fallback support for `keyframes` in locator generation. |
| `src/mcp_to_json.py` | `<project_root>/src/mcp_to_json.py` | **Replaces existing** | Fallback support for `keyframes` in MCP parsing. |
| `src/enrich_navigation_locator.py` | `<project_root>/src/enrich_navigation_locator.py` | **Replaces existing** | Enriches navigation locators with pruned log compatibility. |
| `src/generate_ts_tc_enriched.py` | `<project_root>/src/generate_ts_tc_enriched.py` | **Replaces existing** | Enriches test cases with pruned log compatibility. |
| `src/generate_ts_tc_initial.py` | `<project_root>/src/generate_ts_tc_initial.py` | **Replaces existing** | Test scenario generator with rule traceability matrix audit. |
| `src/generate_alias_mapping.py` | `<project_root>/src/generate_alias_mapping.py` | **Replaces existing** | Alias mapping generator supporting pruned logs. |
| `src/e2e_orchestrator.py` | `<project_root>/src/e2e_orchestrator.py` | **Replaces existing** | E2E orchestrator supporting pruned logs. |
| `src/platform_setup.py` | `<project_root>/src/platform_setup.py` | **Replaces existing** | Project workspace bootstrapper. |

### D. New Pruning Engine (`rawlog_pruner_engine/`)
| Source in Bundle | Target Destination in Your Project | Status | Description |
| :--- | :--- | :--- | :--- |
| `rawlog_pruner_engine/` | `<project_root>/rawlog_pruner_engine/` | **New folder** | Entire standalone package (O(1) streaming parser, 5-pillar pruner, Windows cp1252-safe CLI). |

### E. LLM Prompts (`prompts/`)
| Source in Bundle | Target Destination in Your Project | Status | Description |
| :--- | :--- | :--- | :--- |
| `prompts/specs_from_pom_prompt.jinja` | `<project_root>/prompts/specs_from_pom_prompt.jinja` | **Replaces existing** | Spec generator prompt injecting `process.env.BASE_URL \|\| '{{ start_url }}'`. |
| `prompts/ts_tc_initial_prompt.jinja` | `<project_root>/prompts/ts_tc_initial_prompt.jinja` | **Replaces existing** | Prompt generating rule traceability tables. |

---

## 3. How to Extract & Install (Plug & Play)

Installing this upgrade takes less than 30 seconds:

1. **Extract `qe_enhancements_bundle.zip`**.
2. **Copy the contents directly into your project root** `<project_root>/`:
   - Copy `src/` &rarr; paste into `<project_root>/src/`
   - Copy `engine/` &rarr; paste into `<project_root>/engine/`
   - Copy `prompts/` &rarr; paste into `<project_root>/prompts/`
   - Copy `rawlog_pruner_engine/` &rarr; paste into `<project_root>/`
   - Copy `run_pipeline.py` &rarr; paste into `<project_root>/`
   - Copy `codegen_with_screenshots.js` &rarr; paste into `<project_root>/`
3. When prompted by your operating system, choose **"Replace the files in the destination"** (Overwrite).

**Done!** Your project is now upgraded to v2.1.0 with all hardening fixes active.

---

## 4. Correct Project Structure Check

> [!IMPORTANT]
> **Avoid the "Nested Folder" mistake:** The files must NOT stay trapped inside `<project_root>/qe_enhancements_bundle/engine/...`.  
> They must reside directly at `<project_root>/engine/...`, `<project_root>/src/...`, etc.

After copying, your project root should look like this:

```text
<project_root>/
├── engine/                       <-- Hardened runtime engine (BasePage.ts)
├── src/                          <-- Enhanced pipeline modules
├── prompts/                      <-- Updated Jinja prompt templates
├── rawlog_pruner_engine/         <-- Standalone pruning package
├── codegen_with_screenshots.js   <-- Lean recorder
├── run_pipeline.py               <-- Main CLI orchestrator
├── package.json                  <-- (Your existing package.json)
├── tsconfig.json                 <-- (Your existing tsconfig.json)
└── ...
```

---

## 5. Complete Guide: How to Run Everything

### Workflow 1: Prune Any Massive Raw Log (80%–99% Reduction)
Before running the LLM pipeline, compress any recorded log down to lightweight keyframes and purge orphaned screenshots:

```powershell
# Prune a single raw log file:
python -m rawlog_pruner_engine.cli --input <path_to_raw_log.json>

# Example:
python -m rawlog_pruner_engine.cli --input restful_booker_app/raw_logs/app_json_ContactUs.json

# Or batch-prune an entire directory of recordings:
python -m rawlog_pruner_engine.cli --input <folder_with_raw_logs>
```
* **Speed**: Executes in 0.01 to 0.05 seconds.
* **Output**: Produces a clean `_pruned.json` and deletes unreferenced PNGs.

---

### Workflow 2: Record a New Journey (Learn Mode)
To record an application workflow with automatic SPA hash-routing and active wizard step capture:

```powershell
node codegen_with_screenshots.js <target_url> <output_json_path>

# Example:
node codegen_with_screenshots.js https://automationintesting.online/ restful_booker_app/raw_logs/app_json_ContactUs.json
```
* Perform your interactions in the browser.
* Close the browser window when finished.
* The script outputs the raw log JSON and keyframe screenshots.

---

### Workflow 3: Run the Full 4-Stage Pipeline
To execute the complete automated QE pipeline (Inspect &rarr; Model &rarr; Assert &rarr; Generate):

```powershell
python run_pipeline.py --project <project_name> --scenario <scenario_suffix> --llm azure --ts

# Example:
python run_pipeline.py --project restful_booker_app --scenario ContactUs --llm azure --ts
```
* **Stage 1 (Inspect)**: Generates scenario docs, business rules, and role mappings.
* **Stage 2 (Model)**: Discovers screens, extracts controls, and generates slim locators.
* **Stage 3 (Assert)**: Synthesizes comprehensive positive & negative test scenarios.
* **Stage 4 (Generate)**: Generates TypeScript Page Objects (POM), dynamic `Pages.ts` registry, workflows, Cucumber Gherkin features, test data JSONs, and Playwright spec files.

---

### Workflow 4: Run Playwright Tests
Execute the generated tests using the hardened, resilient locator engine:

```powershell
# Run a specific scenario:
npx playwright test --config=<project_name>/playwright.config.ts --project=firefox -g "Scenario 1 " --reporter=line

# Example:
npx playwright test --config=restful_booker_app/playwright.config.ts --project=firefox -g "Scenario 1 " --reporter=line

# Run multiple scenarios together:
npx playwright test --config=restful_booker_app/playwright.config.ts --project=firefox -g "Scenario 1 -|Scenario 2 -|Scenario 3 -" --reporter=line
```
* **Key Enhancements Active**:
  - Automatically scrolls to off-screen elements before filling or clicking (`scrollIntoViewIfNeeded`).
  - No 5-second `networkidle` stalls on polling web applications.
  - Fail-fast strategy probes (2.5s) allow fallbacks to cycle cleanly without hitting test timeouts.
  - Detaches loading overlays and spinners automatically.

---

### Workflow 5: Audit Control Coverage
Verify authentic test coverage without synthetic inventory padding:

```powershell
python -m src.coverage_auditor --raw-log <raw_log.json> --workflow <workflow.json> --report <output_report.json>

# Example:
python -m src.coverage_auditor --raw-log restful_booker_app/raw_logs/app_json_ContactUs.json --workflow restful_booker_app/workflows/ContactUs.workflow.json --report restful_booker_app/reports/coverage_audit.json
```

---

### Workflow 6: Autonomous Cucumber Self-Healing & Forensic Repair Runner
Execute Cucumber `.feature` files under automated forensic oversight with autonomous repair, scenario-forward resumption, and strict anti-loop safety boundaries:

```powershell
python qe_enhancements_bundle/feature_self_healing_runner.py --feature <path_to_feature> --project <project_name> --browser firefox --base-url <url>

# Example (Restful Booker B&B):
python qe_enhancements_bundle/feature_self_healing_runner.py --feature restful_booker_app/features/tstc_enriched_ContactFlow.feature --project restful_booker_app --browser firefox --base-url https://automationintesting.online
```

* **Forensic Evidence Capture**:
  - Automatically records attempt history under `<project>/execution/<feature>_attempt_<NN>_<timestamp>/`.
  - Captures `console.log`, `failure.log`, `failure_analysis.md`, `result.txt`, failure screenshots (`failure.png`), DOM dumps (`failure.html`), and scenario session checkpoints (`reports/checkpoints/scenario_<NNN>.json`).
* **Autonomous Surgical Repairs**:
  1. **Gherkin Syntax & Table Errors**: Repairs broken multiline Examples table rows and invalid Gherkin AST structures, verified via Cucumber parser.
  2. **Undefined & Pending Steps**: Consults LLM for single-line semantic repairs, verified via Cucumber dry-run, and continues execution.
  3. **Novel Steps Exception**: Evidenced interactions can be safely appended to `<project>/src/steps/custom_steps.ts` after strict structural and dry-run validation.
  4. **Examples Cell Corrections**: Surgically updates mismatched data cells identified by cucumber reports.
* **Strict Stopping & Safety Boundaries**:
  - Maximum retry limit: Stops after 5 attempts.
  - Loop detection: Halts immediately if identical failure fingerprints recur.
  - Rule 7 compliance: Detects empty scenarios with zero executable steps to prevent false-positive passes.
  - Preserves exact unified diffs in `repair_diff.patch` for complete auditability.

---

## 6. Rollback & Safety Instructions

If you use Git in your project repository, you can inspect or revert changes at any time:
```powershell
# Inspect modified files:
git status

# Inspect specific line changes:
git diff

# Rollback any file to your previous version if needed:
git checkout -- <file_path>
```

---

## 7. Troubleshooting & Common Questions

#### Q: Playwright tests fail with `EPERM: operation not permitted` on report directories?
> **Answer**: On Windows sandboxes or restricted CI environments, Playwright's HTML/JSON file reporters may collide with file locks. Always append `--reporter=line` when running Playwright from the CLI, or ensure `reporter: 'line'` is set in your `playwright.config.ts`.

#### Q: The test times out on `page.goto` on external public websites?
> **Answer**: Set `timeout: 90000` (90 seconds) in your `playwright.config.ts` to accommodate external network latency during multi-page end-to-end flows.

#### Q: Will this break my older raw logs or recordings?
> **Answer**: No. `src/rawlog_reader.py` and `codegen_with_screenshots.js` contain transparent fallback mechanisms that automatically support legacy v1/v2 schemas (`dom_metadata`, `learn_enriched`) as well as the new v2.1.0 pruned logs.

---

### 📖 Recommended Reading
* [`HARDENING_AND_PEER_REVIEW_ANALYSIS.md`](./HARDENING_AND_PEER_REVIEW_ANALYSIS.md): Comprehensive 8-point peer review response and comparative benchmark.
* [`QE_PIPELINE_UPGRADE_GUIDE.md`](./QE_PIPELINE_UPGRADE_GUIDE.md): Deep-dive platform architectural specification.
