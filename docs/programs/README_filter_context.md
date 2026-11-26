# README_filter_context

**Program:** `src.filter_context`

Extracts a **slim navigation context** (pages, controls, and component types) relevant to a specific scenario’s notes and flow.

## What it does
- Reads:
  - Scenario notes (`uc_XXX_scenarios.txt` / `.md`).
  - Flow outline (`uc_XXX_flow.txt` / `.md`), including enriched flows.
  - Global `navigation_locator.json`.
  - Global reusable components registry.
- Uses fuzzy heuristics to match:
  - Page names mentioned in the notes/flow.
  - Control aliases mentioned in the notes/flow.
- Builds a **slim locator** containing only relevant pages and controls.
- Keeps only component types referenced by the selected controls.

## Typical usage
- Direct:
  - `python -m src.filter_context --scenarios <project>/functional/scenarios/scenario_<suffix>.txt --flow <project>/functional/app_flows/app_flow_enriched_<suffix>.md --locator <project>/locators/navigation_locator.json --components <project>/global/reusable_components.json --out <project>/locators/slim_context_<suffix>.json --locator-out <project>/locators/slim_locator_<suffix>.json`
- Via orchestrator (Model / Assert):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>`
  - `python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/functional/scenarios/scenario_<suffix>.txt` or `.md`.
- `<project>/functional/app_flows/app_flow_enriched_<suffix>.md`.
- `<project>/locators/navigation_locator.json`.
- `<project>/global/reusable_components.json`.

## Outputs
- `<project>/locators/slim_context_<suffix>.json` – bundle `{ "locator": ..., "components": ... }`.
- `<project>/locators/slim_locator_<suffix>.json` – locator‑only JSON (`{"pages": ...}`).

## Where it is used
- **Model mode** – to produce an initial slim locator for a scenario.
- **Assert mode** – to recompute the slim locator after TS/TC enrichment.
- Downstream: `generate_ts_tc_enriched`, Gherkin/stepdefs/POM/spec generation rely on these slimmed contexts for LLM prompts.

