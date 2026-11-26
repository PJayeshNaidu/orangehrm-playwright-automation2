# README_cucumber_config_from_registry

**Program:** `src.cucumber_config_from_registry`

Generates `cucumber.js` and related test runner configuration from the reusable component registry and reuse index.

## What it does
- Reads `reusable_components.json` and `reuse_index.json`.
- Determines:
  - Where stepdefs, POMs, specs, and support code live under `<project>/out`.
  - Which file patterns to include/exclude.
  - Whether TypeScript is used (and how to transpile or run it).
- Writes a `cucumber.js` (and optionally Playwright runner configs) tailored to the project layout.

## Typical usage
- Direct:
  - `python -m src.cucumber_config_from_registry --project <project> [--ts]`
- Via orchestrator (Generate):
  - Final configuration step once registry and reuse index are up‑to‑date.

## Inputs
- `<project>/global/reusable_components.json`.
- `<project>/global/reuse_index.json`.

## Outputs
- `<project>/cucumber.js`
- `<project>/playwright.config.js`
- `<project>/playwright.config.ts` (when `--ts` is used)

## Where it is used
- **Generate mode** – produces the glue configuration needed to run generated tests with Cucumber + Playwright.

