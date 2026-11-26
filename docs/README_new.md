## MSS QE Scripts Generator — Proposed End‑to‑End Flow (Reviewed)

This README_new documents your proposed sequence, corrected to the actual program names and current CLI flags in the repo. It also calls out optional steps and important caveats so the flow works end‑to‑end.

### Summary: Do we have all required programs?
- Yes, with two name adjustments and one parameter update:
  - Use src/codegen_to_json.py (not codegen_to_locator.py)
  - Use src/mcp_to_json.py (there is no codegen_to_mcp.py)
  - filter_context.py now takes --scenarios and --flow (not --usecase/--userstory)
- Note: pw_spec_from_gherkin outputs .spec.js by default; pass --ts to emit .spec.ts

---

### Project layout and --project flag
- You can organize multiple projects side-by-side and pass `--project <folder>` so that any paths under `input/`, `artifacts/`, or `out/` are resolved relative to that project folder.
- Example structure:
  - banking_app/
    - input
    - artifacts
    - out
  - icn/
    - input
    - artifacts
    - out
- Example: `--project banking_app --functional input/functional_doc.md` will read `banking_app/input/functional_doc.md`.

---


## Step‑by‑step Flow

1) Prepare input notes/files
- Manually create:
  - input/uc001_scenarios.txt
  - input/uc001_flow.md (or .txt; .md may include a Mermaid diagram)
  - input/functional_doc.md (if using initial TS/TC stage)

2) Record Playwright codegen of the app navigation
- Produce a JavaScript log, e.g., artifacts/app_flow.js
- 
# If your frontend runs on 3000:
npx playwright codegen http://localhost:3000 -o app_log.js --target=javascript


1) Generate alias mapping (for better stable aliases)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.generate_alias_mapping --project banking_app --input artifacts/app_flow.js --merge artifacts/alias_mapping.json
````
</augment_code_snippet>
- Creates/updates artifacts/alias_mapping.json (backup written to logs/)

1) Convert codegen to navigation locator JSON (with merge)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.codegen_to_json --project banking_app --input artifacts/app_flow.js --mapping artifacts/alias_mapping.json --out artifacts/navigation_locator.json --merge artifacts/navigation_locator.json
````
</augment_code_snippet>
- Output/merge target: navigation_locator.json (root schema: { "pages": { ... } })

1) Optional: Create/Merge Reusable Component Registry
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.generate_component_registry --project banking_app --input-dir . --registry artifacts/reusable_components.json --mode merge --stepdefs-dir out/steps --pom-dir out/pom --utils-dir utils --features-dir out/features --fixtures out/test_data/test_data.json
````
</augment_code_snippet>
- Scans locator JSONs and builds/merges a registry. Also scans POMs (methods/getters), step definitions (patterns), and utility exports.
- New: Scans .feature files to learn common step phrasings per alias and map them to components.ui[alias].gherkinTemplate. Extracts <placeholders> to update conventions.testDataKeys.
- New: Ingests keys from a test data fixture JSON (if provided via --fixtures) into conventions.testDataKeys.
- A backup of the previous registry is written automatically when merging.
- Tip: Re-run this after features/steps/specs are generated so the registry keeps learning and maximizing reuse.

1) Filter to a slim context for this UC using scenarios + flow (updated flags)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.filter_context --project banking_app --scenarios input/uc001_scenarios.txt --flow input/uc001_flow.md --locator artifacts/navigation_locator.json --components artifacts/reusable_components.json --out artifacts/uc001_slim_context.json --locator-out artifacts/uc001_slim_locator.json
````
</augment_code_snippet>
- Produces both outputs (under the project artifacts folder):
  - artifacts/uc001_slim_context.json (bundle: { "locator": { ... }, "components": { ... } })
  - artifacts/uc001_slim_locator.json (plain locator JSON with root { "pages": ... })
- Use artifacts/uc001_slim_locator.json in steps 9–14.

1) Generate initial TS/TC (LLM) from functional docs + notes
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.generate_ts_tc_initial --project banking_app --functional input/functional_doc.md --scenarios input/uc001_scenarios.txt --flow input/uc001_flow.md --out artifacts/uc001_ts_tc_initial.md --llm openrouter
````
</augment_code_snippet>
- Note: `--flow` accepts `.txt` or `.md`. A Markdown flow may include a fenced Mermaid diagram; if present, the diagram is used as the canonical sequence for step ordering.


Optional: Add app-level context (business rules and roles)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.generate_ts_tc_initial --project banking_app --functional input/functional_doc.md --scenarios input/uc001_scenarios.txt --flow input/uc001_flow.md --business-rules input/business_rules.txt --roles input/roles.txt --out artifacts/uc001_ts_tc_initial.md --llm openrouter
````
</augment_code_snippet>
- With business_rules, per-step acceptance criteria will be explicitly grounded in those rules.
- With roles, include role-based coverage and negative scenarios for unauthorized actions.

8) Enrich TS/TC using locator
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.generate_ts_tc_enriched --project banking_app --input artifacts/uc001_ts_tc_initial.md --locator artifacts/uc001_slim_locator.json --out artifacts/uc001_ts_tc_enriched.md --llm openrouter
````
</augment_code_snippet>


### MCP server (Node) quick setup — port 8000
- Minimal Express server is included at examples/mcp_server/server.js. It honors an optional LLM provider override forwarded by mcp_to_json via options.llm_provider.

1) Install and run the server
<augment_code_snippet mode="EXCERPT">
````bash
cd examples/mcp_server
npm init -y && npm i express
node server.js
````
</augment_code_snippet>
You should see: "MCP server listening at http://localhost:8000"

2) Quick smoke test (optional)
<augment_code_snippet mode="EXCERPT">
````bash
curl -s -X POST http://localhost:8000/mcp/inspect -H "Content-Type: application/json" -d "{\"page\":\"LoginPage\",\"alias\":\"txt_Username\",\"start_url\":\"http://127.0.0.1:5002\",\"existing\":{},\"options\":{\"llm_provider\":\"openrouter\"}}"
````
</augment_code_snippet>

3) What the endpoint expects/returns
- Request body fields: page, alias, start_url, existing, options
- options.llm_provider is optional and used to pick the LLM on the MCP side
- Response fields used: locator (string selector), controlType, dataType, required, default, options

Example server (excerpt):
<augment_code_snippet path="examples/mcp_server/server.js" mode="EXCERPT">
````javascript
app.post('/mcp/inspect', async (req, res) => {
  const { page, alias, start_url, existing, options } = req.body || {};
  const llmProvider = options?.llm_provider || process.env.LLM_PROVIDER || 'openrouter';
  console.log('[inspect]', { page, alias, start_url, llmProvider });
  return res.json({ locator: '#todo', controlType: existing?.type || 'Control', options: [] });
});
````
</augment_code_snippet>

4) Provider override from CLI
- New flag: --mcp-llm lets you forward a provider name to the MCP server for this run (e.g., openrouter/openai/azure).
- If you omit --mcp-llm, you can have the MCP server default from its own env/config.
- You can also pass a path to a JSON config file; it will be forwarded as options.llm_config_path.


9) Optional: Cost‑effective MCP (enriched TS/TC → locator update)
- Dry‑run (no writes):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.mcp_to_json --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --url http://127.0.0.1:5002 --mcp-url http://localhost:8000 --mcp-inspect-endpoint /mcp/inspect --dry-run --mcp-llm openrouter
````
</augment_code_snippet>
- Update slim locator (recommended):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.mcp_to_json --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --url http://127.0.0.1:5002 --mcp-url http://localhost:8000 --mcp-inspect-endpoint /mcp/inspect --mcp-llm openrouter
````
</augment_code_snippet>
- Update full locator:
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.mcp_to_json --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator navigation_locator.json --url http://127.0.0.1:5002 --mcp-url http://localhost:8000 --mcp-inspect-endpoint /mcp/inspect --mcp-llm openrouter
````
</augment_code_snippet>
- Uses enriched TS/TC to identify missing controls and call MCP only for those. Backs up the target locator to logs/ and appends a changelog entry.

- MCP inspect endpoint contract
  - Request (POST to {base_url}{/mcp/inspect}):
<augment_code_snippet mode="EXCERPT">
````json
{
  "page": "LoginPage",
  "alias": "txt_Username",
  "start_url": "https://your.app/",
  "existing": { "type": "TextBox", "locator": "" },
  "options": {}
}
````
</augment_code_snippet>
  - Response (fields used by this tool):
<augment_code_snippet mode="EXCERPT">
````json
{
  "locator": "#username",
  "controlType": "TextBox",
  "dataType": "string",
  "required": true,
  "default": "",
  "options": []
}
````
</augment_code_snippet>

10) Generate Gherkin feature(s) from enriched TS/TC
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.gherkin_from_tstc --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --registry artifacts/reusable_components.json --out out/features/uc001.feature --llm openrouter
````
</augment_code_snippet>
- Pass --registry to prefer alias-level phrasing from the registry (gherkinTemplate) and keep steps consistent.

11) Generate Step Definitions
- Option A (recommended when a Registry is available): LLM‑based from Gherkin + Registry (+ optional locator)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.stepdefs_from_gherkin --project banking_app --features out/features --registry artifacts/reusable_components.json --locator artifacts/uc001_slim_locator.json --out-dir out/steps --llm openrouter
````
</augment_code_snippet>
- Add --ts to emit TypeScript step definitions (writes steps.generated.ts):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.stepdefs_from_gherkin --project banking_app --features out/features --registry artifacts/reusable_components.json --locator artifacts/uc001_slim_locator.json --out-dir out/steps --llm openrouter --ts
````
</augment_code_snippet>

- Reuse and de-dup behavior:
  - The generator consults registry.conventions.stepDefinitions.patterns and per-alias stepDefinitions.regexPatterns. If a matching pattern exists, it reuses it and only generates missing definitions.
  - To maximize reuse, re-run the registry builder with --features-dir out/features and --stepdefs-dir out/steps so those patterns are captured into the registry.
  - Implementations prefer alias-level getter/setter methods from the registry when available.


12) Generate POM classes (filtered to used aliases in features)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pom_generator --project banking_app --features out/features --locator artifacts/uc001_slim_locator.json --out-dir out --registry artifacts/reusable_components.json
````
- Registry method overrides take precedence: when registry provides alias-level setter or click method names, the generator uses those in preference to defaults.

</augment_code_snippet>
- TypeScript: add --ts to emit .ts POMs and index.ts
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pom_generator --project banking_app --features out/features --locator artifacts/uc001_slim_locator.json --out-dir out --registry artifacts/reusable_components.json --ts
````
</augment_code_snippet>

- Output in out/pom/*.(js|ts) and out/pom/index.(js|ts)

13) Generate Playwright specs from features
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pw_spec_from_gherkin --project banking_app --features out/features --locator-import-path ../../artifacts/uc001_slim_locator.json --out-dir out/specs --locator artifacts/uc001_slim_locator.json --pom-dir out/pom --registry artifacts/reusable_components.json
````
</augment_code_snippet>
- TypeScript: add --ts to emit .spec.ts
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pw_spec_from_gherkin --project banking_app --features out/features --locator-import-path ../../artifacts/uc001_slim_locator.json --out-dir out/specs --locator artifacts/uc001_slim_locator.json --pom-dir out/pom --registry artifacts/reusable_components.json --ts
````
</augment_code_snippet>
- Output: out/specs/<feature_name>.spec.js (or .spec.ts with --ts)

14) Orchestrator (TS/TC → Gherkin → Steps → POM → Specs)
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.orchestrator --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --out-root out --registry artifacts/reusable_components.json --llm openrouter
````
</augment_code_snippet>
- TypeScript: add --ts to emit .ts POMs and .spec.ts in one run
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.orchestrator --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --out-root out --registry artifacts/reusable_components.json --llm openrouter --ts
````
</augment_code_snippet>
- With production test data support end-to-end (Examples + fixture + loader + spec imports):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.orchestrator --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --out-root out --registry artifacts/reusable_components.json --llm openrouter --auto-examples --generate-test-data --test-data-out out/test_data/test_data.json --ts
````
</augment_code_snippet>

- The orchestrator will:
  - Create out/features/uc001.feature (with Examples when --auto-examples)
  - Create out/steps/steps.generated.(js|ts) (LLM-only; requires --registry)
  - Create out/steps/support/test_data_loader.(js|ts) (attaches testData to Cucumber World)
  - Create out/pom/*.(js|ts)
  - Create out/specs/*.spec.(js|ts) that import the JSON for placeholders
  - Create/merge out/test_data/test_data.json

15) (Optional) Re‑run component registry generation after changes
- Same as step 5; include --features-dir out/features, --stepdefs-dir out/steps, --pom-dir out/pom, and --fixtures out/test_data/test_data.json to keep the registry learning. Safe to run repeatedly (merges and keeps backups).

---
## Smart reuse‑first mode (Generate → Rewrite → Finalize)

Smart mode is the default strategy across generators. It minimizes new code and maximizes reuse without sending a huge registry JSON to the LLM.

What happens under the hood:
- Generate: produce naïve code for steps/POMs/utils/specs
- Rewrite (reuse‑first): deterministic passes replace raw calls with reusable ones and add comments:
  - Stepdefs → prefer POM or Utils
  - POMs → wrap raw locators with UI components
  - Utils → prefer POM calls when a clear page instance is available; else wrap with UI
- Finalize: write an index and a concise report

Where the data comes from:
- A compact reuse_index.json is built from your registry + locator (only names/signatures/paths; no code blobs).
- The LLM sees only small prompt slices; reuse is enforced deterministically post‑gen.

CLI flags of interest:
- orchestrator: --reuse-strategy smart (default)
  - Derives per‑artifact defaults unless you override them
- pom_generator: --use-registry-pom-mode smart
- generate_ui_components: --mode smart
- generate_utils: --mode smart

Report output:
- After a run, see out/rewrite_report.txt for a concise summary.
  - steps: replacements, unresolved (matches left as‑is if no safe reuse)
  - poms: files_changed, counts of selector/alias replacements
  - utils: files_changed, how many calls preferred POM vs fell back to UI

Example annotated replacement (Stepdef):
<augment_code_snippet mode="EXCERPT">
````ts
await (new POM.PaymentPage(this.page)).fillReceiverId(value);
// reuse: POM PaymentPage.fillReceiverId (registry:/abs/path/PaymentPage.ts)
````
</augment_code_snippet>

Example annotated replacement (POM → UI component):
<augment_code_snippet mode="EXCERPT">
````ts
await (new UI.TextBox(this.page.locator('#receiverId'))).fill(value);
// reuse: UI TextBox.fill
````
</augment_code_snippet>

Notes on Utils preference:
- If a util function clearly has access to Page (this.page or a page parameter), the rewriter prefers POM methods when there’s a confident alias/action match; otherwise it wraps with UI components.


## Notes and corrections vs. your draft
- Step names corrected: codegen_to_json.py (not codegen_to_locator.py), mcp_to_json.py (no codegen_to_mcp.py)
- filter_context flags updated: use --scenarios and --flow (not --usecase/--userstory)
- stepdefs_from_gherkin does NOT use alias_mapping.json; it uses your reusable component registry and optionally the locator JSON
- Playwright specs are generated as .spec.js by default; add --ts to emit .spec.ts
- Numbering normalized and duplicates removed (original list skipped 6 and repeated registry generation twice)

## What to do next
- If you’d like, I can adjust filter_context.py to optionally emit a second file slim_locator.json (locator‑only) to simplify steps 11–13. Say “OK” and I’ll add the flag and update docs accordingly.



---

## Production‑ready Test Data Support

The pipeline now detects dynamic data and wires it end‑to‑end:
- From enriched TS/TC (data: key) → Gherkin Examples placeholders <key>
- From Gherkin placeholders → auto‑generated fixture JSON (merged without overwriting non‑empty values)
- Specs and (optionally) stepdefs can import the fixture and use values by key

What is considered “dynamic”
- Identifier values that appear as data: some_key in TS/TC, or as <some_key> placeholders in Gherkin
- Pure numeric literals (e.g., 100) are treated as constants and not keyed unless you model them in TS/TC as identifiers (e.g., data: transfer_amount)

Where the fixture lives
- You can choose a path via --test-data-out. The writers merge into the existing JSON if present.

New CLI flags
- gherkin_from_tstc
  - --auto-examples: add Examples tables per scenario and rewrite step data to <placeholders>
  - --test-data-in: seed defaults for known keys (merged)
  - --test-data-out: write/merge discovered keys into a fixture JSON
- stepdefs_from_gherkin
  - --generate-test-data: collect <placeholders> from .feature files and write/merge a fixture via --test-data-out
  - --test-data-out: output path for the fixture
- pom_generator
  - --generate-test-data, --test-data-out: same behavior as above (scans features)
- pw_spec_from_gherkin
  - --generate-test-data, --test-data-out: same behavior as above (scans features)
  - --test-data-import-path: module path used by generated specs to import the JSON (JS uses require, TS uses import)

Suggested defaults
- Feature generation (auto Examples + fixture):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.gherkin_from_tstc --project banking_app --tstc artifacts/uc001_ts_tc_enriched.md --locator artifacts/uc001_slim_locator.json --registry artifacts/reusable_components.json --out out/features/uc001.feature --llm openrouter --auto-examples --test-data-out out/test_data/test_data.json
````
</augment_code_snippet>

- Stepdefs (also generate/merge fixture):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.stepdefs_from_gherkin --project banking_app --features out/features --registry artifacts/reusable_components.json --locator artifacts/uc001_slim_locator.json --out-dir out/steps --llm openrouter --generate-test-data --test-data-out out/test_data/test_data.json --ts
````
</augment_code_snippet>

- POM (optional fixture generation from features):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pom_generator --project banking_app --features out/features --locator artifacts/uc001_slim_locator.json --out-dir out --registry artifacts/reusable_components.json --generate-test-data --test-data-out out/test_data/test_data.json --ts
````
</augment_code_snippet>

- Playwright specs (import fixture and use it for <placeholders>):
<augment_code_snippet mode="EXCERPT">
````bash
python -m src.pw_spec_from_gherkin --project banking_app --features out/features --locator-import-path ../../artifacts/uc001_slim_locator.json --out-dir out/specs --locator artifacts/uc001_slim_locator.json --pom-dir out/pom --registry artifacts/reusable_components.json --generate-test-data --test-data-out out/test_data/test_data.json --test-data-import-path ../../test_data/test_data.json --ts
````
</augment_code_snippet>

Fixture shape (auto‑suggested defaults)
<augment_code_snippet mode="EXCERPT">
````json
{
  "valid_username": "test.user",
  "valid_password": "Secretp@55",
  "valid_source_account": "Savings-001",
  "valid_beneficiary": "Beneficiary-XYZ",
  "valid_otp": "654321"
}
````
</augment_code_snippet>

Merging logic
- Existing non‑empty fixture values are kept; new keys are added. You can safely re‑run the generators.

---

## Running the generated tests

Two ways to execute: Cucumber (+ Playwright) or the Playwright Test runner. Both JS and TS are supported.

### A) Cucumber + Playwright — JavaScript
1) Install
<augment_code_snippet mode="EXCERPT">
````bash
npm i -D @cucumber/cucumber playwright
npx playwright install
````
</augment_code_snippet>

2) Run
<augment_code_snippet mode="EXCERPT">
````bash
npx cucumber-js banking_app/out/features --require banking_app/out/steps/steps.generated.js
````
</augment_code_snippet>

- If you ran the orchestrator with --auto-examples/--generate-test-data, it created out/steps/support/test_data_loader.(js|ts) which attaches testData to the Cucumber World. Otherwise, add a small loader or World that reads banking_app/out/test_data/test_data.json.

### B) Cucumber + Playwright — TypeScript
1) Install
<augment_code_snippet mode="EXCERPT">
````bash
npm i -D @cucumber/cucumber playwright typescript ts-node @types/node
npx playwright install
````
</augment_code_snippet>

2) Minimal tsconfig (ensure resolveJsonModule)
<augment_code_snippet mode="EXCERPT">
````json
{ "compilerOptions": { "target": "ES2020", "module": "commonjs", "resolveJsonModule": true } }
````
</augment_code_snippet>

3) Run
<augment_code_snippet mode="EXCERPT">
````bash
npx cucumber-js banking_app/out/features --require-module ts-node/register --require banking_app/out/steps/steps.generated.ts
````
</augment_code_snippet>

### C) Playwright Test runner — JavaScript
1) Install and init
<augment_code_snippet mode="EXCERPT">
````bash
npm i -D @playwright/test
npx playwright install
````
</augment_code_snippet>

2) Run specs
<augment_code_snippet mode="EXCERPT">
````bash
npx playwright test banking_app/out/specs
````
</augment_code_snippet>

- Generated JS specs can require the fixture if you provided --test-data-import-path when generating.

### D) Playwright Test runner — TypeScript
1) Install and init
<augment_code_snippet mode="EXCERPT">
````bash
npm i -D @playwright/test typescript ts-node @types/node
npx playwright install
````
</augment_code_snippet>

2) Run specs
<augment_code_snippet mode="EXCERPT">
````bash
npx playwright test banking_app/out/specs
````
</augment_code_snippet>

- Generated TS specs import the JSON fixture (requires tsconfig resolveJsonModule: true) when you pass --test-data-import-path.

Best practices
- Parameterize: prefer identifier keys in TS/TC (data: transfer_amount) over literals to enable Examples, fixtures, and environment switching.
- Environments: copy test_data.json to test_data.dev.json, test_data.qa.json; pick with a small pre‑runner script or ENV to swap import path.
- Secrets: do not commit secrets; use CI secrets or env variables to override fixture values at runtime.
