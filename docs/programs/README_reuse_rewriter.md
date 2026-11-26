# README_reuse_rewriter

**Program:** `src.reuse_rewriter`

Rewrites generated code (stepdefs, specs, helpers) to reuse existing POMs, components, and utilities based on `reuse_index.json`.

## What it does
- Reads freshly generated files (from Generate mode).
- Looks up patterns in `reuse_index.json`.
- Replaces inline Playwright calls or duplicated logic with:
  - Existing POM methods.
  - Shared component helpers.
  - Utility functions.
- Adjusts imports so the rewritten files compile and share a consistent facade.

## Typical usage
- Direct (rare; mainly used via orchestrator):
  - `python -m src.reuse_rewriter --project <project> --in-dir <generated_dir>`
- Via orchestrator (Generate):
  - Called after code generation to normalise reuse across runs.

## Inputs
- `<project>/artifacts/reuse_index.json` (built by `reuse_index`).
- Generated code under `<project>/out/...` (stepdefs, specs, POMs, utils).

## Outputs
- Rewritten code files under `<project>/out/...` with imports and calls pointing to reusable assets.

## Where it is used
- **Generate mode** – final post‑processing step to maximise reuse and reduce duplication.

