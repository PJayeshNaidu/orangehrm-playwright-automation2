# README_gherkin_from_tstc


**Program:** `src.gherkin_from_tstc`

Generates **Gherkin feature files** from enriched TS/TC Markdown, with automatic Examples tables and test‑data bridging.

## What it does
- Reads:
  - Enriched TS/TC Markdown (`tstc_enriched_<suffix>.md`).
  - Optional locator JSON (`slim_locator_<suffix>.json` or `navigation_locator.json`).
  - Optional reusable components registry.
- Calls an LLM to convert the TS/TC into structured Gherkin JSON.
- Normalizes literal newlines in the LLM JSON.
- Injects `Examples` blocks and `<placeholders>` for data keys based on step `.data` values.
- Writes a `.feature` file using a Jinja2 template.
- Optionally writes a test‑data fixture JSON aligned with the discovered placeholders.

## Typical usage
- Direct:
  - `python -m src.gherkin_from_tstc --input <project>/tstc/tstc_enriched_<suffix>.md --out <project>/features/tstc_enriched_<suffix>.feature --locator <project>/locators/slim_locator_<suffix>.json --registry <project>/global/reusable_components.json --llm <provider> [--test-data-out <project>/test_data/test_data_<suffix>.json]`
- Via orchestrator (Generate):
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/tstc/tstc_enriched_<suffix>.md`.
- Optional: `<project>/locators/slim_locator_<suffix>.json` and `<project>/global/reusable_components.json`.

## Outputs
- `<project>/features/tstc_enriched_<suffix>.feature`.
- Optional: `<project>/test_data/test_data_<suffix>.json` (or merged into global test data file).

## Where it is used
- **Generate mode** – first step in turning enriched TS/TC into runnable Cucumber features.

