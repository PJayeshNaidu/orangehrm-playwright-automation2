# README_platform_setup

**Program:** `src.platform_setup`

Bootstraps the standard folder structure for a new project in the QE Scripts Generator platform.

## What it does
- Creates the complete directory structure expected by the Learn → Inspect → Model → Assert → Generate → Evolve pipeline.
- Creates the following subdirectories under `<project>`:
  - `functional/` – scenarios, business_rules, roles, app_flows
  - `raw_logs/` – Learn mode outputs (JSON logs, screenshots)
  - `config/` – alias_mapping.json and other configs
  - `locators/` – navigation_locator.json, slim_locator files
  - `tstc/` – test steps/cases (initial and enriched)
  - `global/` – merged knowledge (roles, business rules, locators, screens, reusable components)
  - `features/` – Gherkin feature files
  - `steps/` and `steps/support/` – Cucumber step definitions and support files
  - `specs/` – Playwright spec files
  - `workflows/` – workflow JSON files
  - `pom/` – Page Object Models (pages and workflows subdirectories)
  - `tests/` – test runner configs
  - `testdata/` – test data fixtures
  - `ui_components/` – reusable UI component wrappers
  - `utils/` – utility functions
- Idempotent: existing folders are left as-is, only missing folders are created.
- No files are created, only directories.

## Typical usage
- Direct (from repo root):
  - `python -m src.platform_setup --project <project_name>`
- Before running any pipeline modes for a new application.

## Inputs
- `--project <project_name>` – Project/application name (can be relative or absolute path).

## Outputs
- Complete directory structure under `<project>/`.
- Console output listing newly created directories.

## Where it is used
- **Initial setup** – before running Learn mode for a new application.
- Can be run manually or as part of onboarding scripts.
- Referenced in documentation as a prerequisite step.

## Sample call

```bash
# Create folder structure for a new project
python -m src.platform_setup --project mss_banking_app

# Create folder structure with absolute path
python -m src.platform_setup --project /path/to/my_app

# Re-run is safe (idempotent)
python -m src.platform_setup --project mss_banking_app
```

## Output example

```
[platform_setup] Project root: C:\mss-qe-scripts-generator-workflow\mss_banking_app
Created directories:
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\functional
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\functional\scenarios
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\functional\business_rules
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\functional\roles
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\functional\app_flows
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\raw_logs
  - C:\mss-qe-scripts-generator-workflow\mss_banking_app\config
  ...
```

