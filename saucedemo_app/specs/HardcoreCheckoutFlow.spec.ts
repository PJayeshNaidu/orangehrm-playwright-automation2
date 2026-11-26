import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { HardcoreCheckoutFlowWorkflow } from '../pom/workflows/HardcoreCheckoutFlowWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('HardcoreCheckoutFlow', () => {
  test('Scenario 1 - Test Scenario: End-to-end purchase and logout with valid standard_user credentials', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowWorkflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_Scenario1');
    await wf.executeScenario('HardcoreCheckoutFlow_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login attempt with invalid credentials shows error and allows retry', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowWorkflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_Scenario2');
    await wf.executeScenario('HardcoreCheckoutFlow_Scenario2', data);
  });
});
