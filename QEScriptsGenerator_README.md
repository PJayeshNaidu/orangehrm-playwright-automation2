# MSS QE Scripts Generator — User Guide

**AI-powered E2E test automation.** This tool records the way you use a web
application, understands the functional requirements behind those actions, and
generates production-ready test assets — Gherkin feature files, Cucumber step
definitions, Page Object Models (POMs), and Playwright specs — that you can run
and re-run.

Everything runs from a single executable: **`QEScriptsGenerator.exe`**. You do
**not** need Python installed — the app is fully compiled. You interact with it
through a simple arrow-key menu in a console window.

---

## 1. What's in the package

After you unzip the distribution, the folder contains:

| Item | What it is |
|------|-----------|
| `QEScriptsGenerator.exe` | The application. Double-click to launch the menu. |
| `install.bat` | **Run this once** on a new machine. Installs Node.js dependencies and prepares the browser. |
| `config\llm_config.json` | LLM provider settings (which AI model to use). |
| `.env` *(you create this)* | Holds your secret API keys. See §3. |
| `overrides\llm_client.py` | Optional, editable copy of the LLM logic — change AI behavior **without a rebuild**. |
| `ms-playwright\` | The bundled Firefox browser used for recording (works offline). |
| `engine\`, `templates\`, `prompts\` | Internal assets the app needs. Leave them alone. |
| `<your_project>\` | Created by the app — holds all recordings, docs, and generated tests for a project. |

---

## 2. First-time setup

Do these steps **once** per machine.

### 2.1 Install prerequisites
- **Node.js (LTS)** must be installed and on the PATH — get it from
  <https://nodejs.org>. This is the only external requirement.

### 2.2 Run the installer
Double-click **`install.bat`**. It will:
- verify Node.js is present,
- install the required Node dependencies (`npm ci`),
- confirm the bundled Firefox browser is ready (no internet download needed).

If it reports success, you're ready.

### 2.3 Add your API keys
The app uses an AI model provider (OpenRouter by default). You supply the API
key through a **`.env`** file placed next to the `.exe`:

```
OPENROUTER_API_KEY=sk-or-your-key-here
OPENAI_API_KEY=sk-your-openai-key
AZURE_LLM_API_KEY=your-azure-key
AZURE_LLM_ENDPOINT=https://your-azure-endpoint
```

You only need the key(s) for the provider(s) you actually use. See §3 for how to
choose a provider.

---

## 3. Configuration

### `config\llm_config.json` — which AI model to use
This file selects the default AI provider and model. Key fields:

- `default_provider` — `openrouter` (default), `openai`, or `azure`.
- `providers` — per-provider `default_model`, endpoints, and the **name of the
  environment variable** that holds the API key (`api_key_env`).

To change the model, edit `default_model` for your provider. To switch
providers, change `default_provider` (or pick a provider from the menu each run).
You can validate this file from the menu — **option 10 → Validate LLM Config**.

### `.env` — your secret keys
Keys are read from the environment / `.env` file, never stored in the JSON. This
keeps secrets out of shared config. Match the variable names listed in
`llm_config.json` (e.g. `OPENROUTER_API_KEY`).

### `overrides\llm_client.py` — advanced, optional
An editable copy of the LLM client. Edit the `LLMClient` class here to change how
prompts are built or how the AI is called — changes take effect on the next run
with **no rebuild**. Delete the file to revert to the built-in default. If your
edit has an error, the app logs a warning and falls back to the default so it
keeps running.

---

## 4. Launching the app

Double-click **`QEScriptsGenerator.exe`**. You'll see the main menu:

```
1   New Project Setup
2   Create Scenario Notes
3   Learn Mode  (Record user interactions)
4   Run Full Pipeline  (Inspect → Generate)
5   Run Individual Mode
6   Generate Execution Plans  (Create config / Build plan)
7   Utilities
8   Run Tests  (Cucumber / Playwright)
9   Generate API Feature File  (from OpenAPI spec)
10  Configuration & Validation
11  Exit
```

Use the **arrow keys** to move, **Enter** to select. Every action prompts you for
the details it needs, runs, and then returns you to the menu.

---

## 5. Menu options explained

### 1 — New Project Setup
Creates the folder structure for a new project (e.g. `banking_app`). Run this
first for any new application under test. Everything you generate later lives
under this project folder.
- **You provide:** a project name.

### 2 — Create Scenario Notes
Writes a plain-language description of a single test scenario (what the user does
— e.g. *"User logs in with valid credentials and lands on the dashboard"*). These
notes give the AI context in later steps.
- **You provide:** project name, a scenario suffix (e.g. `login`, `TransferFunds`),
  and the multi-line notes text.

### 3 — Learn Mode (Record user interactions)
Opens a browser and **records your journey** through the app — clicks, typing,
navigation — capturing a JSON log and screenshots. This is the raw material the
pipeline turns into tests.
- **You provide:** project name, scenario name, the target URL, and optionally
  whether to run OCR on the screenshots.
- **Tip:** existing scenarios are offered in a pick-list so you don't have to
  retype names.

### 4 — Run Full Pipeline (Inspect → Generate)
The main workhorse. Runs the AI pipeline end-to-end over a recorded scenario and
produces runnable test assets. The stages are:
**Inspect** (understand requirements) → **Model** (build the navigation/locator
model) → **Assert** (generate test steps/cases) → **Generate** (produce Gherkin,
step defs, POMs, specs).
- **You provide:**
  - project name and scenario,
  - **LLM provider** (`openrouter` / `azure` / `openai`),
  - **MCP server URL** — optional; if given, locators are validated/refined
    against the live app DOM (leave blank to skip),
  - **Generate TypeScript?** — produce `.ts` files (recommended),
  - **Inline test data?** — embed test data directly in the scenarios,
  - **Start / End step** — run the whole pipeline, or just a slice of it
    (e.g. start at *Model*, end at *Assert*) if you only want to redo part.

### 5 — Run Individual Mode
Runs **one** pipeline stage on its own, for fine-grained control or re-running a
single step. Choose from **Inspect, Model, Assert, Generate, Evolve**.
- **You provide:** the mode, project, scenario, and mode-specific options:
  - Inspect/Model/Assert/Generate ask for an **LLM provider**,
  - **Assert** additionally accepts an **MCP server URL**,
  - **Generate** asks whether to emit **TypeScript**,
  - **Evolve** asks whether to **force a locator refresh** — Evolve merges what
    was learned in one scenario back into the shared, project-wide artifacts.

### 6 — Generate Execution Plans
Chains multiple scenarios together into a single runnable test flow. Two sub-actions:
- **Create Config File** — pick feature files and select scenarios in order to
  build a "chain" (e.g. *login → transfer → logout*). You also set the base URL,
  browser, test-data strategy, which scenario drives data iteration, which
  scenarios force a fresh browser, and more. Can immediately generate the plan.
- **Generate Execution Plan** — build the runnable plan JSON from a config you
  created earlier.
- **You provide:** project name, config name, and (when creating) the scenario
  selections and run settings.

### 7 — Utilities
Housekeeping and helper tools:
- **Clean Raw Logs** — filter/deduplicate a raw recording JSON. Supports a
  **dry run** (preview only) and an **aggressive** mode (strips all
  network/lifecycle events).
- **Pipeline Safe Clean** — like the above but preserves data the pipeline still
  needs.
- **Extract Gherkin** — scan a folder of `.ts` step files and extract the reusable
  step patterns into a JSON summary.
- **Move to Src** — copy generated artifacts into the project's `src/` folder
  (supports a dry run).

### 8 — Run Tests (Cucumber / Playwright)
Executes the generated tests via an **execution plan** (see option 6).
- Choose the runner: **Cucumber-JS** or **Playwright**.
- **You provide:** project name and the execution plan — discovered plans are
  listed for you, or enter a path manually.
- For Cucumber it first assembles a composite feature from the plan, then runs it.

### 9 — Generate API Feature File (from OpenAPI spec)
Generates BDD feature files for an **API** directly from an OpenAPI/Swagger JSON
spec — no recording needed.
- **You provide:**
  - path to the OpenAPI JSON spec,
  - optional config sidecar JSON (leave blank for pure inference),
  - output mode:
    - **drafts** — writes to `bdd_suite/drafts` (safe default, nothing overwritten),
    - **atomic-skip** — writes into live dirs but skips files that already exist,
    - **atomic-overwrite** — writes into live dirs, overwriting existing files.

### 10 — Configuration & Validation
Sanity-checks your setup before you run the pipeline:
- **Validate LLM Config** — confirms `config\llm_config.json` is well-formed and
  the selected provider is usable (optionally test a specific provider).
- **Validate Azure Config** — checks Azure-specific settings/keys.

### 11 — Exit
Closes the app.

---

## 6. A typical first run

1. **Option 1** — create a project (`banking_app`).
2. **Option 2** — write scenario notes for `login`.
3. **Option 3** — record yourself logging in (Learn mode).
4. **Option 4** — run the full pipeline over the `login` scenario to generate tests.
5. **Option 6** — (optional) chain `login` with other scenarios into an execution plan.
6. **Option 8** — run the generated tests.

---

## 7. Where output goes

All artifacts are written under your project folder (`<project_name>\`), in
predictable locations that later steps read automatically — recordings and
screenshots, functional docs, the navigation model, feature files, step
definitions, POMs, specs, and execution plans. You generally don't need to move
files by hand (option 7 → *Move to Src* is available if you do).

---

## 8. Troubleshooting

- **`qe_error.log`** — if something fails, a detailed error is appended to this
  file next to the `.exe`. Check it first; it survives even if the window closes.
- **"Node.js is not installed"** — install the Node.js LTS and re-run `install.bat`.
- **Browser won't launch / CDN blocked** — the package ships Firefox in
  `ms-playwright\`; the app uses it automatically offline. If it's missing, re-run
  `install.bat`, or obtain a dist that was built on a machine with internet.
- **AI calls fail (auth / 401)** — check that your `.env` has the correct key for
  the provider named in `llm_config.json`, then use **option 10** to validate.
- **Wrong model or provider** — edit `config\llm_config.json`, or pick a different
  provider when the menu prompts you.

---
