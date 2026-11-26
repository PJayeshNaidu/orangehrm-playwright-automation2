# Feature-Level Self-Healing Execution Agent - Implementation Plan

## 1. Objective

Add a standalone, opt-in execution agent to `qe_enhancements_bundle/` that:

1. Generates the target `.feature` file from the scenario workflow.
2. Executes that feature through the project's existing Cucumber runtime.
3. On a failure, records the complete evidence for that attempt.
4. Uses a narrowly scoped repair agent to modify **only the failing scenario/step area in that feature file**.
5. Re-runs beginning at the failed scenario, not the scenarios that already passed.
6. Repeats until the feature passes, the repair limit is reached, or the failure is not safely repairable.

This is deliberately a feature-file repair loop. It must not silently alter the workflow, locator JSON, Page Objects, generated step definitions, runtime engine, application data, or unrelated feature files.

## 2. Current Integration Points

The current Generate workflow already creates a feature at:

```text
<project>/features/tstc_enriched_<scenario>.feature
```

through `src.gherkin_from_workflow`. Project bootstrap creates the per-project `features/`, `reports/`, `src/steps/`, and Cucumber configuration files. The Cucumber configuration writes JSON results, so the new agent will invoke that existing runtime rather than create a second test runner.

The new files will be added to the distributable bundle so they can be copied into a base project with the rest of the enhancement bundle:

```text
qe_enhancements_bundle/
+-- run_feature_repair_agent.py     # New command-line orchestration script
+-- agent.md                        # Mandatory operating rules for the repair LLM
`-- README.md                       # Updated with installation and usage
```

`qe_enhancements_bundle/src/platform_setup.py` will also be updated so every newly bootstrapped project contains an `execution/` directory.

## 3. Command-Line Contract

The standalone script will be runnable from the repository root after the bundle is copied into place:

```powershell
python run_feature_repair_agent.py `
  --project restful_booker_app `
  --scenario ContactUs `
  --llm azure `
  --max-repairs 3
```

Required behavior and arguments:

| Argument | Purpose |
| --- | --- |
| `--project` | Project folder containing the generated artifacts and Cucumber configuration. |
| `--scenario` | Scenario suffix used to generate and locate `tstc_enriched_<scenario>.feature`. |
| `--llm` | LLM provider passed to the existing client (`azure`, `openai`, or configured provider). |
| `--max-repairs` | Maximum repair attempts for one feature; defaults to 3. |
| `--feature` | Optional explicit feature path; allows running a feature that does not follow the default generated name. |
| `--skip-generate` | Use an existing feature unchanged at the start of the run. The default is to regenerate it from the workflow. |
| `--dry-run` | Collect and parse an initial failure but do not call the repair LLM or write a repaired feature. |
| `--cucumber-args` | Optional, explicitly supplied additional Cucumber arguments. |

The command returns exit code `0` only when every selected scenario passes. It returns non-zero for initial generation errors, unrepaired test failures, unsafe repair proposals, invalid repaired Gherkin, or exhausted repair attempts.

## 4. Execution Algorithm

### 4.1 Prepare and generate

1. Resolve the project and target feature paths without assuming the current working directory.
2. Create `<project>/execution/` if it does not exist.
3. Unless `--skip-generate` is set, run the existing feature generator:

   ```text
   python -m src.gherkin_from_workflow
     --project <project>
     --scenario-suffix <scenario>
     --out <feature-path>
   ```

4. Validate that the generated file exists, is UTF-8 text, and contains a `Feature:` declaration and at least one executable `Scenario` or `Scenario Outline`.
5. Parse the feature into a stable scenario inventory: display name, line number, tags, and ordinal position.

### 4.2 Run an attempt

For each attempt, create an immutable attempt folder **before** starting Cucumber. Its name will be sortable and readable:

```text
<project>/execution/
`-- tstc_enriched_ContactUs_execution_001_20261125T143012Z/
```

The runner will execute Cucumber against only the target feature. It will configure the Cucumber JSON formatter to write inside this attempt's `reports/` directory, avoiding overwrites of the project's normal report.

Console output will be streamed live and simultaneously captured with timestamps. Process return code, command, start/end timestamps, feature checksum, and selected scenario scope will be written to `result.txt`.

### 4.3 Identify the precise failure

If the run fails, the script will determine the first unresolved failure using this precedence order:

1. Cucumber JSON result (`reports/cucumber.json`) - authoritative scenario, step, status, error message, and location when available.
2. Cucumber message/console output - used when no valid JSON report exists.
3. Process-level error classification - configuration, compilation, missing dependency, browser launch, or runner error when no individual Gherkin step was entered.

The failure record will include the failed scenario name/tag, failing step text and line, exception/stack trace, the immediately preceding and following feature steps, Cucumber exit code, and the report path.

### 4.4 Safely repair only the failing feature region

The repair agent will receive `agent.md` as its governing instruction plus a repair packet containing:

- the complete current feature text, with line numbers;
- exact failed scenario and step range;
- failure record and stack trace;
- the previous and next scenario/step context required to preserve flow;
- the allowed canonical Gherkin step vocabulary found in the project's `generic.steps.ts`;
- locator/workflow evidence needed only to resolve the failed step; and
- a unified-diff-only response schema.

The repair response will be accepted only if all of the following checks pass:

1. It is a syntactically valid unified diff that targets the one target `.feature` path.
2. It changes lines inside the failed scenario, plus the scenario's Examples table when the failed step uses an example value.
3. It does not rename/remove unrelated scenarios, alter tags outside the failed scenario, or change other files.
4. It preserves a valid Gherkin `Feature` document and at least one executable scenario.
5. It does not introduce unsupported or commented-out executable steps.
6. The patch has a real, bounded change; a no-op or broad rewrite is rejected.

The script will apply the accepted patch atomically: write a temporary copy, validate it, then replace only the target feature file. The feature before every attempted repair remains preserved in the attempt folder.

### 4.5 Resume correctly

After repair, the next Cucumber command will select the failed scenario only, using its stable name/tag derived from the freshly parsed repaired feature. Already passing scenarios are not rerun.

Cucumber and Playwright cannot safely resume midway through an individual Gherkin step because browser/world state is process-local. "Continue from where it stopped" therefore means **resume at the first failing scenario**; that scenario starts from its normal `Given` setup, then execution proceeds to later not-yet-completed scenarios only after it passes.

The script maintains a checkpoint manifest containing:

- feature checksum after each repair;
- passed scenario ordinals;
- current/failing scenario ordinal;
- repair count;
- command and outcome for each attempt.

When the repaired scenario passes, the runner advances to the next unpassed scenario. When a later scenario fails, it repeats the same evidence -> limited repair -> rerun loop. This makes execution deterministic and avoids masking a later failure by rerunning unrelated earlier scenarios.

## 5. Required Evidence Layout

Each execution attempt will have the following layout. Files are deliberately separate so a reviewer can inspect normal execution, failure evidence, and reports independently.

```text
<project>/execution/
`-- <feature_file_name>_execution_<number>_<UTC timestamp>/
    +-- feature_file_before_the_changes.feature
    +-- feature_file_after_the_changes.feature   # Present only after a repair is accepted
    +-- feature_file.patch                        # Accepted unified diff; absent for no repair
    +-- console.log                               # Complete terminal output for this attempt
    +-- failure.md                                # Separate human-readable failure record; absent on pass
    +-- failure.json                              # Structured equivalent for automation; absent on pass
    +-- result.txt                                # Command, timing, status, checkpoint, next action
    +-- manifest.json                             # Inputs, checksums, repair decision, artifact paths
    `-- reports/
        +-- cucumber.json                         # Cucumber result for this isolated attempt
        `-- ...                                   # Any additional Cucumber/Playwright evidence produced
```

`console.log` is the complete chronological output up to the end of that attempt. `failure.md` is the requested separate failure document and has this standard structure:

```markdown
# Failure: <feature> / <scenario>

- Attempt: <number>
- Run window: <UTC start> to <UTC end>
- Command: `<redacted command>`
- Exit code: <code>
- Failed Gherkin location: <line>

## Failing Step

```gherkin
<keyword and failing step>
```

## Error

```text
<Cucumber error and stack trace>
```

## Allowed Repair Scope

<line range, scenario title, and Examples-table rule>

## Repair Decision

<accepted/rejected/not attempted and reason>
```

Credentials, API keys, authorization headers, and values matching configured secret environment variable names will be redacted from logs, commands, prompts, and manifests.

## 6. `agent.md` Content and Rules

The new `qe_enhancements_bundle/agent.md` will tell the repair agent to:

1. Treat the current feature and reported first failure as the sole task.
2. Make the smallest possible Gherkin correction that resolves that failure.
3. Edit only the failed scenario, failed step, and its immediately associated Examples cells if applicable.
4. Preserve all other scenarios byte-for-byte where possible; never refactor, reformat globally, reorder scenarios, or broaden coverage.
5. Use only canonical step definitions verified in `generic.steps.ts`; do not invent a new step definition.
6. Prefer correcting feature semantics (wrong action, control name, page name, assertion, data placeholder, or unsupported syntax) over changing test infrastructure.
7. Return an exact unified diff plus a concise repair rationale in the required machine-readable response fields.
8. Refuse and mark `needs_human_review` when the root cause requires code, locator, application, test-data, environment, authentication, network, or step-definition changes.
9. Never delete a scenario, add an ignore/skip tag, weaken an assertion without evidence, or mark a failing action as a comment merely to obtain a pass.
10. Verify the repaired text remains valid Gherkin before returning it.

The agent will not receive repository-writing tools. The orchestration script is the only component allowed to apply an accepted one-file diff.

## 7. Failure Classification and Stopping Rules

| Classification | Automatic feature repair? | Result |
| --- | --- | --- |
| Unsupported/incorrect generated Gherkin step | Yes | Repair the failing step only. |
| Wrong generated page/control text with supporting locator evidence | Yes | Repair that step only. |
| Incorrect placeholder or Examples cell | Yes | Repair the related step/table cell only. |
| Gherkin parse error localized to one scenario | Yes | Repair that scenario only. |
| Missing Cucumber step definition | No | Preserve evidence and stop for human/code repair. |
| Locator/POM/runtime failure | No | Preserve evidence and stop; source is outside the feature. |
| Browser, environment, credentials, network, or application defect | No | Preserve evidence and stop. |
| Same failure fingerprint after a repair | No | Stop early to prevent a repair loop. |
| Repair limit reached | No | Stop with a clear exhausted-retries result. |

The feature remains at its latest accepted state; original and per-attempt pre-change copies make reversal straightforward. The script will never apply a speculative repair when evidence points outside the allowed feature scope.

## 8. Implementation Work Breakdown

1. Add `qe_enhancements_bundle/run_feature_repair_agent.py`.
   - Implement CLI parsing, path resolution, generation invocation, Cucumber subprocess execution, streaming/redacted logging, result parsing, checkpointing, and exit codes.
   - Keep standard-library process/file handling where possible; reuse the project LLM client rather than create a new provider stack.
2. Add `qe_enhancements_bundle/agent.md`.
   - Include the exact repair protocol, prohibited actions, input contract, output JSON/unified-diff schema, and human-review conditions above.
3. Add a small feature parser/validator inside the script or a tightly scoped helper module.
   - It must track scenarios, tags, line ranges, and Examples blocks accurately enough to enforce patch boundaries.
4. Add an LLM repair adapter.
   - Reuse `src._llm_client_impl` configuration and secret handling.
   - Require structured output: decision, failure classification, unified diff, changed line ranges, and rationale.
5. Add report isolation.
   - Ensure every Cucumber invocation writes JSON/report assets under its own attempt directory, never to a shared `reports/` location.
6. Update `qe_enhancements_bundle/src/platform_setup.py`.
   - Add `execution` to the default project structure.
7. Update `qe_enhancements_bundle/README.md`.
   - Document required environment variables, copy/install location, command examples, resume semantics, the artifact layout, and limitations.
8. Add focused automated tests under the bundle (or the repository test convention) for parser, artifact creation, redaction, patch-scope validation, and resume sequencing.

## 9. Verification Plan

Before delivery, validate the implementation with controlled local fixtures; no real application repair should be needed for unit-level checks.

1. **Happy path:** generated valid feature passes; assert one attempt folder, `console.log`, `result.txt`, report, and no `failure.*` files.
2. **Repairable failure:** fixture emits a known failing step; mock LLM returns a one-line in-scope diff; assert original feature snapshot, patch, repaired copy, failure artifacts, successful rerun, and correct next-scenario execution.
3. **Out-of-scope patch:** mock LLM changes a second scenario or another file; assert rejection, unchanged feature, captured failure record, and non-zero exit.
4. **Repeated failure:** return the same failure fingerprint after accepted repair; assert loop stops before the repair limit.
5. **Infrastructure failure:** simulate an undefined step or browser launch error; assert zero LLM repair calls and a human-review result.
6. **Scenario-outline repair:** change only a related Examples cell; assert it is accepted and other rows/scenarios stay unchanged.
7. **Resume behavior:** a three-scenario fixture where scenario 2 fails once; assert scenario 1 runs once, scenario 2 reruns after repair, then scenario 3 runs.
8. **Secret safety:** inject a known fake secret into console text; assert it is redacted from all persisted artifacts.

## 10. Acceptance Criteria

The work is complete when a user can run one command against a project/scenario and the system:

- creates the current `.feature` file before execution;
- persists one clean, timestamped evidence directory for every test attempt;
- stores full console output and a separate, structured failure document on every failure;
- changes only the reported feature's failing scenario/step area when a repair is safe;
- resumes at the failed scenario and then continues forward through remaining scenarios;
- never silently changes other files or bypasses failures; and
- stops with actionable evidence when the defect lies outside feature-file scope.

## 11. Deliberate Non-Goals

The first version will not auto-edit Page Objects, step definitions, locators, workflow JSON, application source, credentials, or infrastructure. Those can be proposed in failure evidence for a human, but automated mutation is expressly excluded so the self-healing behavior stays narrow, auditable, and safe.
