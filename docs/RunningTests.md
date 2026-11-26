# How to Run Tests Against Banking Application

**Date**: 2025-11-12  
**Purpose**: Step-by-step guide to execute generated tests

---

## Prerequisites

### 1. Install Node.js Dependencies

First, you need to install the required npm packages:

```bash
# Navigate to project root
cd c:\mss-qe-scripts-generator-new

# Install dependencies (if package.json exists)
npm install

# OR install manually
npm install -D @playwright/test @cucumber/cucumber typescript ts-node @types/node
```

### 2. Install Playwright Browsers

```bash
npx playwright install
```

### 3. Ensure Banking App is Running

You need the banking application running and accessible. Check:
- What is the URL of the banking app?
- Is it running locally (e.g., http://localhost:3000)?
- Or is it a deployed instance?

---

## Option 1: Run with Playwright Test Runner (Recommended)

### Step 1: Create Playwright Configuration

Create `playwright.config.ts` in the project root:

```typescript
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './out_1/specs',
  timeout: 30000,
  retries: 1,
  use: {
    baseURL: 'http://localhost:3000', // ⚠️ UPDATE THIS to your banking app URL
    headless: false,
    viewport: { width: 1280, height: 720 },
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    trace: 'on-first-retry',
  },
  reporter: [
    ['html'],
    ['list']
  ],
});
```

### Step 2: Update Spec to Navigate to Banking App

The generated spec doesn't have a `goto` statement. You need to add it:

**Edit**: `out_1/specs/uc001_ts_tc_1_enriched.spec.ts`

Add this line after line 17 (after the pageFor and methodName definitions):

```typescript
test('uc001_ts_tc_1_enriched', async ({ page }) => {
  // instantiate all POM classes
  const pages: Record<string, any> = {};
  for (const [name, Cls] of Object.entries(POM)) pages[name] = new (Cls as any)(page);
  const pageFor = (alias: string) => pages[aliasToPage[alias]];
  const methodName = (alias: string, kind: string, def: string) => (aliasToMethods[alias] && aliasToMethods[alias][kind]) ? aliasToMethods[alias][kind] : def;

  // ⚠️ ADD THIS LINE - Navigate to banking app
  await page.goto('http://localhost:3000'); // UPDATE URL

  // ... rest of the test
```

### Step 3: Create TypeScript Configuration

Create `tsconfig.json` in the project root:

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "moduleResolution": "node",
    "resolveJsonModule": true,
    "esModuleInterop": true,
    "allowSyntheticDefaultImports": true,
    "strict": false,
    "skipLibCheck": true,
    "types": ["node", "@playwright/test"]
  },
  "include": ["out_1/**/*", "out_2/**/*"],
  "exclude": ["node_modules"]
}
```

### Step 4: Run Playwright Tests

```bash
# Run all specs in out_1
npx playwright test out_1/specs

# Run with UI mode (interactive)
npx playwright test out_1/specs --ui

# Run in headed mode (see browser)
npx playwright test out_1/specs --headed

# Run specific test file
npx playwright test out_1/specs/uc001_ts_tc_1_enriched.spec.ts
```

---

## Option 2: Run with Cucumber.js

### Step 1: Create Cucumber Configuration

Create `cucumber.js` in the `out_1` folder (or use the root):

```javascript
module.exports = {
  default: [
    "--require-module ts-node/register/transpile-only",
    "--require-module tsconfig-paths/register",
    "--require 'out_1/steps/**/*.ts'",
    "--format progress-bar",
    "--format json:out_1/cucumber-report.json"
  ].join(' ')
};
```

### Step 2: Add Cucumber Hooks for Browser Setup

Create `out_1/steps/support/hooks.ts`:

```typescript
import { Before, After, BeforeAll, AfterAll, setDefaultTimeout } from '@cucumber/cucumber';
import { chromium, Browser, Page, BrowserContext } from 'playwright';

let browser: Browser;
let context: BrowserContext;
let page: Page;

setDefaultTimeout(60000);

BeforeAll(async function () {
  browser = await chromium.launch({ headless: false });
});

Before(async function () {
  context = await browser.newContext();
  page = await context.newPage();
  this.page = page;
  
  // Navigate to banking app
  await page.goto('http://localhost:3000'); // ⚠️ UPDATE THIS URL
});

After(async function () {
  await page.close();
  await context.close();
});

AfterAll(async function () {
  await browser.close();
});
```

### Step 3: Run Cucumber Tests

```bash
# Run from project root
npx cucumber-js out_1/features --config out_1/cucumber.js

# OR run with specific format
npx cucumber-js out_1/features \
  --require-module ts-node/register \
  --require out_1/steps/**/*.ts \
  --format progress-bar
```

---

## Option 3: Quick Test with Node.js Script

Create a quick test script `run-test.ts`:

```typescript
import { chromium } from 'playwright';
import { LoginPage } from './out_1/pom/LoginPage';
import { DashboardPage } from './out_1/pom/DashboardPage';
import { TransferFundsPage } from './out_1/pom/TransferFundsPage';

(async () => {
  const browser = await chromium.launch({ headless: false });
  const page = await browser.newPage();
  
  // Navigate to banking app
  await page.goto('http://localhost:3000'); // ⚠️ UPDATE THIS URL
  
  // Execute test scenario
  const loginPage = new LoginPage(page);
  await loginPage.fillUsername('test.user');
  await loginPage.fillPassword('Secretp@55');
  await loginPage.clickLogin();
  
  const dashboardPage = new DashboardPage(page);
  await dashboardPage.clickTransferFunds();
  
  const transferPage = new TransferFundsPage(page);
  await transferPage.fillReceiverId('John Doe');
  await transferPage.fillSpinbutton('100');
  await transferPage.clickTransfer();
  
  console.log('✅ Test completed!');
  
  await page.waitForTimeout(3000);
  await browser.close();
})();
```

Run it:
```bash
npx ts-node run-test.ts
```

---

## Troubleshooting

### Issue 1: "Cannot find module" errors

**Solution**: Make sure tsconfig.json has `resolveJsonModule: true`

### Issue 2: Locators not found

**Problem**: The locators in `banking_app/artifacts/uc001_slim_locator.json` may not match the actual app

**Solution**: 
1. Verify the banking app structure matches the locators
2. Update locators if needed
3. Re-record with Playwright codegen if necessary

### Issue 3: Test data doesn't match app

**Problem**: Test data in `out_1/test_data/test_data.json` may not be valid

**Solution**: Update test data to match actual banking app credentials:

```json
{
  "valid_username": "actual_username",
  "valid_password": "actual_password",
  "existing_beneficiary_id": "actual_beneficiary",
  "valid_source_account": "actual_account"
}
```

### Issue 4: Page not loading

**Problem**: Banking app URL is incorrect or app is not running

**Solution**:
1. Verify app is running: Open browser and go to the URL
2. Update URL in test configuration
3. Check for CORS or authentication issues

---

## Recommended Approach

**For Quick Testing**: Use **Option 1 (Playwright Test Runner)**

**Advantages**:
- Built-in reporting
- Parallel execution
- Better debugging tools
- Easier to run and maintain

**Steps**:
1. Create `playwright.config.ts`
2. Add `await page.goto('YOUR_BANKING_APP_URL')` to spec
3. Run: `npx playwright test out_1/specs --headed`

---

## Next Steps After First Run

1. **Review Results**: Check what passed/failed
2. **Update Locators**: Fix any locator issues
3. **Update Test Data**: Use real credentials
4. **Add Assertions**: Enhance tests with more validations
5. **Run out_2**: Test the reuse scenario

---

**Need Help?** 
- Check Playwright docs: https://playwright.dev
- Check Cucumber docs: https://cucumber.io


