import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { ParaBankTransferFlowV2Workflow } from '../pom/workflows/ParaBankTransferFlowV2Workflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('ParaBankTransferFlow_v2', () => {
  test('Scenario 1 - Test Scenario: End-to-end successful login, transfer, and logout', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowV2Workflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_v2_Scenario1');
    await wf.executeScenario('ParaBankTransferFlow_v2_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Failed login with invalid credentials shows error and stays on login page', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowV2Workflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_v2_Scenario2');
    await wf.executeScenario('ParaBankTransferFlow_v2_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds pages directly', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowV2Workflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_v2_Scenario3');
    await wf.executeScenario('ParaBankTransferFlow_v2_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Transfer failure keeps user on Transfer Funds page with error', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowV2Workflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_v2_Scenario4');
    await wf.executeScenario('ParaBankTransferFlow_v2_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Post-logout access to protected pages requires re-authentication', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ParaBankTransferFlowV2Workflow(pages);
    const data = loadScenarioData('ParaBankTransferFlow_v2_Scenario5');
    await wf.executeScenario('ParaBankTransferFlow_v2_Scenario5', data);
  });
});
