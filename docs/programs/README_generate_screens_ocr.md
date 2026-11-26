# README_generate_screens_ocr

**Program:** `src.generate_screens_ocr`

Runs OCR on Learn-mode screenshots to produce `screens_ocr_<suffix>.json` used by `enrich_navigation_locator`.

## What it does
- Reads the unified JSON event log from Learn mode.
- Walks the screenshot folder to find all images.
- Runs Tesseract OCR (via `pytesseract`) on each screenshot.
- Extracts:
  - Primary headings.
  - Breadcrumb-like text.
  - Error banner candidates.
  - Wizard step hints.
  - Page name candidates.
- Writes a structured JSON payload under `<project>/raw_logs`.

## Typical usage
- Direct:
  - `python -m src.generate_screens_ocr --project <project> --scenario-suffix <suffix>`
- Via orchestrator (Learn):
  - `python -m src.e2e_orchestrator --mode Learn --project <project> --scenario-suffix <suffix> --url <url> --run-ocr`

## Inputs
- `<project>/raw_logs/app_json_<suffix>.json`
- `<project>/raw_logs/app_json_<suffix>_screens/` (PNG/JPG/TIFF images)

## Outputs
- `<project>/raw_logs/screens_ocr_<suffix>.json`
  - Shape:
    - `project`, `scenario`, `generatedAt`
    - `screens`: list of `{ file, pageNameCandidates, primaryHeadings, breadcrumbs, errorBanners, wizardStep, rawText, isModal }`.

## Where it is used
- **Learn mode** – optional but recommended OCR enrichment step.
- **Model mode** – `enrich_navigation_locator` reads `screens_ocr_<suffix>.json` to attach OCR-derived metadata onto pages and controls.

