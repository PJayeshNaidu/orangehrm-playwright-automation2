# README_generate_alias_mapping

**Program:** `src.generate_alias_mapping`

Builds or updates `alias_mapping.json` from Playwright codegen JS or enriched Learn JSON.

## What it does
- Parses either:
  - Legacy Playwright codegen JS (`app_json_<suffix>.js`), or
  - Unified Learn JSON event log (`app_json_<suffix>.json`).
- Suggests stable **aliases** for controls (e.g. `txt_Username`, `btn_Login`) based on labels, roles, selectors.
- Writes or merges into `config/alias_mapping.json`.

## Typical usage
- Direct (JSON or JS input):
  - `python -m src.generate_alias_mapping --input <path-to-app_json_or_js> --out <project>/config/alias_mapping.json`
  - `python -m src.generate_alias_mapping --input <path-to-app_json_or_js> --merge <project>/config/alias_mapping.json`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/raw_logs/app_json_<suffix>.json` **or** `app_json_<suffix>.js`.

## Outputs
- `<project>/config/alias_mapping.json` (new or merged).

## Where it is used
- **Model mode** – first step in building/merging the navigation locator.
- Downstream: `codegen_to_json` uses this file to map selectors to readable aliases.

