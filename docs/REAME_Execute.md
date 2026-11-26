# Execute Generated Tests (Cucumber + Playwright)

**Scope**: How to run the **generated tests** for `mss_banking_app` using:
- Cucumber runner on Gherkin **feature** files (with Playwright under the hood)
- Playwright test runner on generated **.spec.ts** files

For older `out_1` / `out_2` outputs, see `HOW_TO_RUN_TESTS.md` and `RUN_TESTS_GUIDE.md`.

---

## 1. Prerequisites

From the repository root (`c:\mss-qe-scripts-generator-new-new`):

```bash
# Install Node.js dependencies
npm install

# Install Playwright browsers
npx playwright install
```

Also ensure your **banking application** is running and reachable, for example:

- `http://127.0.0.1:5002` or
- `http://localhost:3000`

You will pass this URL to Playwright / Cucumber as the base URL.

---

## 2. Where the generated artifacts live

Relative to the repo root:

- **Features (Cucumber)**: `mss_banking_app/features/tstc_enriched_*.feature`
- **Step definitions (Cucumber)**: `mss_banking_app/steps/steps.generated.ts` (plus any extra `mss_banking_app/steps/**/*.ts`)
- **Cucumber support (hooks, test data loader)**: `mss_banking_app/steps/support/*.ts`
- **Test data JSON**: `mss_banking_app/data/test_data_<Scenario>.json`
- **Locators JSON**: `mss_banking_app/locators/slim_locator_<Scenario>.json`
- **Playwright spec tests**: `mss_banking_app/tests/tstc_enriched_*.spec.ts`
- **Playwright config (for these specs)**: `mss_banking_app/tests/playwright.config.ts`
- **Cucumber config**: `mss_banking_app/tests/cucumber.js`

> Note: `mss_banking_app/steps/support/test_data_loader.ts` automatically loads the right `test_data_<Scenario>.json` based on the feature file name.

---

## 3. Run Gherkin features with Cucumber + Playwright

Cucumber executes the Gherkin `.feature` files; the generated step definitions use Playwright to drive the browser via `this.page`.

### 3.1. (One-time) Ensure Playwright hooks exist

If you do **not** already have a hooks file that creates a browser and page per scenario, create:

`mss_banking_app/steps/support/hooks.ts`:

```ts
import { BeforeAll, AfterAll, Before, After, setDefaultTimeout } from '@cucumber/cucumber';
import { chromium, Browser, BrowserContext, Page } from 'playwright';

let browser: Browser;
let context: BrowserContext;
let page: Page;

setDefaultTimeout(60_000);

BeforeAll(async () => {
  browser = await chromium.launch({ headless: false });
});

Before(async function () {
  context = await browser.newContext();
  page = await context.newPage();
  this.page = page;
  await page.goto(process.env.BASE_URL ?? 'http://127.0.0.1:5002');
});

After(async () => {
  await page.close();
  await context.close();
});

AfterAll(async () => {
  await browser.close();
});
```

Adjust the URL (or use `BASE_URL`) to match your app.

### 3.2. Run Cucumber

From the repo root:

```powershell
cd c:\mss-qe-scripts-generator-new-new

# Optional: set base URL used by hooks
$env:BASE_URL = "http://127.0.0.1:5002"

# Run all generated features for mss_banking_app
npx cucumber-js mss_banking_app/features `
  --config mss_banking_app/tests/cucumber.js
```

Run a **single** feature, e.g. TransferFunds:

```powershell
npx cucumber-js mss_banking_app/features/tstc_enriched_TransferFunds.feature `
  --config mss_banking_app/tests/cucumber.js
```

Cucumber will:
- Parse the generated `.feature` files
- Bind steps to `mss_banking_app/steps/steps.generated.ts`
- Use Playwright via `this.page`
- Inject scenario-specific test data via `this.testData`

---

## 4. Run generated Playwright specs directly

The generator also creates Playwright specs in `mss_banking_app/tests`. These use the `@playwright/test` runner instead of Cucumber.

From the tests folder:

```powershell
cd c:\mss-qe-scripts-generator-new-new\mss_banking_app\tests

# Run all generated specs (LoanReqApproval + TransferFunds)
npx playwright test --headed --base-url=http://127.0.0.1:5002

# Run only TransferFunds
npx playwright test tstc_enriched_TransferFunds.spec.ts --headed --base-url=http://127.0.0.1:5002

# Run only LoanReqApproval
npx playwright test tstc_enriched_LoanReqApproval.spec.ts --headed --base-url=http://127.0.0.1:5002
```

The local `playwright.config.ts` in this folder is picked up automatically and configures:
- Reporters (HTML + list + JSON)
- Browsers (Chromium + WebKit)
- Headed mode, screenshots, video, trace

---

## 5. Troubleshooting

- **Browser opens but URL is blank / fails to load**  
  Make sure you set the base URL:
  - In Cucumber hooks: `page.goto('http://your-app-url')`, or
  - For Playwright specs: pass `--base-url=...` as shown above.

- **Cucumber cannot find step definitions**  
  Ensure you are running from the repo root and that `mss_banking_app/tests/cucumber.js` includes `--require 'mss_banking_app/steps/**/*.ts'` and `--require 'mss_banking_app/steps/support/**/*.ts'`.

- **Wrong or missing test data**  
  Confirm that `mss_banking_app/data/test_data_<Scenario>.json` exists and that the `<Scenario>` suffix matches the feature file name, e.g.:  
  `tstc_enriched_TransferFunds.feature` → `test_data_TransferFunds.json`.

- **Legacy out_1 / out_2 flows**  
  For the older UC001/UC002 outputs under `out_*/`, use `HOW_TO_RUN_TESTS.md` and `RUN_TESTS_GUIDE.md` instead of this file.

