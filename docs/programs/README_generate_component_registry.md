# README_generate_component_registry


**Program:** `src.generate_component_registry`

Builds or updates the **reusable component registry** (`reusable_components.json`) from locators and generated code.

## What it does
- Scans an input directory (typically `<project>`) for locator JSONs:
  - `navigation_locator.json`, `slim_context_*.json`, `slim_locator_*.json`.
- Extracts UI components from `pages[*].controls`:
  - Infers canonical component type from aliases + control types.
  - Builds Gherkin templates and heuristic test data suggestions per alias.
- Optionally scans generated POMs, steps, utils to attach:
  - POM method names.
  - Playwright helper method names.
- Merges everything into a single `reusable_components.json`, creating a backup when overwriting.

## Typical usage
- Direct:
  - `python -m src.generate_component_registry --input-dir <project> --out <project>/global/reusable_components.json`
- Via orchestrator (Model & Generate):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>`
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix>`

## Inputs
- One or more locator JSON files under `<project>` (full or slim, bundle or plain).

## Outputs
- `<project>/global/reusable_components.json` (merged/created, with backup in `logs/` when applicable).

## Where it is used
- **Model mode** – to seed the registry from `navigation_locator.json` / slim locators.
- **Generate mode** – refreshed after generating features/steps/POMs/utils/ui_components.
- Downstream: `generate_ui_components`, `generate_utils`, `reuse_index`, `reuse_rewriter`, and test generators all rely on this registry.

