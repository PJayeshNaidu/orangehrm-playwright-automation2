import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { SauceDemoCheckoutWorkflow } from '../pom/workflows/SauceDemoCheckoutWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const candidates = [
    path.resolve(__dirname, '../testdata', `${scenarioId}.json`),
    path.resolve(__dirname, '../../testdata', `${scenarioId}.json`)
  ];
  for (const candidate of candidates) {
    if (fs.existsSync(candidate)) {
      try {
        return JSON.parse(fs.readFileSync(candidate, 'utf-8'));
      } catch {}
    }
  }
  return {};
}

test.describe('SauceDemoCheckout', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('https://www.saucedemo.com');
    await page.waitForLoadState('domcontentloaded');
  });
  test('Scenario 1 - Test Scenario: End-to-end checkout flow with valid login and logout (Rule: Inputs must be validated)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario1');
    await wf.executeScenario('SauceDemoCheckout_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login page positive flow with valid credentials (Rule: Inputs must be validated)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario2');
    await wf.executeScenario('SauceDemoCheckout_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Login page negative flow with invalid credentials (Rule: Invalid inputs must show actionable error messages)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario3');
    await wf.executeScenario('SauceDemoCheckout_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Inventory page positive flow for adding items to cart', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario4');
    await wf.executeScenario('SauceDemoCheckout_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Inventory page negative flow for removing items from cart', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario5');
    await wf.executeScenario('SauceDemoCheckout_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Cart page positive flow for viewing and continuing shopping', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario6');
    await wf.executeScenario('SauceDemoCheckout_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Cart page negative flow for updating cart items', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario7');
    await wf.executeScenario('SauceDemoCheckout_Scenario7', data);
  });

  test('Scenario 8 - Test Scenario: Checkout information page positive flow with required fields populated (Rule: Inputs must be validated)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario8');
    await wf.executeScenario('SauceDemoCheckout_Scenario8', data);
  });

  test('Scenario 9 - Test Scenario: Checkout information page negative flow with missing required fields (Rule: Inputs must be validated)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario9');
    await wf.executeScenario('SauceDemoCheckout_Scenario9', data);
  });

  test('Scenario 10 - Test Scenario: Checkout overview page positive flow for verifying items and finishing order', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario10');
    await wf.executeScenario('SauceDemoCheckout_Scenario10', data);
  });

  test('Scenario 11 - Test Scenario: Checkout complete page positive flow for verifying confirmation', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario11');
    await wf.executeScenario('SauceDemoCheckout_Scenario11', data);
  });

  test('Scenario 12 - Test Scenario: Session navigation and logout via menu (Rule: Significant actions must be logged with actor and timestamp)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario12');
    await wf.executeScenario('SauceDemoCheckout_Scenario12', data);
  });

  test('Scenario 13 - Raw log coverage: InventoryHtmlPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new SauceDemoCheckoutWorkflow(pages);
    const data = loadScenarioData('SauceDemoCheckout_Scenario13');
    await wf.executeScenario('SauceDemoCheckout_Scenario13', data);
  });
});
