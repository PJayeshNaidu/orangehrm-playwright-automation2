# README_run_pipeline

**Program:** `run_pipeline.py` (root-level script)

Convenience wrapper to run multiple pipeline modes (Inspect → Model → Assert) sequentially for a scenario.

## What it does
- Orchestrates sequential execution of pipeline modes:
  - Mode 1: Inspect
  - Mode 2: Model
  - Mode 3: Assert
- Builds and executes `python -m src.e2e_orchestrator` commands for each mode.
- Passes common parameters (project, scenario, LLM config) to all modes.
- Passes mode-specific parameters:
  - `--llm` and `--llm-config` to Inspect, Model, Assert.
  - `--mcp-url` to Assert only (if provided).
- Allows specifying start and end steps to run a subset of modes.
- Stops on first failure (fail-fast behavior).
- Prints command being executed for each mode.

## Typical usage
- From repo root:
  - `python run_pipeline.py --scenario <suffix> [--project <project>] [--start <N>] [--end <M>] [--llm <provider>] [--llm-config <path>] [--mcp-url <url>]`

## Inputs
- `--scenario` (required) – Scenario suffix (e.g., `TransferFunds`).
- `--project` (optional) – Project name (default: `mss_banking_app`).
- `--start` (optional) – Start step index (1-3, default: 1).
- `--end` (optional) – End step index (1-3, default: 3).
- `--llm` (optional) – LLM provider (default: `openrouter`).
- `--llm-config` (optional) – Path to LLM config JSON (default: `config/llm_config.json`).
- `--mcp-url` (optional) – MCP server URL for Assert mode (default: disabled).

## Outputs
- Executes e2e_orchestrator for each mode in sequence.
- Console output from each mode.
- Exit code 0 if all modes succeed, non-zero on first failure.

## Where it is used
- **Convenience script** for running Inspect → Model → Assert in one command.
- Alternative to running `e2e_orchestrator` separately for each mode.
- Useful for batch processing or CI/CD pipelines.

## Sample call

```bash
# Run all three modes (Inspect → Model → Assert)
python run_pipeline.py --scenario TransferFunds

# Run with custom project and LLM
python run_pipeline.py \
  --scenario LoanReqApproval \
  --project mss_banking_app \
  --llm azure

# Run only Model and Assert (skip Inspect)
python run_pipeline.py \
  --scenario TransferFunds \
  --start 2 \
  --end 3

# Run with MCP enabled for Assert
python run_pipeline.py \
  --scenario TransferFunds \
  --mcp-url http://localhost:3000
```

## Notes
- This script does NOT include Learn, Generate, or Evolve modes.
- For Learn mode, use `e2e_orchestrator --mode Learn` directly.
- For Generate mode, use `e2e_orchestrator --mode Generate` or `e2e_workflow_orchestrator`.
- For Evolve mode, use `e2e_orchestrator --mode Evolve` directly.
- For the complete workflow including Generate, see `run_pipeline_workflow.py`.

