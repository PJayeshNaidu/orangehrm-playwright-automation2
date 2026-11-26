import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { PS01Workflow } from '../pom/workflows/PS01Workflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('PS-01', () => {
  test('Scenario 1 - Test Scenario: End-to-end PS-01 enrollment creation through Agreement/Submit with blocked final submission', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario1');
    await wf.executeScenario('PS-01_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Disclosures blocking behavior when required forms are incomplete', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario2');
    await wf.executeScenario('PS-01_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Attachments requirement enforcement before Agreement Submit', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario3');
    await wf.executeScenario('PS-01_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Verification-code generation failure blocks final submission', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario4');
    await wf.executeScenario('PS-01_Scenario4', data);
  });
});
