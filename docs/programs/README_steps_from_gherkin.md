# README_steps_from_gherkin

**Program:** `src.steps_from_gherkin`

Generates atomic Cucumber step definitions from Gherkin feature files, using POM Pages and Workflow JSON as context.

## What it does
- Reads:
  - Gherkin feature file (`<project>/features/tstc_enriched_<suffix>.feature`).
  - Workflow JSON (`<project>/pom/workflows/<suffix>.workflow.json`) as fallback context.
  - Optional: LLM configuration for refinement.
- Generates TypeScript/JavaScript step definitions:
  - Atomic step patterns for Given/When/Then/And/But.
  - Imports Pages registry from `../pom/pages`.
  - Uses generic dynamic methods from BasePage:
    - `click(control: string)`
    - `fill(control: string, value: string)`
    - `select(control: string, value: string)`
    - `navigate()`
    - `expect_visible(control?: string)`
    - `expect_contains_text(control: string, expected?: string)`
    - `expect_error_message(control?: string)`
    - `expect_validation_success(control?: string)`
- Optionally uses LLM for step refinement (when `--llm` is provided).
- Falls back to deterministic template generation if LLM is not available.

## Typical usage
- Direct:
  - `python -m src.steps_from_gherkin --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/features/tstc_enriched_<suffix>.feature` (from `gherkin_from_tstc`).
- `<project>/pom/workflows/<suffix>.workflow.json` (from `workflow_from_tstc`).
- `<project>/pom/pages/` (from `pom_from_workflow`).

## Outputs
- `<project>/steps/steps.generated.[js|ts]` (Cucumber step definitions).

## Where it is used
- **Generate mode (workflow version)** – after `testdata_binder`, creates Cucumber step definitions.
- Downstream: Step definitions are used by Cucumber runner to execute feature files.

## Sample call

```bash
# Via orchestrator (recommended)
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Direct invocation
python -m src.steps_from_gherkin \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts
```

