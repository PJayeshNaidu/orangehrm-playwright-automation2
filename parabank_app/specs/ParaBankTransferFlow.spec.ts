import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { ParaBankTransferFlowWorkflow } from '../pom/workflows/ParaBankTransferFlowWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('ParaBankTransferFlow', () => {
  test('Scenario 1 - Test Scenario: End-to-end successful login, transfer, and logout', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowWorkflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_Scenario1');
    await wf.executeScenario('ParaBankTransferFlow_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login failure with invalid credentials shows error and prevents access', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowWorkflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_Scenario2');
    await wf.executeScenario('ParaBankTransferFlow_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Transfer failure with invalid amount shows error and prevents completion', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowWorkflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_Scenario3');
    await wf.executeScenario('ParaBankTransferFlow_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowWorkflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_Scenario4');
    await wf.executeScenario('ParaBankTransferFlow_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Logout prevents further access to authenticated pages', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowWorkflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_Scenario5');
    await wf.executeScenario('ParaBankTransferFlow_Scenario5', data);
  });
});
