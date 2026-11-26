# README_generate_ts_tc_initial

**Program:** `src.generate_ts_tc_initial`

Generates **initial** Test Scenarios & Test Cases (TS/TC) from functional docs, scenarios, flow, roles, and business rules, with optional metadata‑driven THEN enrichment.

## What it does
- Calls an LLM with:
  - Functional doc, scenario notes, flow (text + optional Mermaid), roles, business rules.
- Produces a JSON structure and Markdown TS/TC view.
- Optionally, when `navigation_locator.json` and `screens.json` are present:
  - Adds THEN checks for readonly/mandatory/display fields.
  - Adds expectations for inline errors, popups, and messages.
  - Suggests better test data based on field types.

## Typical usage
- Direct:
  - `python -m src.generate_ts_tc_initial --functional <project>/functional/scenarios/scenario_doc_<suffix>.md --scenarios <project>/functional/scenarios/scenario_<suffix>.txt --flow <project>/functional/app_flows/app_flow_enriched_<suffix>.md --business-rules <project>/functional/business_rules/business_rules_<suffix>.md --roles <project>/functional/roles/roles_<suffix>.md --locator <project>/locators/slim_locator_<suffix>.json --screens <project>/global/screens.json --out <project>/tstc/ts_tc_initial_<suffix>.md --llm <provider>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/functional/scenarios/scenario_doc_<suffix>.md`.
- `<project>/functional/scenarios/scenario_<suffix>.txt`.
- `<project>/functional/app_flows/app_flow_enriched_<suffix>.md`.
- `<project>/functional/business_rules/business_rules_<suffix>.md`.
- `<project>/functional/roles/roles_<suffix>.md`.
- Optional metadata:
  - `<project>/locators/slim_locator_<suffix>.json`.
  - `<project>/global/screens.json`.

## Outputs
- `<project>/tstc/ts_tc_initial_<suffix>.md` (Markdown view).
- Logs + telemetry under `<project>/logs` (if configured).

## Where it is used
- **Assert mode** – first TS/TC generation step before enrichment.
- Downstream: `generate_ts_tc_enriched` refines and filters these TS/TCs.

