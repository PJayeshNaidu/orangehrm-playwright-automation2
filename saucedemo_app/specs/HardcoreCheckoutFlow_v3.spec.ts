import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { HardcoreCheckoutFlowV3Workflow } from '../pom/workflows/HardcoreCheckoutFlowV3Workflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('HardcoreCheckoutFlow_v3', () => {
  test('Scenario 1 - Test Scenario: End-to-end standard user checkout with cart update and logout', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowV3Workflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_v3_Scenario1');
    await wf.executeScenario('HardcoreCheckoutFlow_v3_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Invalid login attempt with incorrect credentials', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowV3Workflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_v3_Scenario2');
    await wf.executeScenario('HardcoreCheckoutFlow_v3_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Prevent checkout continuation when required information is missing', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowV3Workflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_v3_Scenario3');
    await wf.executeScenario('HardcoreCheckoutFlow_v3_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Observer can only view pages without interacting', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new HardcoreCheckoutFlowV3Workflow(pages);
    const data = loadScenarioData('HardcoreCheckoutFlow_v3_Scenario4');
    await wf.executeScenario('HardcoreCheckoutFlow_v3_Scenario4', data);
  });
});
