
# Preflight Validator

A lightweight, app‑agnostic validator that catches binding and consistency issues **before** you run Playwright specs.

## What it checks

1. **Feature/Gherkin sanity**
   - Only supported step patterns (exact pipeline grammar).
   - No empty aliases in `fill`/`click` steps.
   - Page‑level `Then "<PageName>" page should be visible` uses a known page.

2. **Locator sanity** (`navigation_locator.json` or `slim_locator.json`)
   - Every referenced alias exists under some page.
   - Selectors are present and not placeholders (`#TODO`, `TBD`, empty).
   - Message aliases (`msg_*`, `err_*`, `popup_*`) have compatible `fieldType` (`message|error|popup`).

3. **Cross‑artifact consistency**
   - `Then … "<alias>"` points to controls of the expected `fieldType`.
   - `I expectVisible on "<target>"` accepts message aliases or page names and validates both.

## Usage

```bash
python preflight_validator.py   --features mss_banking_app/features/tstc_enriched_TransferFunds.feature   --locator  mss_banking_app/locators/slim_locator_TransferFunds.json   --strict
```

Use a folder to scan multiple feature files:

```bash
python preflight_validator.py   --features mss_banking_app/features   --locator  mss_banking_app/locators/navigation_locator.json
```

## Outputs

- Human‑readable report to **stdout**
- Machine‑readable **JSONL** audit at `logs/preflight_YYYYMMDD_HHMMSS.jsonl`
- Non‑zero exit when `--strict` and there are **errors** (warnings do not fail the build)

## What counts as a placeholder selector?

- Empty string
- `todo`, `#todo`
- `tbd`, `#tbd`

These are flagged so you can enrich selectors before running end‑to‑end specs.

## When to run

Place it **after** locator enrichment (`mcp_to_json.py` → `enrich_navigation_locator.py`) and **before** stepdefs/spec generation. It’s also handy in CI as a pre‑commit or pre‑merge gate.
