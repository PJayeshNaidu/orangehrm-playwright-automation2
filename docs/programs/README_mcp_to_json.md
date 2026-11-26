# README_mcp_to_json

**Program:** `src.mcp_to_json`

Runs MCP‑based live validation and semantic enrichment on `navigation_locator.json`, merging Learn metadata, screens, and TS/TC expectations.

## What it does
- Validates and enriches each control in `navigation_locator.json` by merging:
  - Learn metadata (readonly/mandatory/display, inline errors, popups, human marks).
  - Screen catalog (`screens.json`): OCR labels, screen IDs, and messages.
  - MCP inspect results: live DOM attributes, selector uniqueness, field state.
  - TS/TC expectations: expected messages, popups, values, and conditional navigation.
- Produces an enriched `navigation_locator.json` and updated reusable components registry.
- Maintains backups and changelog via `locator_utils`.

## Typical usage
- Direct:
  - `python -m src.mcp_to_json --project <project> --locator <project>/locators/navigation_locator.json --learn-json <project>/raw_logs/app_json_<suffix>.json --screens <project>/global/screens.json --tstc <project>/tstc/ts_tc_enriched_<suffix>.md --out <project>/locators/navigation_locator.json --components-out <project>/global/reusable_components.json --llm <provider>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/locators/navigation_locator.json` (pre‑enriched by Model).
- `<project>/raw_logs/app_json_<suffix>.json`.
- `<project>/global/screens.json`.
- `<project>/tstc/ts_tc_enriched_<suffix>.md`.
- MCP configuration (connector setup) via `mcp_connector` and environment.

## Outputs
- `<project>/locators/navigation_locator.json` (further enriched in‑place, with backups).
- `<project>/global/reusable_components.json` (component registry built/updated).

## Where it is used
- **Assert mode** – after TS/TC enrichment, before Generate.
- Downstream: Generate uses the enriched locator and reusable components to build Gherkin, POMs, and Playwright specs.

