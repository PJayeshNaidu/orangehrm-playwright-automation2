# README_pw_spec_from_gherkin

**Program:** `src.pw_spec_from_gherkin`

Generates Playwright test specs from enriched Gherkin features and locator/test‑data artifacts.

## What it does
- Parses one or more `.feature` files.
- Reads slim/enriched locator JSON and test‑data fixtures.
- Emits Playwright specs (`.ts` or `.js`) with:
  - Scenario/outline mapping.
  - Steps translated into Playwright calls using page objects or direct locators.
  - Enriched THEN assertions mapped to control metadata.
- Can target different output styles (POM‑centric, direct Playwright, etc.) depending on flags.

## Typical usage
- Direct:
  - `python -m src.pw_spec_from_gherkin --project <project> --features <path> --out <out_dir> [--ts]`
- Via orchestrator (Generate):
  - Invoked after stepdefs/POMs are generated to produce runnable Playwright specs.

## Inputs
- One or more Gherkin `.feature` files.
- `<project>/locators/navigation_locator.json` or slim locator JSON.
- Test‑data fixtures generated from TSTC/Gherkin.

## Outputs
- Playwright spec files under `<project>/out/specs` (default) or a custom `--out` directory.

## Where it is used
- **Generate mode** – turns enriched features into runnable Playwright specs aligned with POMs and locators.

