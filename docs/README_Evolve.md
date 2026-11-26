# Evolve Mode: Merge Scenario Artifacts into Global Knowledge

Run targeted merge steps to evolve your global project knowledge from a specific scenario’s outputs.

Evolve executes these merges in order:
1) merge_roles → global/roles_Global.md
2) merge_business_rules → global/business_rules_Global.md
3) merge_locators → global/navigation_locator.json

Each merge appends a per-scenario summary to <project>/global/merge_summary_<suffix>.md.

## Prerequisites
Have the scenario-specific files created under <project> (names depend on your <suffix>):
- Roles: functional/roles/roles_<suffix>.md
- Business rules: functional/business_rules/business_rules_<suffix>.md
- Locators: locators/navigation_locator_<suffix>.json

Note: If some inputs are missing, the merge step will simply have nothing to add. You can still run Evolve safely.

## Command
- python -m src.e2e_orchestrator --mode Evolve --project <project> --scenario-suffix <suffix> [--force-locators]

## Examples
- python -m src.e2e_orchestrator --mode Evolve --project banking_app --scenario-suffix s001
- python -m src.e2e_orchestrator --mode Evolve --project banking_app --scenario-suffix s002 --force-locators

## What Evolve does (details)

1) Roles
- Input: <project>/functional/roles/roles_<suffix>.md
- Output (merged): <project>/global/roles_Global.md
- Behavior: Role-aware merge. Collects permissions under each role heading and unions them. Falls back to de-dup of lines when headings aren’t present.

2) Business Rules
- Input: <project>/functional/business_rules/business_rules_<suffix>.md
- Output (merged): <project>/global/business_rules_Global.md
- Behavior: Appends non-duplicate lines to the global file.

3) Locators
- Input: <project>/locators/navigation_locator_<suffix>.json
- Output (merged): <project>/locators/navigation_locator.json
- Behavior: Adds missing pages/controls, reconciles differing locators.
  - Use --force-locators to overwrite conflicting global locators with the scenario value.
  - Without --force-locators, conflicting locators are logged to the per-scenario summary for review.

## Outputs and Reports
- Per-scenario summary is appended at: <project>/global/merge_summary_<suffix>.md
- Global targets updated:
  - global/roles_Global.md
  - global/business_rules_Global.md
  - global/navigation_locator.json

## Tips
- Evolve is idempotent: repeated runs won’t add duplicates.
- Run Evolve after generating or adjusting a scenario to keep global knowledge fresh.
- Use --force-locators cautiously; review conflicts in the summary if you choose not to force.

## Program documentation

- [merge_roles](programs/README_merge_roles.md)
- [merge_business_rules](programs/README_merge_business_rules.md)
- [merge_locators](programs/README_merge_locators.md)


