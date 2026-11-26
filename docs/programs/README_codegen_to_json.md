# README_codegen_to_json

**Program:** `src.codegen_to_json`

Converts enriched recorder logs into `navigation_locator.json` and merges them incrementally.

## What it does
- Reads:
  - Unified Learn JSON event log: `raw_logs/app_json_<suffix>.json`, or
  - Legacy Playwright codegen JS: `raw_logs/app_json_<suffix>.js`.
- Uses `config/alias_mapping.json` to attach human‑readable aliases to controls.
- Builds a navigation locator structure with:
  - `pages` → controls (alias → locator + type).
  - `nextPage` and `transitions` based on navigation events.
- Merges into an existing `navigation_locator.json` when requested.

## Typical usage
- Direct:
  - `python -m src.codegen_to_json --project <project> --input <raw_logs/app_json_<suffix>.json> --mapping <project>/config/alias_mapping.json --out <project>/locators/navigation_locator.json --merge <project>/locators/navigation_locator.json [--screens-dir <screens-folder>]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/raw_logs/app_json_<suffix>.json` **or** `app_json_<suffix>.js`.
- `<project>/config/alias_mapping.json`.
- Optional:
  - `<project>/raw_logs/app_json_<suffix>_screens/` (to attach `screens` metadata per page).

## Outputs
- `<project>/locators/navigation_locator.json` (merged navigation model).

## Where it is used
- **Model mode** – builds/updates the global navigation locator.
- Downstream: used by `enrich_navigation_locator`, `filter_context`, Assert, and Generate.

