# Generate Mode: Run e2e_orchestrator

Create runnable artifacts (Features, Stepdefs, Pages, Specs) from enriched TS/TC + slim locator, and wire in reuse and test data.

Outputs are written under <project>/{features,steps,pages,tests,ui_components,utils,test_data}.

## Prerequisites
Run Inspect → Model → Assert first, then ensure these exist:
- <project>/tstc/tstc_enriched_<suffix>.md
- <project>/locators/slim_locator_<suffix>.json
- <project>/locators/reusable_components.json

## Pattern (replace <project> and <suffix>)
- python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> --llm openrouter [--ts]

## Examples
- python -m src.e2e_orchestrator --mode Generate --project banking_app --scenario-suffix s001 --llm openrouter --ts
- python -m src.e2e_orchestrator --mode Generate --project banking_app --scenario-suffix s002 --llm openrouter

## What gets generated/updated
- Features
  - <project>/features/tstc_enriched_<suffix>.feature
- Step definitions (LLM)
  - <project>/steps/steps.generated.[js|ts]
  - <project>/steps/support/test_data_loader.[ts|js] (attaches testData to Cucumber World)
- Pages (POM output)
  - <project>/pages/** with index.[js|ts]
- Playwright specs
  - <project>/tests/*.spec.[js|ts]
- Reuse artifacts
  - <project>/reuse_index.json (compact index)
  - Stepdefs/POM/Utils auto-rewritten to reuse known code where possible
- Supporting libs (smart reuse)
  - <project>/ui_components/**
  - <project>/utils/**
- Test data
  - <project>/test_data/test_data.json (merged/created)
- Config
  - <project>/tests/cucumber.js (Cucumber runner config)
  - <project>/tests/playwright.config.[js|ts] (Playwright runner configs)

- Registry
  - <project>/locators/reusable_components.json (auto-refreshed after Generate)

## What Generate runs internally (in order)
1) generate_ui_components (smart)
   - Input: locators/reusable_components.json (optional but recommended)
   - Output: ui_components/**
2) generate_utils (smart)
   - Input: locators/reusable_components.json (optional but recommended)
   - Output: utils/**
3) gherkin_from_tstc
   - Input: tstc/tstc_enriched_<suffix>.md (+ slim locator, registry)
   - Output: features/tstc_enriched_<suffix>.feature
4) stepdefs_from_gherkin
   - Input: features/** + registry + slim locator
   - Output: steps/steps.generated.[js|ts] (+ test_data/test_data.json)
5) pom_generator (Pages)
   - Input: features/** + slim locator (+ registry)
   - Output: pages/** (+ test_data/test_data.json)
6) reuse_index + reuse_rewriter
   - Input: registry + slim locator
   - Output: reuse_index.json; rewrites steps/pages/utils with reusable calls
7) pw_spec_from_gherkin
   - Input: features/** + pages/** + slim locator (+ test data)
   - Output: tests/*.spec.[js|ts]
8) generate_component_registry
   - Input: locators/** + features/** + steps/** + pages/** + utils/** + ui_components/** (+ fixtures)
   - Output: locators/reusable_components.json (libraries refreshed; metadata.lastScan recorded)
9) cucumber_config_from_registry
   - Input: registry (optional)
   - Output: <project>/tests/cucumber.js and <project>/tests/playwright.config.[js|ts]

## How to run the generated tests

- Cucumber (from repo root)
  - npx cucumber-js --config <project>/tests/cucumber.js <project>/features
  - Notes: If you generated TS steps, the config already loads ts-node and tsconfig-paths (when you ran with --ts).

- Playwright (from repo root)
  - TypeScript config: npx playwright test -c <project>/tests/playwright.config.ts
  - JavaScript config: npx playwright test -c <project>/tests/playwright.config.js
  - These configs point testDir to <project>/tests

## Test data
- Preference: if <project>/data/test_data.json exists, Generate will read/merge there; otherwise it writes/merges to <project>/test_data/test_data.json.
- Playwright specs automatically import the chosen file; no extra setup needed.
- Cucumber: a support loader is generated at <project>/steps/support/test_data_loader.[ts|js]; it attaches the JSON onto World as this.testData. It prefers <project>/data/test_data.json and falls back to <project>/test_data/test_data.json.

## Notes
- Pass --ts to emit TypeScript for steps/pages/specs where supported.
- The generator computes relative imports for locator and test data automatically.
- If registry has reusable POM/steps/components, Generate will prefer reuse to reduce duplicate code.



## Program documentation

### Standard Generate Pipeline

- [generate_ui_components](programs/README_generate_ui_components.md)
- [generate_utils](programs/README_generate_utils.md)
- [gherkin_from_tstc](programs/README_gherkin_from_tstc.md)
- [stepdefs_from_gherkin](programs/README_stepdefs_from_gherkin.md)
- [pom_generator](programs/README_pom_generator.md)
- [reuse_index](programs/README_reuse_index.md)
- [reuse_rewriter](programs/README_reuse_rewriter.md)
- [pw_spec_from_gherkin](programs/README_pw_spec_from_gherkin.md)
- [generate_component_registry](programs/README_generate_component_registry.md)
- [cucumber_config_from_registry](programs/README_cucumber_config_from_registry.md)

### Workflow-Based Generate Pipeline (Alternative)

- [e2e_workflow_orchestrator](programs/README_e2e_workflow_orchestrator.md) – Standalone orchestrator for workflow-based Generate
- [workflow_from_tstc](programs/README_workflow_from_tstc.md) – Build workflow JSON from enriched TS/TC
- [pom_from_workflow](programs/README_pom_from_workflow.md) – Generate POMs from workflow JSON
- [specs_from_pom](programs/README_specs_from_pom.md) – Generate Playwright specs from POMs
- [steps_from_gherkin](programs/README_steps_from_gherkin.md) – Generate Cucumber steps (workflow-aware)
- [testdata_binder](programs/README_testdata_binder.md) – Bind test data to features
- [generate_runtime_support](programs/README_generate_runtime_support.md) – Generate runtime support files
