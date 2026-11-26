import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { PurchaseItemWorkflow } from '../pom/workflows/PurchaseItemWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('PurchaseItem', () => {
  test('Scenario 1 - Test Scenario: Standard checkout user completes backpack purchase end-to-end', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PurchaseItemWorkflow(pages);
    const data = loadScenarioData('PurchaseItem_Scenario1');
    await wf.executeScenario('PurchaseItem_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login fails with invalid credentials and user retries successfully', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PurchaseItemWorkflow(pages);
    const data = loadScenarioData('PurchaseItem_Scenario2');
    await wf.executeScenario('PurchaseItem_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Checkout info validation error when required fields are missing', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PurchaseItemWorkflow(pages);
    const data = loadScenarioData('PurchaseItem_Scenario3');
    await wf.executeScenario('PurchaseItem_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Missing confirmation message is reported after finishing checkout', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PurchaseItemWorkflow(pages);
    const data = loadScenarioData('PurchaseItem_Scenario4');
    await wf.executeScenario('PurchaseItem_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: View-only user cannot add items or proceed through checkout', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PurchaseItemWorkflow(pages);
    const data = loadScenarioData('PurchaseItem_Scenario5');
    await wf.executeScenario('PurchaseItem_Scenario5', data);
  });
});
