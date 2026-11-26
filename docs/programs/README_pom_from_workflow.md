# README_pom_from_workflow

**Program:** `src.pom_from_workflow`

Generates Page Object Model (POM) classes and workflow classes from workflow JSON, creating a complete TypeScript POM structure.

## What it does
- Reads:
  - Workflow JSON (`<project>/workflows/<suffix>.workflow.json`).
  - Slim locator JSON (`<project>/locators/slim_locator_<suffix>.json`).
- Generates TypeScript POM structure:
  - `BasePage.ts` – base class with common actions (click, fill, select, expect_visible, expect_text, expect_contains).
  - Page classes for each unique page in the workflow (e.g., `LoginPage.ts`, `DashboardPage.ts`).
  - `Pages.ts` – aggregator class that instantiates all page objects.
  - Workflow class (e.g., `TransferFundsWorkflow.ts`) – scenario-specific methods that orchestrate page interactions.
- Maps workflow actions to POM methods:
  - `navigate` → `expect_visible()`
  - `click` → `click(control)`
  - `fill` → `fill(control, data)`
  - `select` → `select(control, data)`
  - `verify` → `expect_text()` or `expect_contains()`
- Handles empty controls safely (e.g., page load verification).
- Creates unique scenario method names to avoid conflicts.

## Typical usage
- Direct:
  - `python -m src.pom_from_workflow --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/workflows/<suffix>.workflow.json` (from `workflow_from_tstc`).
- `<project>/locators/slim_locator_<suffix>.json` (filtered locators).

## Outputs
- `<project>/pom/pages/BasePage.ts` (base page class).
- `<project>/pom/pages/<PageName>.ts` (one per unique page).
- `<project>/pom/pages/Pages.ts` (aggregator class).
- `<project>/pom/workflows/<Suffix>Workflow.ts` (scenario workflow class).

## Where it is used
- **Generate mode (workflow version)** – after `workflow_from_tstc`, before `specs_from_pom`.
- Downstream: `specs_from_pom` imports the Pages and Workflow classes to generate Playwright specs.

## Sample call

```bash
# Via orchestrator (recommended)
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Direct invocation
python -m src.pom_from_workflow \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts
```

