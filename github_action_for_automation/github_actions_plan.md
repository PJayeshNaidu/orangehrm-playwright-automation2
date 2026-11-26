# GitHub Actions automation plan

This document records the priorities, explanations, and approved plans agreed during our discussion. It covers parallel test execution, HTML reporting, Cucumber reporting, screenshots on failure, headless execution, and cross-browser testing for the repository described in [FRAMEWORK.md](../understanding/FRAMEWORK.md).

Status: planning only. No workflow, runner changes, dependency installation, or browser execution has been implemented as part of this plan.

The target framework uses `recorded_journey_pipeline.py` and reviewed scenario bundles. That pipeline and its review tools are not present in this checkout, so their exact options and reporting behavior must be inspected in the target repository before implementation. The framework document is stored here under `understanding/`; its target repository layout places it under `docs/`.

The agreed priority order is:

| Priority | Requirement | Purpose | Current scope |
|---|---|---|---|
| 1 | Parallel execution | Reduce elapsed execution time by running independent journeys simultaneously | Included |
| 2 | HTML report | Provide readable execution results | Included |
| 3 | Cucumber report | Show feature, scenario, and step results, with structured result files | Included |
| 4 | Screenshot on failure | Capture visual evidence for failed browser tests | Included |
| 5 | Headless execution | Run browsers without visible windows | Included |
| 6 | Cross-browser testing | Check behavior in the required browser profiles | Included |

HTML and Cucumber reporting overlap. A Cucumber HTML report provides readable results and Cucumber-specific detail. We will also retain the Cucumber JSON and provide an overall HTML index linking the individual reports. One test execution supplies both reporting requirements.

**What the original request means.** GitHub Actions is the automation service that starts and coordinates the work. A workflow is the overall process, a job is a group of tasks, a runner is the machine executing a job, and a step is an individual task. Your existing framework performs the actual tests. Files saved after execution are called artifacts.

Parallel execution means independent tests overlap in time. Cross-browser testing determines which browsers execute them. Headless execution determines whether a browser displays a window. Screenshots capture visual evidence. HTML reports present results for people; Cucumber reports organize execution results around features, scenarios, and steps.

**How the plan developed.** We first discussed the six requirements in general. After setting the priorities, we proposed a pilot with two independent journeys in parallel, a serial baseline, isolated sessions and data, accurate failure status, and preserved results.

The first source inspection considered the existing `engine/runner/cucumber_runner_from_plan.js` and `engine/runner/playwright_runner_from_plan.ts`. Those runners use scenario chains, and both currently select the first chain in a plan. The earlier plan therefore proposed one independent chain per job. Changing Playwright's worker setting would not parallelize those custom runners.

The subsequent FRAMEWORK.md request changed the execution target to the documented recorded-journey framework. The current plan executes complete `refined/` bundles through `recorded_journey_pipeline.py`. The earlier first-chain limitation belongs to the earlier runner approach and must not be assumed to apply to this target framework. The useful decisions retained from that plan are the two-job pilot, complete journeys as the unit of work, a serial baseline, isolation, and failure evidence.

The initial documented scope covered priorities one through three. The approved extension adds detailed plans for priorities four through six and assigns cross-browser testing priority six. These additions use the same workflow, runner, readiness checks, and evidence lifecycle. The framework already documents a failure screenshot when available and a `--headless` option; inspect and extend those existing capabilities. Browser selection and its configuration path must be verified in the target implementation.

No plan can anticipate every application or machine failure. Handle the known cases described below and make unexpected failures produce an accurate status, a clear explanation, and whatever evidence remains available. A terminated machine cannot guarantee final screenshot capture, cleanup, or artifact upload.

**The framework's repository layout.** The relevant structure is:

```text
repository/
|-- recorded_journey_pipeline.py
|-- package.json
|-- package-lock.json
|-- dev_scn_logs/
|   `-- PS_01/
|       |-- inputs/
|       |-- generated/
|       |-- refined/
|       |   |-- features/recorded_journey.feature
|       |   |-- support/recorded_journey.steps.ts
|       |   |-- locators.json
|       |   |-- cucumber.js
|       |   |-- tsconfig.json
|       |   |-- testdata/files/
|       |   |-- validation/
|       |   `-- reports/
|       |-- execution/
|       `-- manifest.json
|-- par_scn_logs/
|   `-- PS_02/
|       `-- same scenario structure
|-- tools/review/
|   |-- validate_journey.py
|   |-- journey_static_check.js
|   `-- knowledge.py
|-- tests/
|-- docs/
|   `-- FRAMEWORK.md
`-- validation/knowledge.sqlite
```

The four scenario stages have separate responsibilities:

| Location | Responsibility | CI treatment |
|---|---|---|
| `inputs/` | Original recording, source reports, and associated evidence | Preserve and use for provenance and review validation |
| `generated/` | Initial generated runnable bundle | Preserve as the baseline |
| `refined/` | Reviewed and subsequently repaired runnable bundle | Execute this complete bundle |
| `execution/` | Evidence for each execution attempt | Preserve every attempt separately |
| `manifest.json` | Contributor-maintained provenance and stage record | Retain with the relevant evidence; it is not a new runner dependency |

Environment and scenario together identify a journey. Dev `PS_02` and Parity `PS_02` remain separate throughout selection, execution, storage, and reporting. Use canonical environment folders. The documented Windows junctions, hard links, and legacy default paths are compatibility arrangements and are not required CI inputs.

With cross-browser execution, one job represents an approved environment, scenario, and browser-profile combination. Record execution mode and runner OS as part of that execution's identity. Include these dimensions when selecting data, preserving evidence, and collecting reports. Keep the generator's internal bundle filenames unchanged.

The framework's lifecycle remains recording evidence, generation, review and refinement, then execution and evidence-backed repair. CI will execute approved bundles through the existing runner. It will not regenerate a refined bundle just to rerun it. Failures return to the documented review and repair process; a failed CI run does not start an automatic agent repair loop.

The implementation plan is as follows.

1. **Choose a small pilot and define independence.**

   Select one environment and two complete journeys for the initial version. Keep one browser, using the Firefox setup documented by the framework.

   A journey must start from a fresh browser session with its own required setup. Login, navigation, data entry, upload, and submission steps inside that journey retain their required order.

   Check whether the selected journeys modify the same account, record, upload destination, or unique identifier. Provide separate data or run conflicting work sequentially. Separate browser sessions alone do not isolate application data.

   Output: two reviewed journeys that can safely run independently. Scenario names in this document are examples, not declarations of readiness.

2. **Make the required assets available to the runner.**

   A refined bundle needs its matching feature, support definitions, locators, configuration, and fixtures. The validator also needs the selected source evidence and review artifacts.

   FRAMEWORK.md says client inputs, generated data, execution evidence, and local knowledge may remain ignored by Git. A checkout alone may therefore be insufficient. Choose an approved private source for the versioned assets or a controlled runner workspace, and verify their hashes against the saved review.

   Install dependencies from the committed lockfile. Do not rely on a developer's local `node_modules`, browser installation, absolute paths, or compatibility junctions.

   Output: a defined, reproducible source for every file needed to validate and execute the pilot.

3. **Create a manually triggered workflow.**

   Initially, start execution through GitHub's Actions tab. The inputs should select an approved environment and an explicit list of scenarios. Add browser-profile and execution-mode selection as milestones five and six are introduced; the first pilot uses Firefox.

   Map environment names to `dev_scn_logs/` or `par_scn_logs/`. Validate scenario names, reject duplicate selections, and ensure each selected path remains within the intended environment folder. Start with a maximum of two concurrent jobs.

   Keep a visible record of every requested scenario. A missing or blocked scenario must appear as an unsuccessful selection or job outcome, rather than disappearing from the run.

   Output: a predictable workflow selection mechanism. Add automatic triggers after the pilot is reliable.

4. **Prepare an appropriate execution machine.**

   Start with Windows and PowerShell to match the guide. Set up compatible, pinned Python and Node.js versions, install Node dependencies, and install the required Firefox browser. The guide describes Python tooling as using the standard library; verify that in the target repository.

   Confirm application access before running tests. A GitHub-hosted runner is suitable when it can reach the application. A private application may require a company runner or configured private connectivity. Self-hosted execution needs enough runner capacity for simultaneous jobs, with separate workspaces.

   Supply required credentials through the job's execution environment. They must reach the shell that launches the Python CLI.

   Check browser display behavior. If Linux is selected, headed execution requires a virtual display; the framework also documents an existing `--headless` option. Resolve launch requirements for the pilot, then standardize headless execution in milestone five. Install and validate the browser required by each selected profile as milestone six expands coverage.

   Output: one scenario can launch its browser and reach the correct application environment from CI.

5. **Enforce the existing readiness checks.**

   Each selected scenario must pass the documented checks before browser execution: required files and fixtures exist, the JavaScript static checker passes, TypeScript compiles, and `validate_journey.py` accepts the current semantic review.

   The final review must return `preexecution_reviewed` with exit code zero. An inventory exit code of two means findings remain; it is not permission to execute. Changed evidence or reviewed files can invalidate the saved review.

   Unresolved operator checkpoints, including manual OTP boundaries, remain blocked under the documented validator. Report the reason clearly. CI consumes the saved semantic review; review and refinement remain part of scenario preparation.

   The validator writes to local review history by default. Parallel jobs need isolated copies of that history. Do not have separate jobs write concurrently to one shared SQLite file or treat uploaded copies as an automatically merged knowledge store.

   Output: a current readiness decision for each selected journey.

6. **Establish a sequential baseline.**

   Run the selected journeys sequentially in CI before enabling parallel execution. Invoke the existing `recorded_journey_pipeline.py run` entry point with the appropriate refined bundle through `--out`.

   Record the executed scenarios and example rows, results, browser profile and version, execution mode, execution durations, and total workflow duration. This proves the setup works and gives us a comparison for parallel execution.

   Output: a reproducible baseline with no interactive menu prompts or developer-specific paths.

7. **Enable parallel scenario jobs.**

   Use a GitHub Actions matrix, which creates jobs from the selected scenario list. Each job owns an isolated copy of one complete environment/scenario/refined bundle and a separate browser session. Begin with `max-parallel` set to two, subject to runner availability. In milestone six, expand the matrix to approved scenario/browser-profile combinations while retaining that limit initially.

   For example, with three eligible Parity scenarios on Firefox, two jobs start together and the third begins when capacity becomes available. Each journey executes once in its assigned job. In the expanded matrix, each approved scenario/browser-profile combination executes once. Steps inside a dependent journey remain sequential.

   Do not introduce scenario-level Cucumber workers or Playwright Test sharding as part of this pilot. The initial parallelism is between complete reviewed journeys.

   Protect state-changing work from conflicting executions across separate workflow runs as well. The per-workflow parallel limit does not control other workflow runs. Use suitable concurrency groups where shared resources require serialization, and avoid automatically cancelling a submission in progress without a known recovery procedure. Group by the actual shared resource when necessary: different browser jobs can still collide on the same application account or record.

   Output: independent jobs overlap in time while preserving each journey's behavior.

8. **Preserve each execution attempt.**

   Before execution, create a unique attempt identifier using the GitHub run identity, rerun attempt, browser profile, mode, and job identity. Job identity must distinguish any selected OS variants as well. Snapshot the exact refined bundle and retain its relevant hashes. Preserve prior reports, then start the active reports directory without stale results.

   Capture the command, console output, and original execution exit code. After execution, copy the current reports into the attempt folder before another run can overwrite them.

   The proposed layout is:

   ```text
   par_scn_logs/PS_02/
     execution/
       <run-id>-<attempt>-<browser-profile>-<mode>-<job-id>/
         bundle-before/
         console.log
         result.txt
         run-metadata.json
         reports/
           cucumber.json
           cucumber.html
           screenshots/
             <scenario-example-step-id>-<failure-phase>.png
   ```

   Retain existing screenshots during the initial milestones and strengthen capture in milestone four. Record whether evidence belongs to the current attempt; a file's presence alone does not establish that. The proposed `run-metadata.json` records environment, scenario, commit, run and review identities, reviewed bundle hashes, requested and actual browser profiles, browser version, mode, runner OS, viewport, timestamps, and outcome. Record reasons for missing screenshots or reports. Do not put credentials or sensitive URL parameters in this metadata. Manifest updates and new execution evidence can be retained in the job artifacts without automatically committing them to the repository.

   Output: traceable evidence for every attempt, including unsuccessful attempts.

9. **Produce HTML and Cucumber output from the same run.**

   Extend the existing Cucumber reporting configuration so execution produces readable HTML and structured JSON. Inspect the installed Cucumber version and the Python runner's command construction first, because command-line formatter options may affect configuration behavior.

   Keep the existing runner as the execution entry point. Apply reusable configuration changes through the existing pipeline's configuration emission and the affected saved bundle configurations. Refresh review where the changes affect reviewed files. Preserve the generated baseline and avoid regenerating the whole refined bundle to synchronize a setting.

   The reporting outputs have these roles:

   | File | Meaning |
   |---|---|
   | `inputs/report.html` or `inputs/report.json` | Original evidence used during review |
   | `refined/report.json` | Generation summary, not an execution result |
   | `refined/reports/cucumber.json` | Structured results from execution |
   | `refined/reports/cucumber.html` | Readable Cucumber execution report, proposed addition |
   | `execution/<attempt-id>/reports/` | Preserved reports for one particular attempt |

   The HTML report should expose features, scenarios, steps, failures, and timings supported by the installed formatter. The JSON retains the underlying execution detail for processing and investigation. Attach screenshots to the corresponding Cucumber result in milestone four, and verify image rendering in the installed formatter. Record browser, mode, and attempt identity alongside both outputs. Cucumber runs the tests here; Playwright provides browser automation, so the reporting plan uses Cucumber's results.

   Output: both reporting formats identify the same execution attempt and agree on its results.

10. **Collect an overall HTML report and downloadable artifacts.**

    After scenario jobs finish, a final reporting job gathers their outcome records and available reports. It creates an HTML index linking each journey's detailed Cucumber HTML report, grouped by environment, scenario, browser profile, and execution mode.

    The index should show the run identity, scenario outcome, browser and version, mode, available counts and duration, evidence availability, and links to detailed results or validation findings. It must include requested combinations that were blocked before execution or failed during setup. Compare the planned combination list with the results received; missing results represent incomplete execution and must remain visible. An overall index is sufficient for the first version; a single merged step-by-step report is optional later work.

    Preserve relative links and report assets when collecting the files. Keep original per-combination JSON reports under separate paths; do not overwrite files merely because every bundle uses the filename `cucumber.json`. The same scenario on different browsers represents separate executions. Report both logical scenario coverage and the number of executed combinations without accidentally collapsing or double-counting them.

    Save approved outputs as uniquely named GitHub artifacts and provide a concise GitHub job summary. Uploading HTML creates downloadable files; publishing a hosted website is a separate decision. Store sensitive evidence only in approved private locations.

    Output: one place to find all results, with each scenario's original report preserved.

11. **Keep failure status accurate.**

    Disable matrix fail-fast for the pilot so an independent job can finish after another fails. Preserve available evidence and build the overall report even when execution is unsuccessful.

    Capture the test exit code before report copying or uploading, then preserve that outcome in the job status. A successful reporting step must not turn a failed test run into a successful workflow.

    Use clear outcome descriptions:

    | Outcome | Meaning |
    |---|---|
    | Passed | A fresh, uninterrupted execution satisfied the required terminal assertions |
    | Failed | Execution started and reported an unsuccessful test result |
    | Blocked before execution | Review or another required prerequisite prevented execution |
    | Setup or infrastructure error | Dependencies, browser launch, application access, or required output failed |
    | Cancelled or incomplete | Execution did not finish; no complete pass is established |

    Zero executed tests or a missing expected execution report must not count as a pass. A required blocked scenario or unsuccessful required browser combination makes the overall run unsuccessful. Preserve the original execution outcome separately if screenshot capture, report collection, or artifact upload fails. Evidence-upload retries may be safe; they must not automatically rerun a registration or submission.

    The framework distinguishes operator input, application blockers, and test defects. Retain that distinction in recorded findings. Reaching an OTP checkpoint, skipping steps, or succeeding through a diagnostic continuation does not establish an end-to-end pass.

    Output: GitHub status and the reports accurately describe what happened.

12. **Verify correctness, then enable automatic triggers.**

    Compare the parallel run with the sequential baseline. Confirm the same intended scenarios and example rows execute, with no missing or duplicate assignments. As browser coverage expands, compare each requested profile against its intended coverage and compare total execution counts against the approved matrix. Verify overlapping job times, preserved internal order, isolated sessions and data, and report links that work after artifact download.

    Validate a controlled failure to confirm that the failed job remains unsuccessful, the other job finishes, and available reports are retained. Check missing input, stale review, blocked checkpoint, and missing-report handling through appropriate offline checks where possible.

    Measure both execution time and complete workflow time. For illustration, journeys taking ten and eight minutes take approximately eighteen minutes sequentially and could approach ten minutes in parallel before setup and scheduling overhead. This is an example, not a promised improvement. Additional jobs repeat setup and consume runner capacity.

    Do not automatically retry registrations, submissions, or other state-changing journeys. Follow the framework's repair, review, and safe fresh-replay procedure.

    Once manual execution is reliable, enable the agreed pull-request or scheduled triggers. The target branches, schedule, and approved scenario set still need to be established.

    Output: a reliable workflow with measured behavior and clear operating instructions.

13. **Capture failure screenshots reliably: priority four.**

    The intended sequence is: a step fails, capture the relevant page, attach the image to the Cucumber result, preserve it with the execution attempt, then close the browser. Capture before navigation, logout, or cleanup changes the failing state.

    Inspect and reuse the existing failure-capture code. Use the installed Cucumber version's step and scenario hooks where appropriate, with a scenario-level fallback for failures not captured at step level. Avoid duplicate images for the same event. Keep asynchronous capture and attachment within the supported hook lifecycle and await completion before cleanup.

    Capture the current viewport first. Optionally capture a full-page image if useful and possible within a short, configurable deadline. The viewport image remains the primary evidence if full-page capture fails. Identify the scenario, example row, failed step or hook, browser, mode, page, and attempt; add a capture sequence or page suffix when one failure produces several images.

    Save the image and attach image data to the corresponding Cucumber result using the supported attachment API. Confirm that the HTML formatter renders it and that preserved artifact links remain valid. A local file path alone is insufficient to prove an image is attached to a report.

    Handle these cases explicitly:

    | Situation | Planned handling |
    |---|---|
    | Assertion or browser action fails | Capture immediately before another action changes the page |
    | Setup fails after a page opens | Capture the available page and label the image as a setup failure |
    | Failure occurs before a browser or page exists | Record that no page was created and preserve the setup error |
    | Browser crashes or disconnects | Preserve the crash error and available logs; record that screenshot capture was impossible |
    | Page closes unexpectedly | Identify the closed page; label any other page image as supplementary evidence |
    | Journey uses popups or multiple tabs | Track the page used by the failed action and label additional useful pages separately |
    | Failure occurs inside an iframe | Capture the containing page and identify the failed frame/action |
    | Screenshot capture times out or fails | Record the capture error separately and retain the original test failure |
    | Page is very large or endlessly scrolling | Keep the viewport image and bound the full-page attempt |
    | Cleanup fails after otherwise successful steps | Report the cleanup failure and capture before closure when possible |
    | Step is undefined/pending or execution is blocked by review | Report the actual condition; absence of a screenshot must not produce a pass |
    | Runner is forcibly terminated | Mark execution incomplete when detectable; final hooks and uploads cannot be guaranteed |

    Protect sensitive information using the approved capture and storage policy. Mask known sensitive fields in screenshot output where supported; log masking does not redact image pixels. Do not alter business data or the page's functional state just to obtain an image. If masking cannot be trusted, use the agreed restricted-storage or evidence-withholding policy and explain the limitation. Record enough safe context to diagnose the failure without copying credentials or OTP values into filenames, metadata, or reports.

    A failed screenshot must not replace the original failure or cause an unbounded wait. Preserve the test outcome and evidence outcome separately. A failure screenshot records runtime state; it does not itself establish the defect's cause.

    Output: failed browser executions have correctly associated visual evidence when capture is possible, with an explicit explanation when it is unavailable.

14. **Standardize headless execution: priority five.**

    The intended behavior is that CI runs the same reviewed journey without a visible browser window, preserving its assertions, screenshots, and reports. Use and inspect the framework's existing `--headless` option throughout the launch path. `CI=true` alone must not be assumed to override runtime code that explicitly launches a headed browser.

    Adopt these settings once milestone five is validated:

    | Setting | Planned behavior |
    |---|---|
    | CI execution mode | Headless by default |
    | Debugging mode | Explicit headed selection through the existing launch path |
    | Viewport | Fixed, reviewed dimensions appropriate to the scenario |
    | Locale and timezone | Explicit values appropriate to the environment and test data |
    | Browser profile and version | Recorded with every attempt |
    | Screenshots | Supported in both modes |
    | Automatic headed fallback | Disabled; preserve the outcome from the requested mode |

    Define one configuration-resolution rule for workflow inputs, command-line settings, and saved defaults. Validate values and record the resolved configuration. Parse booleans explicitly so text such as `false` cannot be treated as enabled merely because the string is nonempty. Ensure main and auxiliary browser launches use the intended configuration.

    Handle these cases explicitly:

    | Situation | Planned handling |
    |---|---|
    | Responsive layout changes unexpectedly | Fix viewport and device settings and test the intended layout |
    | Different fonts change element positions | Install consistent fonts and record runner OS |
    | Animation or rendering timing differs | Use bounded waits for the required application state rather than arbitrary delays |
    | Journey depends on hover, focus, or keyboard interaction | Perform the required actions explicitly through browser automation |
    | Upload or download flow relies on desktop dialogs | Use supported browser file APIs and verify application state or resulting files |
    | Permissions, clipboard, camera, or similar capabilities are required | Define approved capabilities and check browser support before execution |
    | Login, SSO, certificates, proxy, or network access differs in CI | Identify and resolve the specific prerequisite without concealing the failure |
    | Manual OTP or CAPTCHA prevents unattended execution | Retain the documented blocker and use an approved test arrangement |
    | Browser works locally but fails on the runner | Check browser binaries, system dependencies, permissions, and resources |
    | Headed diagnosis succeeds after headless execution failed | Preserve both attempts; diagnostic success does not erase the original failure |

    Linux headed diagnosis requires a display service such as Xvfb. Headless mode avoids the display requirement but still requires browser and system dependencies. Browser-native dialogs or operating-system UI may not appear in page screenshots; preserve the related event/error details and verify the supported interaction path.

    Compare a representative journey in headed and headless modes with equivalent reviewed data and settings before broad rollout. Compare business outcomes and executed coverage; screenshots need not be pixel-identical. Keep the existing readiness gate and submission-safety rules in both modes.

    Output: a consistent, explicit headless CI configuration, with reproducible headed diagnosis and unchanged business assertions.

15. **Expand browser coverage: priority six.**

    A browser profile names the exact browser family or channel requested. Select coverage according to the product's supported-browser policy. The available profile choices should be labelled accurately:

    | Profile | Coverage claim |
    |---|---|
    | Playwright Firefox | Playwright's supported Firefox build |
    | Playwright Chromium | Chromium engine coverage |
    | Google Chrome channel | The selected installed Chrome channel |
    | Microsoft Edge channel | The selected installed Edge channel |
    | Playwright WebKit | WebKit engine coverage |

    Chromium results do not establish branded Chrome or Edge coverage. Playwright WebKit is not the installed Safari browser, so label those results WebKit rather than claiming actual Safari testing. Playwright browser binaries must match the installed Playwright version. Verify supported browser/OS combinations against the version used by the target repository.

    Begin with the established Firefox path, add Chromium, then add the remaining profiles required by the product's browser policy. Add browser selection through the existing Python pipeline and runtime if it is missing. Verify the exact supported interface before choosing flag names. Record both the requested profile and actual launched browser, channel where applicable, and version. Unknown or unsupported profiles must fail clearly; silently launching another browser would produce false coverage.

    Expand the existing matrix to scenario/browser-profile combinations. For example, two eligible scenarios across Firefox, Chromium, and WebKit produce six journey executions. With the original parallel limit of two, up to two combinations execute simultaneously. Each combination gets an isolated working copy, browser session, data allocation, evidence path, and report identity. Internal journey steps remain sequential.

    Handle these cases explicitly:

    | Situation | Planned handling |
    |---|---|
    | Requested browser is missing | Install it during setup or report a setup failure |
    | Browser binary is wrong or incompatible | Validate installation/version and record the actual runtime |
    | Browser/OS combination is unsupported | Reject the combination before browser execution |
    | Company browser policies prevent launch or control | Report the restriction and use an approved runner configuration |
    | Browser-specific rendering or timing differs | Use semantic locators and application-state waits; investigate real behavioral differences |
    | Browser lacks a required feature | Apply a documented applicability rule or report missing required coverage |
    | One required browser fails while others pass | Show each outcome and keep the overall run unsuccessful |
    | Browser is deliberately excluded | Show the approved exclusion and its coverage impact |
    | Same journey creates records in several browsers | Allocate separate reviewed test data or serialize conflicting work |
    | Authentication or session files are reused | Use isolated sessions and validate any saved authentication for the selected browser |
    | CPU or memory pressure causes instability | Limit simultaneous jobs and browser processes and measure resource usage |
    | Several profiles generate the same report filenames | Keep separate execution folders and uniquely named artifacts |

    Browser-specific exceptions need an evidence-supported explanation and must preserve the business requirement. They must not hide a defect merely because a browser behaves differently. New data allocations must remain consistent with reviewed scenario expectations; do not silently rewrite original evidence to achieve uniqueness.

    Expand dimensions deliberately. Browser, OS, device, and execution mode should each have a clear coverage purpose and a supported configuration. Do not create every possible combination merely because a matrix can express them. Retain required, optional, and explicitly excluded combinations visibly so a reduced matrix cannot look like full coverage.

    Output: every required scenario/browser combination runs through the existing framework and has an identifiable, accurate result.

16. **Integrate and verify all six priorities.**

    The complete workflow is: select environment, scenarios, browser profiles, and mode; validate the selection and reviewed bundles; create approved combination jobs; run them with the parallel limit; capture failures before cleanup; preserve Cucumber JSON, HTML, and images; then collect overall status and reports.

    The existing plan expands in these places:

    | Existing part | Addition |
    |---|---|
    | Scenario selection | Browser profiles and execution mode |
    | Parallel jobs | One job per approved scenario/browser-profile combination |
    | Readiness checks | Launch-setting and browser-capability validation |
    | Test data | Separate reviewed data or resource controls for each combination |
    | Evidence folders | Browser, mode, job, and attempt identity |
    | Cucumber reports | Screenshot attachments tied to the corresponding result |
    | HTML index | Browser/version, mode, execution outcome, and evidence availability |
    | Overall status | Every required requested combination accounted for |

    Record execution status and evidence status separately. For example:

    | Execution outcome | Evidence outcome | Interpretation |
    |---|---|---|
    | Failed | Screenshot captured | Failed test with visual evidence |
    | Failed | Screenshot unavailable because browser crashed | Failed test with an explained evidence limitation |
    | Blocked before execution | No screenshot expected | Browser execution never started |
    | Passed | Required report missing | Execution outcome recorded, but workflow evidence is incomplete |
    | Incomplete | Runner terminated | A complete pass cannot be established |

    The final reporting step compares all requested combinations with the results received, even after failures. Missing results remain incomplete; evidence failures remain visible. Bounded collection/upload retries must not repeat business actions. A force-killed runner may leave no final artifact, so the combination's absence must still appear in overall accounting when the reporting job can run.

    Verify the extension in order: strengthen screenshots on Firefox; compare headed/headless behavior; verify requested versus actual browser selection; then expand the matrix and check data and evidence isolation. Exercise assertion failure, setup failure, closed page, browser crash, screenshot error, stale review, missing browser, missing report, upload failure, and incomplete-job handling. Use appropriate offline checks or controlled executions according to the target repository's instructions.

    Confirm that HTML, Cucumber results, screenshot identity, executed coverage, and GitHub status agree. Verify report links after artifact download and ensure separate browser results are retained. Preserve each diagnostic run separately and follow the existing review and safe fresh-replay process after fixes.

    Reusable runtime changes belong in the existing pipeline template, including `STEPS_TS` where relevant, and the affected saved bundle implementations. Configuration changes belong in the existing configuration emission and saved bundle configuration. Refresh reviews invalidated by changes; preserve inputs and generated baselines. These additions do not introduce a replacement runner or automatic repair service.

    Output: one coherent workflow supporting all six priorities with traceable coverage, predictable failure behavior, and preserved evidence.

**Delivery order.** Build the work in the agreed priority order, using the same execution results throughout:

| Milestone | Deliverable | Completion evidence |
|---|---|---|
| 1: Parallel execution | Two independent reviewed bundles run concurrently, with existing results and logs retained | Overlapping job times, correct coverage, isolated sessions and data, accurate status |
| 2: HTML reporting | Per-journey HTML reports and an overall HTML index | Reports open successfully and identify the current execution |
| 3: Cucumber reporting | Preserved JSON and verified feature/scenario/step reporting | JSON, HTML, executed coverage, and job status agree |
| 4: Screenshot on failure | Failure capture and Cucumber image attachments with preserved evidence | Correct page and step association; capture errors and unavailable images are explained without hiding execution failures |
| 5: Headless execution | Explicit headless CI configuration and headed diagnosis | Equivalent business outcomes for representative runs, recorded launch settings, and working reports/screenshots |
| 6: Cross-browser testing | Approved scenario/browser matrix with isolated data and reports | Requested and actual browsers agree, every required combination is accounted for, and overall status reflects required coverage |

The existing Cucumber JSON is useful from milestone one. Milestone three completes its retention, verification, and presentation; it does not require a second test execution just to produce Cucumber results.

**Expected implementation changes.** These are proposed changes, not files created by this planning document:

| Location | Planned responsibility |
|---|---|
| `.github/workflows/journey-tests.yml` | Environment/scenario/browser/mode selection, setup, readiness checks, matrix jobs, resource controls, evidence collection, final reporting, and overall status |
| Workflow inputs or a small sanitized suite configuration | Approved scenario/browser combinations, execution defaults, and applicability rules; no credentials or client evidence |
| `recorded_journey_pipeline.py` | Inspect and extend existing reporting configuration, failure capture, headless propagation, and browser selection where needed |
| Existing runtime template and affected `refined/support/recorded_journey.steps.ts` copies | Supported failure hooks, screenshot attachment, consistent browser launch configuration, and bounded cleanup |
| Selected `refined/cucumber.js` configurations | Matching HTML and JSON execution output and supported attachment handling |
| Existing review artifacts | Refresh when a change invalidates the saved review |
| `docs/FRAMEWORK.md` and README in the target repository | Explain CI usage, required inputs, reports, and troubleshooting |

The framework asks contributors to reuse its pipeline, validator, static checker, and knowledge store. Keep execution inside those existing components. Any HTML index generation is a reporting step in the workflow, not a replacement runner or repair service.

**Decisions to settle during implementation.** Select the pilot environment and journeys; identify the target runner and application connectivity; establish the approved asset source; verify installed runtime versions, formatter behavior, and existing screenshot/headless implementations; define browser coverage and capability rules; define credentials and independent test data for each combination; and agree masking, artifact access, and retention. The initial defaults are manual triggering, one environment per run, Firefox, and two parallel journey jobs. After milestone five, headless becomes the CI default with explicit headed diagnosis. Expand required browser profiles in milestone six while retaining the parallel limit until measurements justify changing it.

**Completion criteria.** The first three milestones establish parallel execution and accurate HTML/Cucumber reports. All six priorities are complete when every required reviewed scenario/browser combination executes through the documented runner with the intended mode and coverage; data, sessions, and output remain isolated; each attempt records the actual browser and launch settings; failure screenshots are correctly attached when possible and explicitly explained when unavailable; readable HTML and structured Cucumber results agree; and failures, blocked work, evidence problems, and incomplete execution produce honest workflow outcomes. Unexpected infrastructure failures may prevent final evidence collection and must never be represented as a complete pass.

References used for the plan:

- [Repository framework](../understanding/FRAMEWORK.md)
- [GitHub Actions concepts](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub matrix jobs and failure behavior](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations)
- [GitHub workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data)
- [GitHub private networking](https://docs.github.com/en/actions/concepts/runners/private-networking)
- [GitHub workflow and job concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
- [Cucumber reporting](https://cucumber.io/docs/cucumber/reporting/)
- [Cucumber hooks](https://github.com/cucumber/cucumber-js/blob/main/docs/support_files/hooks.md)
- [Cucumber attachments](https://github.com/cucumber/cucumber-js/blob/main/docs/support_files/attachments.md)
- [Playwright screenshot API](https://playwright.dev/docs/api/class-page#page-screenshot)
- [Playwright browser profiles and supported binaries](https://playwright.dev/docs/browsers)
- [Playwright CI setup and browser display requirements](https://playwright.dev/docs/ci)
