# README_generate_runtime_support

**Program:** `src.generate_runtime_support`

Generates all static, app-agnostic runtime support files required by Cucumber, Playwright, and the Pages registry.

## What it does
- Generates deterministic runtime support files (no LLM required):
  - `<project>/steps/support/world.ts` – Cucumber World object with Playwright page/context/browser.
  - `<project>/steps/support/hooks.ts` – Cucumber hooks (BeforeAll, Before, After, AfterAll) for browser lifecycle.
  - `<project>/steps/generic.steps.ts` – Generic atomic step definitions for common actions.
  - `<project>/pom/pages/index.ts` – Pages registry index file.
  - `<project>/utils/actions.ts` – Generic action utilities for Playwright.
  - `<project>/cucumber.js` – Cucumber configuration file.
- Uses Jinja2 templates from `templates/runtime/`:
  - `world.ts.jinja`
  - `hooks.ts.jinja`
  - `generic.steps.ts.jinja`
  - `pages.index.ts.jinja`
  - `actions.ts.jinja`
  - `cucumber.js.jinja`
- Creates necessary directories if they don't exist.
- Fully app-agnostic and deterministic.

## Typical usage
- Direct:
  - `python -m src.generate_runtime_support --project <project> [--templates-dir <dir>] [--debug]`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `--project` – Project root folder.
- `--templates-dir` – Templates directory (default: `templates/runtime`).
- Jinja2 templates in `templates/runtime/`.

## Outputs
- `<project>/steps/support/world.ts`
- `<project>/steps/support/hooks.ts`
- `<project>/steps/generic.steps.ts`
- `<project>/pom/pages/index.ts`
- `<project>/utils/actions.ts`
- `<project>/cucumber.js`

## Where it is used
- **Generate mode (workflow version)** – final step to create runtime support files.
- Downstream: These files are required to run Cucumber tests with Playwright.

## Sample call

```bash
# Via orchestrator (recommended)
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Direct invocation
python -m src.generate_runtime_support \
  --project mss_banking_app \
  --debug
```

