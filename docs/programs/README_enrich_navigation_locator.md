# README_enrich_navigation_locator

**Program:** `src.enrich_navigation_locator`

Enriches `navigation_locator.json` with OCR‑derived screen metadata, Learn mode signals, and (optionally) LLM insights.

## What it does
- Reads:
  - `locators/navigation_locator.json`.
  - `global/screens.json` (screen catalog built from OCR + Learn).
  - Scenario suffix + project to locate logs/flows.
- Builds richer models for pages, locators, flows, and conditions.
- Attaches to each page/control:
  - Screen titles, headings, keywords.
  - Required vs optional fields.
  - Error and popup information.
  - Sample values, screenshots, and cross‑scenario stats.
- Optionally calls an LLM to further classify and normalize locators and flows.

## Typical usage
- Direct:
  - `python -m src.enrich_navigation_locator --project <project> --scenario-suffix <suffix> --locator <project>/locators/navigation_locator.json --out <project>/locators/navigation_locator.json [--llm <provider>]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix> [--llm <provider>]`

## Inputs
- `<project>/locators/navigation_locator.json`.
- `<project>/global/screens.json`.

## Outputs
- `<project>/locators/navigation_locator.json` (enriched in‑place, with backups and changelog when configured).

## Where it is used
- **Model mode** – prior to `enrich_app_flow` and `filter_context`.
- Downstream: Assert and Generate rely on the enriched locator for better TS/TC, Gherkin, POMs, and specs.

