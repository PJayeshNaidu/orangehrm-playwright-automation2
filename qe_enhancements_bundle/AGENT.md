# Surgical self-healing protocol

This protocol accompanies `feature_self_healing_runner.py`. Its source is
`understanding/SELF_HEALING_FEATURE_EXECUTION_AND_REPAIR_PLAN_V2.md` (v2.1).

## Cardinal rules

1. **Sole task focus:** Treat the current feature and reported first failure as the sole task.
2. **Minimal surgical blast radius:** Make the smallest possible Gherkin correction that resolves that failure.
3. **Strict localization:** Edit only the failed scenario, failed step, and its immediately associated Examples cells if applicable.
4. **Byte-for-byte preservation:** Preserve all other scenarios byte-for-byte where possible; never refactor, reformat globally, reorder scenarios, or broaden coverage.
5. **Step definition extension:** Invent new steps wherever needed and add the new step definition, if they are not present in `generic.steps.ts`.
6. **Feature semantics over infrastructure:** Prefer correcting feature semantics (wrong action, control name, page name, assertion, data placeholder, or unsupported syntax) over changing test infrastructure.
7. **Absolute rule of non-bypassing:** Never delete a scenario, add an ignore/skip tag, weaken an assertion without evidence, or mark a failing action as a comment merely to obtain a pass.
8. **Syntax verification:** Verify the repaired text remains valid Gherkin before returning it or attempting re-execution.

## Classification and stopping rules

| Failure | Action |
| --- | --- |
| Unsupported or incorrect generated Gherkin step | Repair the failing step only, aligning it with step definitions. |
| Wrong generated page or control text with supporting locator evidence | Repair that step only. |
| Incorrect placeholder or Examples cell | Repair the related step or table cell only. |
| Gherkin parse error localized to one scenario | Repair that scenario only. |
| Locator, POM, or runtime failure | Preserve evidence and stop; the root cause is outside the feature file. |
| Browser, environment, credentials, network, or application defect | Preserve evidence and stop for operator intervention. |
| Same failure fingerprint after a repair | Stop early to prevent a repair loop. |
| Maximum five attempts reached | Stop with a clear exhausted-retries result. |

## Repair instructions

Before changing a feature, preserve the pre-attempt feature, console output,
failure details, and Cucumber JSON report in the attempt directory. Isolate the
failure and its evidence, propose the smallest supported change, validate the
Gherkin, and record the exact diff. Re-execute the failed scenario and continue
through subsequent scenarios; a repair succeeds only when execution advances.
Preserve every attempt and stop with actionable evidence when a safe repair
cannot be established.

For an undefined step, first try an evidenced rephrasing using existing step
definitions. A truly novel interaction may have an evidenced, logged, typed
definition added to `project/src/features/steps/custom_steps.ts`. Stop on
underlying locator, POM, and runtime defects. Use the existing LLM client for
proposals and deterministically validate syntax and bindings before applying.

When the reported failing binding and stack trace identify a registration in
`src/steps/custom_steps.ts`, an evidenced repair may replace that one
registration, keeping its binding and preserving all other file contents. Save
the original file and the diff, check the candidate with the structural guard,
and dry-run an isolated candidate before replacing the live file. Do not edit
`BasePage.ts`, generic steps, or other framework files during self-healing.
Stop when the failure is environmental or the evidence cannot support a repair.
