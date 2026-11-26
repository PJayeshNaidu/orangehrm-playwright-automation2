# README_generate_ts_tc_enriched

**Program:** `src.generate_ts_tc_enriched`

Enriches initial TS/TC with navigation locator context, cleans up data labels, and injects explicit navigation steps.

## What it does
- Reads:
  - Initial TS/TC Markdown (`ts_tc_initial_<suffix>.md`).
  - Slim or full navigation locator (`slim_context_<suffix>.json` or `navigation_locator.json`).
- Calls an LLM to:
  - Refine scenarios and steps based on locator coverage.
  - Drop only those scenarios with no resolvable control‑level steps.
- Post‑processes the LLM JSON to:
  - Normalize literal newlines in fields.
  - Replace inline numeric data values with semantic keys derived from control aliases.
  - Inject explicit navigation steps when a unique control drives page‑to‑page transitions.

## Typical usage
- Direct:
  - `python -m src.generate_ts_tc_enriched --input <project>/tstc/ts_tc_initial_<suffix>.md --locator <project>/locators/slim_context_<suffix>.json --out <project>/tstc/ts_tc_enriched_<suffix>.md --llm <provider>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/tstc/ts_tc_initial_<suffix>.md`.
- `<project>/locators/slim_context_<suffix>.json` (bundle with `locator` + `components`).

## Outputs
- `<project>/tstc/ts_tc_enriched_<suffix>.md`.

## Where it is used
- **Assert mode** – final TS/TC enrichment step before generation.
- Downstream: Gherkin, stepdefs, POMs, and specs use the enriched TS/TC as their main source of truth.

