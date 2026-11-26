# Local automation implementation workspace

This separate folder is where we will build and verify:

**Parallel + Cross-browser + Headless + Screenshot on failure + HTML/Cucumber reports.**

The approved design is in [github_actions_plan.md](../github_actions_plan.md), based on [FRAMEWORK.md](../../understanding/FRAMEWORK.md). Existing application files and the planning document are preserved.

This folder contains a prerequisite checker and a separate [framework-shaped starter repository](framework/README.md). Follow [SAUCEDEMO_GUIDE.md](framework/SAUCEDEMO_GUIDE.md) for the live public website and GitHub setup, or the [original walkthrough](framework/WALKTHROUGH.md) for the synthetic local page. The prerequisite checker itself does not execute journeys or install anything.

The starter reuses a working copy of `test_files/recorded_journey_pipeline.py` and adds the requested automation capabilities there. The original runner and application directories remain unchanged. The starter review utilities are deliberately non-approving examples; the complete production review engine is still required when connecting real client journeys.

1. **Open the workspace in PowerShell.**

   From the existing repository root:

   ```powershell
   Set-Location .\github_action_for_automation\implementation
   ```

   New local implementation files belong here. Local execution output will go under ignored `artifacts/` or `local-work/` directories. Preserve the canonical `inputs/`, `generated/`, `refined/`, and `execution/` lifecycle when integrating the actual framework.

2. **Inspect the tools already installed.**

   ```powershell
   python --version
   node --version
   npm.cmd --version
   ```

   On this Windows machine, PowerShell blocks `npm.ps1` through its execution policy. Use `npm.cmd` to invoke the installed npm CLI without changing that policy.

3. **Run the prerequisite checker against the existing repository.**

   From this implementation folder:

   ```powershell
   python .\tools\check_environment.py --dependency-root ..\.. --browsers firefox chromium
   ```

   The checker reports Python, Node, the npm executable, installed test package versions, their declared Node compatibility, and whether matching Playwright browser executables exist. It also checks for the documented framework files.

   Exit code zero means the selected local dependencies are present. Exit code one means prerequisites need attention. Neither result establishes that a scenario has been reviewed or that live application access works.

   A machine-readable view is available:

   ```powershell
   python .\tools\check_environment.py --dependency-root ..\.. --browsers firefox chromium --json
   ```

   The checker reads the supplied dependency root. It launches no browsers and changes no source files. It checks the Chromium headless executable separately when exposed by the installed Playwright version.

4. **Use the isolated starter for implementation.**

   The framework-shaped starter is now in `framework/`. Its runner is an isolated working copy extended from the existing source. Use its own lockfile and follow `framework/WALKTHROUGH.md` for a standalone setup. Original application inputs and bundles outside this folder remain intact.

   The starter adds browser selection, parallel synthetic suites, explicit modes, HTML/JSON output, screenshot attachments, and per-attempt evidence. Integrating client scenarios still requires the real framework review tools and approved assets; do not manufacture a semantic review.

5. **Implement and verify the capabilities in a controlled order.**

   | Step | Local milestone |
   |---|---|
   | A | One isolated journey, one browser, reliable execution status, screenshot and report |
   | B | Two independent journeys in parallel with separate output and data |
   | C | Explicit headless/headed selection, validated against equivalent scenarios |
   | D | Browser selection and isolated scenario/browser combinations |
   | E | Cucumber HTML/JSON, attached failure images, and an overall HTML index |
   | F | GitHub Actions matrix reproducing the validated local setup |

   Use a local deterministic test application for runtime checks so setup verification does not create client records. Execute client journeys only after their actual framework readiness checks pass and required data and application access are available.

6. **Prepare GitHub activation after local validation.**

   GitHub discovers workflows under `.github/workflows/` at the repository root. A workflow stored only inside this nested implementation folder will not activate in the current repository. We can keep its source here while preparing it, then either use this folder as a standalone repository root or place the reviewed workflow at the target repository's required location.

   The final CI check must verify runner dependencies, private application access, injected credentials, browser installation, correct scenario selection, exit codes, and downloadable report assets. Local success alone does not prove those CI conditions.

Keep credentials and client evidence in approved private locations. The local `.gitignore` excludes dependency installations, browser binaries, local work, output artifacts, and environment files. Browser and package installation will be performed for the selected implementation source; the checker does not download or update them automatically.
