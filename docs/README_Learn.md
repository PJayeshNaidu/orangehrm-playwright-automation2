# Learn Mode: Capture JSON Event Logs and Screenshots

Use the custom Playwright recorder `codegen_with_screenshots.js` to "learn" your application by capturing:
- A structured JSON event log per scenario
- A rich set of full‑page screenshots aligned to those events

These artifacts feed the **Model** mode (and downstream Assert/Generate) via:
- `<project>/raw_logs/app_json_<suffix>.json`  (primary input to `codegen_to_json`)
- `<project>/raw_logs/app_json_<suffix>_screens/`  (used to attach `screens` to pages)
- Optional: `<project>/raw_logs/screens_ocr_<suffix>.json` (used by `enrich_navigation_locator`)

## 1. Prerequisites

- Node.js installed (LTS recommended)
- Playwright installed in this repo (for example):
  - `npm install playwright`
- This repository checked out, with `codegen_with_screenshots.js` in the repo root
- Your app running locally (e.g., `http://localhost:3000`)
- Tesseract OCR installed (optional, for OCR enrichment) - https://github.com/UB-Mannheim/tesseract/wiki 

## 2. One‑line command (copy/paste)

From the **repo root**, recommended via the orchestrator:

- Pattern (replace `<project>` and `<suffix>` / `<url>`):
  - `python -m src.e2e_orchestrator --mode Learn --project <project> --scenario-suffix <suffix> --url <url> [--run-ocr]`

- Example (banking app at localhost:3000):
  - `python -m src.e2e_orchestrator --mode Learn --project banking_app --scenario-suffix s001 --url http://localhost:3000 --run-ocr`

Internally this invokes `codegen_with_screenshots.js --project <project> --scenario <suffix> --url <url>`; you can still run that Node script directly if you prefer.

## 3. What happens when you run it

When you run the script and interact with the browser, it will:

1. Create (if needed):
   - `<project>/raw_logs/`
2. Record a JSON event log:
   - `<project>/raw_logs/app_json_<suffix>.json`
   - Each event includes metadata (reason, type, URL, step, timestamps, etc.)
3. Capture full‑page screenshots aligned to those events:
   - `<project>/raw_logs/app_json_<suffix>_screens/step_XXX_<label>.png`
4. Keep running until you close the browser or press Ctrl+C in the terminal.

You **do not** need to run Playwright codegen separately; this script is the single source of truth for navigation events + screenshots.

## 4. Optional: Generate OCR summaries for screenshots

For richer navigation enrichment, you can run the OCR helper after recording.

- If you used Learn mode with `--run-ocr`, this step has **already** been executed once.
- To regenerate from scratch, re‑run Learn with `--run-ocr --ocr-overwrite` or call the helper directly:

  - Pattern:
    - `python -m src.generate_screens_ocr --project <project> --scenario-suffix <suffix>`

  - Example:
    - `python -m src.generate_screens_ocr --project banking_app --scenario-suffix s001`

This reads:
- `<project>/raw_logs/app_json_<suffix>.json`
- `<project>/raw_logs/app_json_<suffix>_screens/`

and writes:
- `<project>/raw_logs/screens_ocr_<suffix>.json`

## 5. How Learn feeds Model/Assert/Generate

- **Model mode**
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix> [--llm openrouter]`
  - Prefers `app_json_<suffix>.json` from this recorder and will also pick up `app_json_<suffix>_screens/` automatically.
  - If `screens_ocr_<suffix>.json` exists, `enrich_navigation_locator` attaches OCR‑derived metadata to pages.

- **Downstream modes** (Inspect → Model → Assert → Generate → Evolve)
  - Learn is the **data capture** step; the other modes consume the JSON + screenshots to build locators, flows, TS/TC, and runnable tests.

## Program documentation

- [codegen_with_screenshots](programs/README_codegen_with_screenshots.md) – Custom Playwright recorder for JSON event logs and screenshots
- [generate_screens_ocr](programs/README_generate_screens_ocr.md) – OCR enrichment for screenshots

