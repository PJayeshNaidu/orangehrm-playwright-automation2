# README_run_pipeline_workflow

**Program:** `run_pipeline_workflow.py` (root-level script)

Convenience wrapper to run the complete pipeline (Inspect → Model → Assert → Generate → Evolve) using the workflow-based Generate orchestrator.

## What it does
- Orchestrates sequential execution of all pipeline modes:
  - Mode 1: Inspect
  - Mode 2: Model
  - Mode 3: Assert
  - Mode 4: Generate (using `e2e_workflow_orchestrator`)
  - Mode 5: Evolve
- Builds and executes commands for each mode:
  - Modes 1-3, 5: `python -m src.e2e_orchestrator --mode <mode>`
  - Mode 4: `python -m src.e2e_workflow_orchestrator` (workflow-based Generate)
- Passes common parameters (project, scenario, LLM config) to all modes.
- Passes mode-specific parameters:
  - `--llm` and `--llm-config` to Inspect, Model, Assert, Generate.
  - `--mcp-url` to Assert only (if provided).
  - `--ts` to Generate only (if provided).
- Allows specifying start and end steps to run a subset of modes.
- Stops on first failure (fail-fast behavior).
- Prints command being executed for each mode.

## Typical usage
- From repo root:
  - `python run_pipeline_workflow.py --scenario <suffix> [--project <project>] [--start <N>] [--end <M>] [--llm <provider>] [--llm-config <path>] [--mcp-url <url>] [--ts]`

## Inputs
- `--scenario` (required) – Scenario suffix (e.g., `TransferFunds`).
- `--project` (optional) – Project name (default: `mss_banking_app`).
- `--start` (optional) – Start step index (1-5, default: 1).
- `--end` (optional) – End step index (1-5, default: 5).
- `--llm` (optional) – LLM provider (default: `openrouter`).
- `--llm-config` (optional) – Path to LLM config JSON (default: `config/llm_config.json`).
- `--mcp-url` (optional) – MCP server URL for Assert mode (default: disabled).
- `--ts` (optional) – Generate TypeScript in Generate mode.

## Outputs
- Executes orchestrator for each mode in sequence.
- Console output from each mode.
- Exit code 0 if all modes succeed, non-zero on first failure.

## Where it is used
- **Complete pipeline execution** for a scenario using the workflow-based Generate approach.
- Alternative to running each mode separately.
- Useful for batch processing, CI/CD pipelines, or end-to-end validation.

## Sample call

```bash
# Run complete pipeline (Inspect → Model → Assert → Generate → Evolve)
python run_pipeline_workflow.py --scenario TransferFunds --ts

# Run with custom project and LLM
python run_pipeline_workflow.py \
  --scenario LoanReqApproval \
  --project mss_banking_app \
  --llm azure \
  --ts

# Run only Generate and Evolve (skip Inspect, Model, Assert)
python run_pipeline_workflow.py \
  --scenario TransferFunds \
  --start 4 \
  --end 5 \
  --ts

# Run with MCP enabled for Assert
python run_pipeline_workflow.py \
  --scenario TransferFunds \
  --mcp-url http://localhost:3000 \
  --ts

# Run only Inspect, Model, Assert (skip Generate and Evolve)
python run_pipeline_workflow.py \
  --scenario TransferFunds \
  --start 1 \
  --end 3
```

## Notes
- This script uses the **workflow-based Generate orchestrator** (`e2e_workflow_orchestrator`).
- For the standard Generate pipeline, use `run_pipeline.py` (which doesn't include Generate or Evolve).
- Learn mode is NOT included in this script; run it separately with `e2e_orchestrator --mode Learn`.
- The workflow-based approach generates POMs and specs from workflow JSON for better structure.

