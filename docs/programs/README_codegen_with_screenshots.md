# README_codegen_with_screenshots

**Program:** `codegen_with_screenshots.js`

Custom Playwright recorder script used by **Learn mode** to capture enriched JSON event logs and screenshots for a scenario.

## What it does
- Launches a Playwright browser to the target URL.
- Records user interactions as a structured JSON event log with rich DOM metadata (labels, field types, readonly/required, visibility, messages, etc.).
- Captures full-page screenshots aligned to those events.
- Writes the JSON + screenshots under `<project>/raw_logs` using the scenario suffix.

## Typical usage
- Direct from repo root:
  - `node codegen_with_screenshots.js --project <project> --scenario <suffix> --url <url>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Learn --project <project> --scenario-suffix <suffix> --url <url> [--run-ocr]`

## Inputs
- CLI flags:
  - `--project <project>` – logical project folder (created by `platform_setup`).
  - `--scenario <suffix>` – scenario identifier (e.g. `s001`).
  - `--url <url>` – starting URL to open.

## Outputs
- `<project>/raw_logs/app_json_<suffix>.json`
- `<project>/raw_logs/app_json_<suffix>_screens/`

## Where it is used
- **Learn mode** – primary capture mechanism for navigation, controls, and messages.
- Downstream: Model/Assert/Generate use the resulting JSON + screenshots for locators, flows, TS/TC, and assets.

