# README_reuse_index

**Program:** `src.reuse_index`

Builds a compact `reuse_index.json` summarising reusable assets (steps, POMs, UI components, utils, locators) for later code reuse during generation.

## What it does
- Scans the reusable registry (e.g., `reusable_components.json`) and locator JSON.
- Extracts:
  - Reusable step definitions and their patterns.
  - Page object classes and key methods.
  - UI component factories/helpers.
  - Utility functions suitable for reuse.
  - Locator aliases and human‑readable names.
- Normalises them into a small `reuse_index.json` with tokens, tags, and references to source files.

## Typical usage
- Direct:
  - `python -m src.reuse_index --project <project>`
- Via orchestrator (Generate/Evolve):
  - Invoked as part of the Generate workflow before `reuse_rewriter`.

## Inputs
- `<project>/artifacts/reusable_components.json` (registry produced by `generate_component_registry`).
- `<project>/locators/navigation_locator.json` (optional but recommended).

## Outputs
- `<project>/artifacts/reuse_index.json` – compact lookup to drive code reuse.

## Where it is used
- **Generate mode** – prepares a fast index used by `reuse_rewriter` when rewriting generated code to call existing helpers.

