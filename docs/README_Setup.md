# Repository Setup & New Program Bootstrap

This guide explains how to set up the repository and bootstrap a **new program/project** so you can run the full Learn → Inspect → Model → Assert → Generate → Evolve pipeline.

---

## 1. One-time repository setup

From the **repo root**:

1. **Create / activate Python environment** (optional but recommended)
2. **Install Python dependencies**:
   - `pip install -r requirements.txt`
3. **Install Node.js dependencies**:
   - `npm install` (in playwright-mcp-server folder)
4. **Install Playwright browsers** (at least Chromium):
   - `npx playwright install chromium` (in playwright-mcp-server folder)
5. **Start Playwright MCP server**:
   - `npm start` (in playwright-mcp-server folder)

For more details on running tests, see:
- `HOW_TO_RUN_TESTS.md`
- `QUICK_START.md`

---

## 2. Bootstrap a new program (folder structure)

Before running Learn/Inspect/Model/Assert/Generate/Evolve for a new application, create the standard `mss_banking_app` folder layout using **platform_setup**.

From the **repo root**:

- Pattern:
  - `python -m src.platform_setup --project mss_banking_app`
- Example:
  - `python -m src.platform_setup --project mss_banking_app`

This command is **idempotent** and will create (if missing) the standard `mss_banking_app` subfolders used by the pipeline, including:

- `functional/scenarios`, `functional/business_rules`, `functional/roles`, `functional/app_flows`
- `raw_logs`, `config`, `locators`, `tstc`, `global`
- `features`, `steps` (and `steps/support`), `pages`, `tests`
- `data`, `test_data`, `ui_components`, `utils`, and `prompts/model`

With this in place:
- **Learn** can start recording into `mss_banking_app/raw_logs/`
- **Inspect** can emit functional docs under `mss_banking_app/functional/`
- **Model/Assert/Generate/Evolve** can write locators, TSTC docs, and automation assets into the expected folders.

---

## 3. Next steps: run the pipeline

0. Platform Set up  (folder structure and initial files) 
 - `python -m src.platform_setup --project mss_banking_app` (this will create all the folders including execution_plans folder and src folders)
 - make sure you have a valid llm_config.json file under mss_banking_app/config/
 - make sure you have a valid .env file with the API keys for the LLM providers you will use
 - make sure you have a valid embeddings dataset under mss_banking_app/functional/functional_doc_embeddings.lance
 - make sure you have scenario_<scenario-suffix>.txt file under mss_banking_app/functional/scenarios/

For a given `mss_banking_app` and scenario suffix (e.g., `banking_app`, `TransferFunds`), the typical flow is:

1. Learn: Navigate through the application using Learn mode and then run generate_screens_ocr.py to process the screenshots
   - `python -m src.e2e_orchestrator --mode Learn --project mss_banking_app --scenario-suffix TransferFunds --url http://localhost:3000`
   - `python -m src.generate_screens_ocr --project banking_app --scenario-suffix TransferFunds`

2. run_pipeline for steps 1 to 3 (Inspect, Model and Assert)
   - `python run_pipeline.py --project mss_banking_app --scenario TransferFunds --mcp-url http://localhost:8000    --ts   --start 1 --end 3 --llm openrouter`

3. workflow_orchestrator for steps 4 (Generate)

   - `python -m src.e2e_workflow_orchestrator --project mss_banking_app --scenario-suffix TransferFunds --llm openrouter --ts`

For detailed behavior of each mode and the artifacts they produce, see:
- `docs/LearnMode_UserGuide.md`
- `docs/e2e_Architecture.md`
- `docs/README_Learn.md`, `docs/README_Inspect.md`, `docs/README_Model.md`, `docs/README_Assert.md`, `docs/README_Generate.md`, `docs/README_Evolve.md`

One time set up before execution (this can be moved to platform_setup in the future):

0. Set up <project> folder from engine folder files: 

copy engine/core/hooks.ts to <project>/src/steps/support/hooks.ts
copy engine/core/world.ts to <project>/src/steps/support/world.ts
copy engine/core/generic-steps.ts to <project>/src/steps/generic-steps.ts

copy engine/core/Page.ts to <project>/src/pages/Page.ts
copy engine/core/BasePage.ts to <project>/src/pages/BasePage.ts

copy engine/config/playwright.config.ts to <project>/playwright.config.ts
copy engine/config/cucumber.json to <project>/cucumber.json

1. Create execution plan config files under <project>/execution_plans/config/

Sample input config file for execution plan generator (config_login_transfer_logout.json):
{
  "plan_name": "Login_Transfer_Logout",
  "baseUrl": "http://localhost:3000",
  "browser": "chromium",
  "test_data_strategy": "driver_round_robin",
  "driver_scenario": "TransferFunds_Scenario1",
  "scenario_chain": [
    "LoginToApp_Scenario1",
    "NavigateToTransferPage_Scenario1",
    "TransferFunds_Scenario1",
    "LogoutFromApp_Scenario1"
  ],
  "new_browser_scenarios": ["LoginToApp_Scenario1"]
}

Running the execution plan generator: 
python src/execution_plan_generator.py --project test_app --config config_login_transfer_logout.json

This will create execution plan file under <project>/execution_plans/execution_plan_login_transfer_logout.json

3. Move the required pom pages, pom workflows, specs to respective folders under <project>/src folder 

4. Update testdata files under <project>/test_data/ with values

files will be names in testdata as per following pattern:
<scenario_suffix>_Scneario<nn>.json
 
5. Run the execution plan with Playwright runner

$env:BASE_URL = "http://localhost:3000" (or the URL where your application is running)

npx ts-node engine/runner/playwright_runner_from_plan.ts test_app/execution_plans/execution_plan_login_transfer_logout.json

6. Create composite feature file from execution plan

python src/gherkin_chain_builder.py --project test_app --execution_plan test_app/execution_plans/execution_plan_login_transfer_logout.json


7. Run the execution plan with Cucumber runner

$env:BASE_URL = "http://localhost:3000" (or the URL where your application is running)

node engine/runner/cucumber_runner_from_plan.js test_app/execution_plans/execution_plan_login_transfer_logout.json

