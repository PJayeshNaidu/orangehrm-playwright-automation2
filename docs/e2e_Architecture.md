# E2E Architecture: QE Scripts Generator Platform

This document describes the end‑to‑end (E2E) architecture of the QE Scripts Generator platform and how the **Learn → Inspect → Model → Assert → Generate → Evolve** modes work together.

## 1. High‑level architecture

At a high level the platform:
- Captures real user flows as **JSON + screenshots** (Learn)
- Generates **functional understanding** (scenarios, business rules, roles, flows) from text (Inspect)
- Builds and enriches a **navigation model + component registry** from logs and OCR (Model)
- Produces **LLM‑grounded test scenarios & cases** and **MCP‑enriched locators** (Assert)
- Generates **runnable automation assets** (Cucumber features, stepdefs, POMs, Playwright specs, test data) (Generate)
- Merges scenario‑level knowledge into **global, reusable assets** (Evolve)

Benefits for clients:
- App‑agnostic: relies on conventions (folders, filenames) and metadata, not app‑specific code
- Traceable: every artifact has a clear provenance from logs and textual requirements
- Incremental: you can re‑run phases as the app evolves; locators and tests are merged rather than overwritten
- Reusable: component registry + reuse rewriter promote shared POMs and steps across scenarios

## 2. Mode diagrams

### 2.1 Learn (Recorder)

**What this mode does**

Learn mode captures a realistic end-user journey against the application under test as a Playwright **codegen** session, and persists both the structured event log and screenshots. Optionally, it runs OCR over the screenshots to seed later screen-name and navigation understanding.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Learn --project <project> --scenario-suffix <suffix> --url <url> [--run-ocr] [--ocr-overwrite]`

**Programs executed in Learn mode**

1. `codegen_with_screenshots.js`
   - Runs the Playwright recorder in a real browser window, using `--project` and `--scenario` to name all outputs.
   - Why: produces a machine-readable log (`app_json_<suffix>.json`) and a folder of screenshots (`app_json_<suffix>_screens/`) that drive all downstream modeling.
2. `src.generate_screens_ocr` (optional, via `--run-ocr`)
   - Reads `raw_logs/app_json_<suffix>_screens/` and performs OCR on each screenshot, emitting `raw_logs/screens_ocr_<suffix>.json`.
   - Why: captures headings, banners, and on-screen text to help later infer stable **screen names** and navigation structure.

**Benefits of Learn mode**

- Captures exactly what real users do, avoiding hand-written “happy path” assumptions.
- Produces reusable raw artifacts (JSON + screenshots) that can be re-modeled without re-recording.
- Keeps recording concerns (browser + codegen) isolated from LLM and modeling concerns.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  L0["learn_start"] --> L1["codegen_with_screenshots_js"]
  L1 -->|project_param scenario_suffix url_param| L2["manual_browser_session"]
  L2 --> L3["raw_logs/app_json_suffix_json"]
  L2 --> L4["raw_logs/app_json_suffix_screens"]
  L3 & L4 --> L5["generate_screens_ocr"]
  L5 --> L6["raw_logs/screens_ocr_suffix_json"]

  class L1,L2,L5 program;
  class L0 artifactInput;
  class L3,L4,L6 artifactOutput;
```
### 2.2 Inspect (Functional Understanding)

**What this mode does**

Inspect mode turns a plain-text scenario description into richer **functional documentation** for a single scenario: a scenario doc, business rules, roles, and an app-flow diagram. It uses an LLM plus optional embeddings/analysis as context.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm <llm> [--embeddings-path ...] [--analysis-path ...]`

**Programs executed in Inspect mode**

1. `src.generate_scenario_doc`
   - Reads `functional/scenarios/scenario_<suffix>.txt` plus optional embeddings/analysis.
   - Produces `functional/scenarios/scenario_doc_<suffix>.md` with a normalized narrative, actors, and goals.
2. `src.generate_business_rules`
   - Uses the same inputs to emit `functional/business_rules/business_rules_<suffix>.md`.
   - Why: captures preconditions, validations, and domain rules separately from steps.
3. `src.generate_roles`
   - Emits `functional/roles/roles_<suffix>.md` describing actors, permissions, and responsibilities.
   - Why: makes authorization-related behavior explicit for later test case design.
4. `src.generate_app_flow`
   - Emits `functional/app_flows/app_flow_<suffix>.md` (Mermaid flow in Markdown form).
   - Why: provides a structured, visual app-flow that later modes can enrich with locators.

**Benefits of Inspect mode**

- Separates **functional intent** from UI/locator details.
- Produces human-reviewable Markdown docs that can be version-controlled and edited.
- Provides consistent inputs (scenario doc, rules, roles, flows) for both Assert and Model modes.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  I0["functional/scenarios/scenario_suffix_txt"] --> I1["generate_scenario_doc"]
  I10["functional/functional_doc_embeddings_lance"] --> I1
  I11["functional/functional_doc_analysis_json"] --> I1
  I1 --> I2["functional/scenarios/scenario_doc_suffix_md_from_Inspect"]

  I0 --> I3["generate_business_rules"]
  I10 --> I3
  I11 --> I3
  I3 --> I4["functional/business_rules/business_rules_suffix_md_from_Inspect"]

  I0 --> I5["generate_roles"]
  I10 --> I5
  I11 --> I5
  I5 --> I6["functional/roles/roles_suffix_md_from_Inspect"]

  I0 --> I7["generate_app_flow"]
  I10 --> I7
  I11 --> I7
  I7 --> I8["functional/app_flows/app_flow_suffix_md_from_Inspect"]

  class I1,I3,I5,I7 program;
  class I0,I10,I11 artifactInput;
  class I2,I4,I6,I8 artifactOutput;
```
### 2.3 Model (Navigation + Context)

**What this mode does**

Model mode turns raw logs and functional docs into a **navigation model**, **enriched app flow**, and **component registry**. It also extracts test data and builds a global screens catalog that later modes use for locators and POM reuse.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix> [--llm <llm>]`

**Programs executed in Model mode**

1. `src.generate_alias_mapping`
   - Reads `raw_logs/app_json_<suffix>.{json|js}` and produces/merges `config/alias_mapping.json`.
   - Why: normalizes noisy codegen locators into stable **alias names** used throughout the stack.
2. `src.codegen_to_json`
   - Converts the raw log plus alias mapping into `global/navigation_locator.json`, merging with any existing global locator.
   - Attaches per-step metadata (selectors, frames, URLs) and, when screenshots are present, links them for later analysis.
3. `src.generate_screens_json`
   - Consolidates all `raw_logs/screens_ocr_*.json` into `global/screens.json`.
   - Why: maintains an application-wide catalog of screens and headings derived from OCR.
4. `src.enrich_navigation_locator`
   - Uses OCR and (optionally) an LLM to enrich `global/navigation_locator.json` with semantic hints (page names, logical groups, etc.).
5. `src.enrich_app_flow`
   - Combines the authored `functional/app_flows/app_flow_<suffix>.md` with the enriched locator to produce `functional/app_flows/app_flow_enriched_<suffix>.md`.
   - Why: ties the textual flow to concrete pages/controls.
6. `src.generate_component_registry`
   - Scans `<project>/locators` and merges into `global/reusable_components.json`.
   - Why: builds a reusable component registry keyed by aliases and pages.
7. `src.filter_context`
   - Uses the enriched flow, scenario notes, navigation locator, and component registry to emit a focused `locators/slim_locator_<suffix>.json`.
   - Why: keeps only the controls relevant to this scenario while preserving links back to the global model.

**Benefits of Model mode**

- Produces a single, mergeable `global/navigation_locator.json` that multiple scenarios can contribute to.
- Establishes a reusable component registry for cross-scenario POM and step reuse.
- Produces a per-scenario `slim_locator_<suffix>.json` that keeps Generate/Assert fast and focused.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  M0["raw_logs/app_json_suffix_json_or_js_from_Learn"] --> M1["generate_alias_mapping"]
  M1 --> M2["config/alias_mapping_suffix_json_from_Model"]
  M0 --> M3["codegen_to_json"]
  M2 --> M3
  M3 --> M4["global/navigation_locator_json_from_Model"]
  M4 --> M5["enrich_navigation_locator"]
  M5 --> M6["global/navigation_locator_json_enriched_from_Model"]

  I8_in["functional/app_flows/app_flow_suffix_md_from_Inspect"] --> M7["enrich_app_flow"]
  M6 --> M7
  M7 --> M8["functional/app_flows/app_flow_enriched_suffix_md_from_Model"]

  M6 & M8 --> M9["filter_context"]
  M9 --> M10["locators/slim_locator_suffix_json_from_Model"]

  M6 --> M11["generate_component_registry"]
  M11 --> M12["global/reusable_components_json_from_Model"]

  class M1,M3,M5,M7,M9,M11 program;
  class M0,I8_in artifactInput;
  class M2,M4,M6,M8,M10,M12 artifactOutput;
```
### 2.4 Assert (TS/TC + MCP‑Enriched Locators)

**What this mode does**

Assert mode turns functional docs and the modeled navigation into **test scenarios & cases (TS/TC)** and uses MCP to refine locators. It produces an enriched `tstc_enriched_<suffix>.md` plus a refreshed slim locator for downstream Generate.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix> --llm <llm> [--mcp-url ... --mcp-endpoint ... --mcp-inspect-endpoint ... --mcp-llm ...]`

**Programs executed in Assert mode**

1. `src.generate_ts_tc_initial`
   - Consumes `scenario_doc_<suffix>.md`, `scenario_<suffix>.txt`, raw and enriched app flows, business rules, and roles.
   - Emits `tstc/testc_initial_<suffix>.md` with a first-cut TS/TC table.
2. `src.generate_ts_tc_enriched` (unfiltered)
   - Uses `slim_locator_<suffix>.json` from Model to enrich `testc_initial_<suffix>.md` with locator hints, but without dropping any rows.
   - Emits a temporary `tstc_enriched_<suffix>.md` for MCP.
3. `src.mcp_to_json`
   - Reads the enriched TS/TC plus `global/navigation_locator.json` and invokes MCP (if configured) to validate and refine selectors.
   - Writes updates back into `global/navigation_locator.json`.
4. `src.filter_context`
   - Re-runs context filtering using enriched `navigation_locator.json` and `app_flow_enriched_<suffix>.md`.
   - Emits a refreshed `locators/slim_locator_<suffix>.json`.
5. `src.generate_ts_tc_enriched` (final)
   - Re-enriches TS/TC using the refreshed slim locator, producing the final `tstc/tstc_enriched_<suffix>.md`.

**Benefits of Assert mode**

- Provides a human-reviewable TS/TC artifact aligned with scenario docs, flows, and rules.
- Uses MCP feedback to harden locators before code generation.
- Keeps slim locators in sync with the evolving global navigation model.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  A_sdoc["functional/scenarios/scenario_doc_suffix_md_from_Inspect"] --> A1["generate_ts_tc_initial"]
  A_scen["functional/scenarios/scenario_suffix_txt_from_Inspect"] --> A1
  A_flow_raw["functional/app_flows/app_flow_suffix_md_from_Inspect"] --> A1
  A_flow_enr["functional/app_flows/app_flow_enriched_suffix_md_from_Model"] --> A1
  A_br["functional/business_rules/business_rules_suffix_md_from_Inspect"] --> A1
  A_roles["functional/roles/roles_suffix_md_from_Inspect"] --> A1
  A1 --> A2["tstc/testc_initial_suffix_md_from_Assert"]

  A2 & A_slim["locators/slim_locator_suffix_json_from_Model"] --> A3["generate_ts_tc_enriched_unfiltered"]
  A3 --> A4["tstc/tstc_enriched_suffix_md_unfiltered_from_Assert"]

  A4 & A_nav["global/navigation_locator_json_from_Model"] --> A5["mcp_to_json"]
  A5 --> A_nav_enr["global/navigation_locator_json_mcp_enriched_from_Assert"]

  A_scen & A_flow_enr & A_nav_enr & A_comp["global/reusable_components_json_from_Model"] --> A7["filter_context"]
  A7 --> A_slim_ref["locators/slim_locator_suffix_json_refreshed_from_Assert"]

  A2 & A_slim_ref --> A9["generate_ts_tc_enriched_final"]
  A9 --> A10["tstc/tstc_enriched_suffix_md_final_from_Assert"]

  class A1,A3,A5,A7,A9 program;
  class A_sdoc,A_scen,A_flow_raw,A_flow_enr,A_br,A_roles,A_slim,A_nav,A_comp artifactInput;
  class A2,A4,A_nav_enr,A_slim_ref,A10 artifactOutput;
```
### 2.5 Generate (Automation Assets)

**What this mode does**

Generate mode takes the final enriched TS/TC and slim locator and produces **runnable automation assets**: Gherkin features, Cucumber stepdefs, POMs, Playwright specs, and per-scenario test data fixtures. It also refreshes the component registry and emits test runner configs.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> [--llm <llm>] [--ts]`

**Programs executed in Generate mode**

1. `src.generate_ui_components` (best-effort)
   - Uses `global/reusable_components.json` to emit reusable UI component wrappers under `<project>/ui_components`.
   - Why: provides higher-level building blocks for POMs and specs.
2. `src.generate_utils` (best-effort)
   - Generates helper utilities under `<project>/utils` from the registry.
   - Why: centralizes common waits, navigation helpers, and data utilities.
3. `src.gherkin_from_tstc`
   - Converts `tstc/tstc_enriched_<suffix>.md` into a `.feature` file and seeds `data/test_data_<suffix>.json`.
   - Why: creates executable Gherkin plus an initial, scenario-specific fixture driven by TS/TC and Learn-mode data.
4. `src.stepdefs_from_gherkin`
   - Generates step definitions under `<project>/steps` and extends `data/test_data_<suffix>.json` with any new keys it discovers.
5. `src.pom_generator`
   - Generates page objects under `<project>/pages` and further refines `data/test_data_<suffix>.json`.
6. `src.reuse_index` and `src.reuse_rewriter` (best-effort)
   - Build a reuse index and rewrite stepdefs/POMs/utils to maximize cross-scenario reuse.
7. (Inline) Cucumber test data loader
   - `e2e_orchestrator` writes `steps/support/test_data_loader.(js|ts)` to attach `testData` for each scenario, resolving `test_data_<suffix>.json` at runtime.
8. `src.pw_spec_from_gherkin`
   - Generates Playwright specs under `<project>/tests`, importing both locators and per-scenario test data.
9. `src.generate_component_registry` (refresh)
   - Rebuilds `global/reusable_components.json` using locators, POMs, stepdefs, features, utils, UI components, and fixtures.
10. `src.cucumber_config_from_registry`
   - Emits Cucumber and Playwright config files under `<project>/tests` based on the updated registry.

**Benefits of Generate mode**

- Produces fully runnable automation assets with minimal manual wiring.
- Keeps a single per-scenario fixture `data/test_data_<suffix>.json` as the source of truth for both Cucumber and Playwright.
- Continuously improves the component registry and reuse story as more scenarios are generated.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  G_tstc["tstc/tstc_enriched_suffix_md_from_Assert"] --> G1["generate_ui_components"]
  G_reg["global/reusable_components_json_from_Model_or_Generate"] --> G1

  G_tstc --> G2["generate_utils"]
  G_reg --> G2

  G_tstc --> G3["gherkin_from_tstc"]
  G_slim["locators/slim_locator_suffix_json_from_Assert"] --> G3
  G_reg --> G3
  G3 --> G_feature["features/tstc_enriched_suffix_feature_from_Generate"]

  G_feature --> G4["stepdefs_from_gherkin"]
  G_slim --> G4
  G_reg --> G4
  G4 --> G_steps["steps/steps_generated_from_Generate"]
  G4 --> G_td["data/test_data_suffix_json_from_Generate"]

  G_feature --> G5["pom_generator"]
  G_slim --> G5
  G_reg --> G5
  G5 --> G_pages["pages/pages_all_from_Generate"]
  G5 --> G_td

  G_reg --> G6["reuse_index_and_reuse_rewriter"]
  G_slim --> G6
  G_steps --> G6
  G_pages --> G6

  G_feature --> G7["pw_spec_from_gherkin"]
  G_slim --> G7
  G_pages --> G7
  G_td --> G7
  G7 --> G_specs["tests/spec_files_from_Generate"]

  G_reg --> G8["generate_component_registry"]
  G_slim --> G8
  G_feature --> G8
  G_steps --> G8
  G_pages --> G8
  G_td --> G8
  G8 --> G_reg_ref["global/reusable_components_json_refreshed_from_Generate"]

  G_reg_ref --> G9["cucumber_config_from_registry"]
  G9 --> G_cfg["tests/cucumber_js_and_playwright_config_from_Generate"]

  class G1,G2,G3,G4,G5,G6,G7,G8,G9 program;
  class G_tstc,G_slim,G_reg,G_td artifactInput;
  class G_feature,G_steps,G_pages,G_specs,G_reg_ref,G_cfg artifactOutput;
```
### 2.6 Evolve (Global Knowledge)

**What this mode does**

Evolve mode merges scenario-level learnings back into **global knowledge**: it consolidates roles, business rules, locators, and OCR-derived screen data so that new scenarios can reuse what previous ones discovered.

**CLI usage**

- Pattern:
  - `python -m src.e2e_orchestrator --mode Evolve --project <project> --scenario-suffix <suffix> [--force-locators]`

**Programs executed in Evolve mode**

1. `src.merge_roles`
   - Reads all `functional/roles/roles_*.md` and merges into `global/roles_Global.md`.
   - Why: accumulates a single, cross-scenario view of business roles and permissions.
2. `src.merge_business_rules`
   - Merges `functional/business_rules/business_rules_*.md` into `global/business_rules_Global.md`.
   - Why: centralizes domain rules for reuse in new test scenarios.
3. `src.merge_locators`
   - Merges scenario-level locators (from Model/Assert) into `global/navigation_locator.json`.
   - `--force-locators` lets you prefer the latest scenario when conflicts occur.
4. `src.generate_screens_json`
   - Rebuilds `global/screens.json` from all `raw_logs/screens_ocr_*.json`.
   - Why: keeps the global screens catalog in sync as new Learn/Model runs add more OCR data.

**Benefits of Evolve mode**

- Prevents duplication by converging per-scenario artifacts into shared global knowledge.
- Makes future scenarios cheaper to model and generate thanks to richer roles, rules, locators, and screens.
- Supports incremental, iterative adoption: each scenario run makes the platform smarter.

```mermaid
flowchart TD
  classDef program fill:#e0f2ff,stroke:#0066cc,stroke-width:1px;
  classDef artifactInput fill:#f5f5f5,stroke:#999,stroke-dasharray:3 3;
  classDef artifactOutput fill:#e5ffe5,stroke:#009944,stroke-width:1px;

  E_roles["functional/roles/roles_suffix_md_from_Inspect"] --> E1["merge_roles"]
  E1 --> E_roles_global["global/roles_Global_md"]

  E_br["functional/business_rules/business_rules_suffix_md_from_Inspect"] --> E2["merge_business_rules"]
  E2 --> E_br_global["global/business_rules_Global_md"]

  E_loc["locators/navigation_locator_suffix_json_from_Model_or_Assert"] --> E3["merge_locators"]
  E3 --> E_loc_global["global/navigation_locator_json_global"]

  E_ocr["raw_logs/screens_ocr_*_json"] --> E4["generate_screens_json"]
  E4 --> E_screens_global["global/screens_json"]

  E1 & E2 & E3 & E4 --> E_summary["global/merge_summary_suffix_md"]

  class E1,E2,E3,E4 program;
  class E_roles,E_br,E_loc,E_ocr artifactInput;
  class E_roles_global,E_br_global,E_loc_global,E_screens_global,E_summary artifactOutput;
```

## 3. Test data generation approach

The platform standardizes how dynamic test data is discovered, suggested, and stored so that generated assets can be run data‑driven but still customized per client.

- **Sources of test data keys**
  - Enriched TS/TC markdown uses `data: key` entries (parsed by `extract_keys_from_tstc`).
  - Gherkin features use `<key>` placeholders in step text (parsed by `extract_placeholders_from_features`).
  - Learn/Model extract concrete values from recorder logs into `test_data_extracted_<suffix>.json` (via `codegen_to_json`), which `gherkin_from_tstc` can consume as defaults.
- **Fixture generation during Generate mode**
  - `gherkin_from_tstc` seeds a per-scenario fixture at `<project>/data/test_data_<suffix>.json` using:
    - Keys from enriched TS/TC + Examples it generates, and
    - Defaults from `test_data_extracted_<suffix>.json` when available.
  - `stepdefs_from_gherkin` and `pom_generator` both receive `--generate-test-data` and `--test-data-out` and extend the same fixture with any additional keys they discover in steps or POMs.
  - All three use `make_fixture_from_keys` + `write_fixture`; `write_fixture` merges into any existing JSON without overwriting non‑empty values, so teams can safely hand‑edit stable data.
- **Fixture location and sharing**
  - Canonical per-scenario path: `<project>/data/test_data_<suffix>.json`.
  - Backwards-compatible fallbacks:
    - `<project>/test_data/test_data_<suffix>.json`
    - `<project>/data/test_data.json` or `<project>/test_data/test_data.json` for scenario‑agnostic defaults.
  - A generated Cucumber support file (`steps/support/test_data_loader.(js|ts)`) attaches `testData` onto the Cucumber World object, resolving `test_data_<suffix>.json` first and falling back to shared fixtures.
- **Registry integration**
  - `generate_component_registry` can ingest fixtures via its `--fixtures` flag; the orchestrator passes the best available candidate starting with `data/test_data_<suffix>.json`.
  - When Generate runs, the registry is refreshed with fixture and fixture‑code context so test data remains discoverable and reusable across components.

## 4. Executing generated automation (Cucumber and Playwright)

### 4.1 Directory layout after Generate

After `--mode Generate`, a typical project has:

- Gherkin features: `<project>/features/*.feature`
- Step definitions and support:
  - `<project>/steps/steps.generated.(js|ts)`
  - `<project>/steps/support/test_data_loader.(js|ts)` (injects `testData` into Cucumber World)
- Page Objects: `<project>/pages/**`
- Playwright specs: `<project>/tests/*.spec.(js|ts)`
- Config:
  - Cucumber config: `<project>/tests/cucumber.js`
  - Playwright configs: `<project>/tests/playwright.config.js` and `playwright.config.ts`

### 4.2 Running via Cucumber‑JS

From the repository root (after installing the Node dependencies such as `@cucumber/cucumber`, `cucumber-js`, `playwright`, and `ts-node` when using TS):

- Pattern:
  - `npx cucumber-js --config <project>/tests/cucumber.js <project>/features`

The generated `cucumber.js`:
- Adds `--require` globs for all step files under `<project>/steps/**` and `<project>/steps/support/**`.
- Optionally includes reused stepdefs/support from `reuse_index.json` and original registry locations.
- When Generate ran with `--ts`, includes `ts-node/register/transpile-only` and `tsconfig-paths/register` so TypeScript step files can be executed directly.

### 4.3 Running via Playwright test runner

From the repository root (after installing `@playwright/test`):

- Pattern:
  - `npx playwright test --config <project>/tests/playwright.config.js`

The generated Playwright config files:
- Set `testDir` to the directory containing the config (by default `<project>/tests`), so all specs emitted by `pw_spec_from_gherkin` are picked up.
- Configure sensible defaults for browsers, reporters, traces, screenshots, and video, which teams can further customize as needed.

## 5. Platform setup (per program)

Before running Learn/Inspect/Model/Assert/Generate/Evolve for a new application, teams can bootstrap the expected folder layout with:

- `python -m src.platform_setup --project <project>`

This command is idempotent and will create (if missing) the standard `<project>` subfolders used throughout this document, including:
- `functional/scenarios`, `functional/business_rules`, `functional/roles`, `functional/app_flows`
- `raw_logs`, `config`, `locators`, `tstc`, `global`
- `features`, `steps` (and `steps/support`), `pages`, `tests`
- `data`, `test_data`, `ui_components`, `utils`, and `prompts/model`

With this in place, Learn can start recording, Inspect can emit functional docs, and downstream modes can generate scenario-specific artifacts into a predictable structure.


## 6. Benefits of this architecture

- **Clear separation of concerns**
  - Each mode (Learn, Inspect, Model, Assert, Generate, Evolve) has a focused responsibility and a small set of inputs/outputs.
  - Teams can re-run just the affected mode when requirements, UI, or locators change.
- **Traceable, reproducible flows**
  - Every generated artifact (locators, TS/TC, features, specs, POMs, fixtures) can be traced back to source logs and functional docs.
  - Idempotent, CLI-driven steps make it easy to automate in CI and to debug issues.
- **Global knowledge with per-scenario focus**
  - Global assets under `<project>/global` (navigation locator, screens catalog, roles, business rules, component registry) accumulate knowledge across scenarios.
  - Per-scenario assets (`slim_locator_<suffix>.json`, `tstc_enriched_<suffix>.md`, `test_data_<suffix>.json`) keep each flow isolated and fast to regenerate.
- **Single source of truth for test data**
  - Learn/Model extract realistic values from recorder logs; Generate consolidates them into `data/test_data_<suffix>.json` and wires them into both Cucumber and Playwright.
  - The same fixture powers step definitions, POMs, and specs, avoiding drift between tools.
- **Reuse and evolution over time**
  - The component registry and reuse rewriter ensure that new scenarios build on existing POMs, steps, and utils instead of duplicating logic.
  - Evolve mode regularly merges roles, rules, locators, and screens into global views, so later scenarios become cheaper and more consistent.
- **App-agnostic, convention-driven design**
  - The orchestrator relies on folder/filename conventions, not app-specific code, so the same architecture can be applied across clients with minimal bootstrap.
