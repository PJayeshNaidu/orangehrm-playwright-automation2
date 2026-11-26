# README_pom_generator


**Program:** `src.pom_generator`

Generates **Page Object Model (POM)** classes from a filtered locator and Gherkin features, enriched with Learn/Model metadata.

## What it does
- Reads:
  - Slim or full locator JSON (`slim_locator_<suffix>.json` or `navigation_locator.json`).
  - Gherkin features under `<project>/features`.
  - Optional reusable components registry.
- Restricts generation to aliases actually referenced in features.
- Normalizes locator vs selector fields, and attaches enriched metadata to controls:
  - Display fields, popups, inline errors, readonly/mandatory flags.
  - Component IDs/types (date pickers, tables, pagination, modals, etc.).
  - OCR text hints and verification flags.
- Emits language‑specific POM classes using Jinja2 templates.
- Optionally generates/updates test‑data fixtures from placeholders.

## Typical usage
- Direct:
  - `python -m src.pom_generator --locator <project>/locators/slim_locator_<suffix>.json --features <project>/features --out <project>/pages --registry <project>/global/reusable_components.json [--ts]`
- Via orchestrator (Generate):
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/locators/slim_locator_<suffix>.json`.
- `<project>/features/*.feature`.
- Optional: `<project>/global/reusable_components.json`.

## Outputs
- `<project>/pages/**` POM classes + `index.[js|ts]` with helper exports.

## Where it is used
- **Generate mode** – after stepdefs generation; before Playwright specs and reuse rewriting.

