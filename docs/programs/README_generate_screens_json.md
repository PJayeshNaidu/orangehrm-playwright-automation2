# README_generate_screens_json

**Program:** `src.generate_screens_json`

Builds a **global screens catalog** (`screens.json`) by merging enriched Learn JSON with OCR summaries.

## What it does
- Reads all relevant OCR summary files (e.g. `screens_ocr_<suffix>.json`) from an `--ocr-folder`.
- Optionally merges in an existing `screens.json` for incremental updates.
- For each screen, builds a stable `ScreenModel` with:
  - Inferred `screen_name` + `stable_id`.
  - `fields` (selector, label, type, readonly, mandatory, display, OCR text, human‑marked verifications).
  - `popups`, `messages`, and `verification_candidates`.
  - Sample screenshot paths.
- Writes a consolidated `screens.json` used across scenarios.

## Typical usage
- Direct:
  - `python -m src.generate_screens_json --ocr-folder <project>/raw_logs --output <project>/global/screens.json [--existing-screens <project>/global/screens.json]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/raw_logs/screens_ocr_*.json`.
- Optionally an existing `<project>/global/screens.json`.

## Outputs
- `<project>/global/screens.json`.

## Where it is used
- **Model mode** – before `enrich_navigation_locator`.
- Downstream: `enrich_navigation_locator` uses this catalog to attach screen‑level metadata to pages and controls.

