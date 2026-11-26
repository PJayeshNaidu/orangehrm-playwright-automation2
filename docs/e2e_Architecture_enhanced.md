# Enhanced E2E Architecture: QE Scripts Generator Platform

This document describes the **current, fully enhanced architecture** of the QE Scripts Generator platform and how the six modes and programs work together:

- **Modes** (user‑facing): Learn → Inspect → Model → Assert → Generate → Evolve
- **Programs** (CLI modules and helpers): Python modules under `src/` and the Playwright recorder `codegen_with_screenshots.js`.

It is meant to be the _one place_ where you can see:
- Which **programs** run in each **mode**
- What each program **consumes** and **produces**
- How global vs scenario‑level artifacts evolve over time

For a detailed description of each program, see the individual `README_<program>.md` files linked from the mode READMEs and listed in section 5.
## Quick Index

- **Mode guides**
  - [Learn](README_Learn.md)
  - [Inspect](README_Inspect.md)
  - [Model](README_Model.md)
  - [Assert](README_Assert.md)
  - [Generate](README_Generate.md)
  - [Evolve](README_Evolve.md)

- **Recorder / helpers**
  - [codegen_with_screenshots.js](README_codegen_with_screenshots.md)
  - [generate_screens_ocr](README_generate_screens_ocr.md)

- **Key Model programs**
  - [generate_alias_mapping](README_generate_alias_mapping.md)
  - [codegen_to_json](README_codegen_to_json.md)
  - [generate_screens_json](README_generate_screens_json.md)
  - [enrich_navigation_locator](README_enrich_navigation_locator.md)
  - [enrich_app_flow](README_enrich_app_flow.md)
  - [generate_component_registry](README_generate_component_registry.md)
  - [filter_context](README_filter_context.md)

- **Key Assert programs**
  - [generate_ts_tc_initial](README_generate_ts_tc_initial.md)
  - [generate_ts_tc_enriched](README_generate_ts_tc_enriched.md)
  - [mcp_to_json](README_mcp_to_json.md)

- **Key Generate programs**
  - [generate_ui_components](README_generate_ui_components.md)
  - [generate_utils](README_generate_utils.md)
  - [gherkin_from_tstc](README_gherkin_from_tstc.md)
  - [stepdefs_from_gherkin](README_stepdefs_from_gherkin.md)
  - [pom_generator](README_pom_generator.md)
  - [reuse_index](README_reuse_index.md)
  - [reuse_rewriter](README_reuse_rewriter.md)
  - [pw_spec_from_gherkin](README_pw_spec_from_gherkin.md)
  - [cucumber_config_from_registry](README_cucumber_config_from_registry.md)

- **Key Evolve programs**
  - [merge_roles](README_merge_roles.md)
  - [merge_business_rules](README_merge_business_rules.md)
  - [merge_locators](README_merge_locators.md)

---


---

## 1. High‑Level Data Flow (Summary)

At a high level, the platform flows like this:

1. **Learn** – Capture real user journeys as Playwright JSON + screenshots (+ optional OCR).
2. **Inspect** – Turn textual scenario notes into functional docs (scenario doc, business rules, roles, app flow).
3. **Model** – Convert raw logs + flows into a navigation model, enriched app flow, global screens catalog, and a reusable component registry. Emit a per‑scenario slim locator.
4. **Assert** – Generate and iteratively enrich TS/TC (test scenarios/test cases), use MCP to harden locators, and recompute the slim locator.
5. **Generate** – Produce runnable automation: Gherkin features, stepdefs, POMs, Playwright specs, reusable libraries, test data, and configs.
6. **Evolve** – Merge scenario‑level roles, business rules, and locators into global knowledge.

Global artifacts (shared across scenarios) live under `<project>/global` and `<project>/locators`; per‑scenario artifacts live under `functional/`, `tstc/`, and per‑scenario test_data files under `data/`.

---

## 2. Mode‑by‑Mode Architecture (Current Implementation)

### 2.1 Learn – Capture JSON + Screenshots (+ OCR)

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Learn ...`
- Underlying recorder: `node codegen_with_screenshots.js`
- Optional OCR helper: `python -m src.generate_screens_ocr`

**Key responsibilities**
- Run a real Playwright browser session and record:
  - A **unified JSON log** of events and enriched DOM metadata.
  - A folder of **screenshots** aligned to those events.
- Optionally run OCR over recorded screenshots to create OCR summaries.

**Main artifacts**
- Input:
  - `<project>/` (project root created via `src.platform_setup`).
- Output:
  - `raw_logs/app_json_<suffix>.json` – enriched JSON event log.
  - `raw_logs/app_json_<suffix>_screens/` – screenshots per step.
  - `raw_logs/screens_ocr_<suffix>.json` – OCR summaries (optional).

Downstream modes (Model/Assert/Generate/Evolve) treat these as the single source of truth for **what users actually did**.

### 2.2 Inspect – Functional Understanding

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Inspect ...`

**Programs executed**
- `src.generate_scenario_doc`
- `src.generate_business_rules`
- `src.generate_roles`
- `src.generate_app_flow`

**Key responsibilities**
- Turn `functional/scenarios/scenario_<suffix>.txt` plus optional embeddings/analysis into:
  - A normalized scenario doc (`scenario_doc_<suffix>.md`).
  - A structured business rules file.
  - A roles file capturing actors and permissions.
  - An initial app flow diagram in Mermaid‑backed markdown.

**Main artifacts**
- Inputs:
  - `functional/scenarios/scenario_<suffix>.txt`
  - Optional: `functional/functional_doc_embeddings.lance`, `functional/functional_doc_analysis.json`.
- Outputs:
  - `functional/scenarios/scenario_doc_<suffix>.md`
  - `functional/business_rules/business_rules_<suffix>.md`
  - `functional/roles/roles_<suffix>.md`
  - `functional/app_flows/app_flow_<suffix>.md`

Inspect separates **what the system should do** from **how the UI looks**.

### 2.3 Model – Navigation, Screens, and Context

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Model ...`

**Programs executed**
- `src.generate_alias_mapping`
- `src.codegen_to_json`
- `src.generate_screens_json`
- `src.enrich_navigation_locator`
- `src.enrich_app_flow`
- `src.generate_component_registry`
- `src.filter_context`

**Key responsibilities**
- Build and incrementally merge a **global navigation locator** from Learn logs.
- Consolidate OCR information into a global `screens.json` catalog.
- Enrich the navigation locator with OCR and semantic hints.
- Enrich the app flow with page/control links.
- Create/merge a reusable component registry for UI components.
- Compute a per‑scenario slim locator that focuses only on controls relevant to this scenario.

**Main artifacts**
- Inputs:
  - `raw_logs/app_json_<suffix>.json` or `app_json_<suffix>.js`.
  - `functional/app_flows/app_flow_<suffix>.md`.
  - `raw_logs/screens_ocr_*.json` (optional but recommended).
- Outputs:
  - `config/alias_mapping.json`.
  - `global/navigation_locator.json` (merged/enriched navigation model).
  - `global/screens.json` (screens catalog from OCR).
  - `functional/app_flows/app_flow_enriched_<suffix>.md`.
  - `global/reusable_components.json` (component registry).
  - `locators/slim_locator_<suffix>.json` (scenario‑focused view).

### 2.4 Assert – TS/TC + MCP‑Enriched Locators

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Assert ...`

**Programs executed**
- `src.generate_ts_tc_initial`
- `src.generate_ts_tc_enriched` (first pass, unfiltered)
- `src.mcp_to_json`
- `src.filter_context` (refresh slim locator)
- `src.generate_ts_tc_enriched` (second pass, final)

**Key responsibilities**
- Turn functional docs + navigation model into human‑reviewable TS/TC.
- Use enriched locator and MCP feedback to harden selectors and expectations.
- Recompute slim locator after MCP enrichment.

**Main artifacts**
- Inputs:
  - Inspect outputs: scenario_doc, scenario text, app flow/enriched flow, business rules, roles.
  - Model outputs: `global/navigation_locator.json`, `global/reusable_components.json`, `locators/slim_locator_<suffix>.json`.
- Outputs:
  - `tstc/testc_initial_<suffix>.md`.
  - `tstc/tstc_enriched_<suffix>.md` (final).
  - Updated `global/navigation_locator.json` and refreshed `locators/slim_locator_<suffix>.json`.

### 2.5 Generate – Automation Assets

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Generate ...`

**Programs executed**
- `src.generate_ui_components`
- `src.generate_utils`
- `src.gherkin_from_tstc`
- `src.stepdefs_from_gherkin`
- `src.pom_generator`
- `src.reuse_index`
- `src.reuse_rewriter`
- `src.pw_spec_from_gherkin`
- `src.generate_component_registry` (refresh registry after generation)
- `src.cucumber_config_from_registry`

**Key responsibilities**
- Turn enriched TS/TC + slim locator into:
  - Gherkin features.
  - Executable Cucumber stepdefs.
  - Page Object Models (POMs).
  - Playwright specs.
  - Reuse libraries (UI components, utils).
  - Test data fixtures and execution configs.

**Main artifacts**
- Inputs:
  - `tstc/tstc_enriched_<suffix>.md`.
  - `locators/slim_locator_<suffix>.json`.
  - `global/reusable_components.json`.
- Outputs:
  - `features/tstc_enriched_<suffix>.feature`.
  - `steps/steps.generated.[js|ts]` + support files.
  - `pages/**` (POMs) + page indexes.
  - `tests/*.spec.[js|ts]`.
  - `ui_components/**`, `utils/**`.
  - `data/test_data_<suffix>.json` (per‑scenario) and merged `test_data` where applicable.
  - Updated `global/reusable_components.json` (registry refresh).
  - `tests/cucumber.js`, `tests/playwright.config.[js|ts]`.

### 2.6 Evolve – Merge into Global Knowledge

**Entry point**
- Orchestrator: `python -m src.e2e_orchestrator --mode Evolve ...`

**Programs executed**
- `src.merge_roles`
- `src.merge_business_rules`
- `src.merge_locators`

**Key responsibilities**
- Merge per‑scenario functional artifacts into global, cross‑scenario assets.

**Main artifacts**
- Inputs:
  - `functional/roles/roles_<suffix>.md`.
  - `functional/business_rules/business_rules_<suffix>.md`.
  - `locators/navigation_locator_<suffix>.json`.
- Outputs:
  - `global/roles_Global.md`.
  - `global/business_rules_Global.md`.
  - `locators/navigation_locator.json` (global, merged).
  - `global/merge_summary_<suffix>.md` (per‑scenario merge report).

---

## 3. Global vs Scenario‑Level Artifacts

**Scenario‑level (per suffix):**
- `functional/scenarios/scenario_<suffix>.txt` / `scenario_doc_<suffix>.md`
- `functional/business_rules/business_rules_<suffix>.md`
- `functional/roles/roles_<suffix>.md`
- `functional/app_flows/app_flow_<suffix>.md` / `app_flow_enriched_<suffix>.md`
- `raw_logs/app_json_<suffix>.json`, `app_json_<suffix>_screens/`, `screens_ocr_<suffix>.json`
- `locators/slim_locator_<suffix>.json`
- `tstc/testc_initial_<suffix>.md`, `tstc/tstc_enriched_<suffix>.md`
- `data/test_data_<suffix>.json`

**Global (cross‑scenario):**
- `config/alias_mapping.json`
- `global/navigation_locator.json`
- `global/screens.json`
- `global/reusable_components.json`
- `global/roles_Global.md`, `global/business_rules_Global.md`
- `global/merge_summary_<suffix>.md` (per‑scenario log of merges)

---

## 4. Program‑Level Documentation

Each major program used by the orchestrator modes has its own README for detailed behavior, inputs/outputs, and examples. See:

- `docs/README_Learn.md` – overview of Learn mode and its programs.
- `docs/README_Inspect.md` – overview of Inspect mode and its programs.
- `docs/README_Model.md` – overview of Model mode and its programs.
- `docs/README_Assert.md` – overview of Assert mode and its programs.
- `docs/README_Generate.md` – overview of Generate mode and its programs.
- `docs/README_Evolve.md` – overview of Evolve mode and its programs.

Program‑specific files follow the convention `docs/README_<program>.md` (for example `README_generate_scenario_doc.md`).

Use those files for detailed, per‑program CLI flags, edge cases, and advanced usage.

