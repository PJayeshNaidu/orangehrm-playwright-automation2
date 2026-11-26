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

  test('Scenario 1 - Recorded journey (replayed from raw log)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario1');
    await wf.executeScenario('PS-01_Scenario1', data);
  });

  test('Scenario 2 - Applicant completes full PS-01 enrollment wizard and is blocked by verification code failure at Agreement/Submit', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario2');
    await wf.executeScenario('PS-01_Scenario2', data);
  });

  test('Scenario 3 - Disclosures step blocks progression when required forms are incomplete', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario3');
    await wf.executeScenario('PS-01_Scenario3', data);
  });

  test('Scenario 4 - Specialties step enforces primary specialty and effective date rules and rejects duplicates', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario4');
    await wf.executeScenario('PS-01_Scenario4', data);
  });

  test('Scenario 5 - Verification code generation failures block submission on Agreement/Submit', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario5');
    await wf.executeScenario('PS-01_Scenario5', data);
  });

  test('Scenario 6 - Raw log coverage: ProviderEnrollmentPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario6');
    await wf.executeScenario('PS-01_Scenario6', data);
  });

  test('Scenario 7 - Raw log coverage: ProviderEnrollmentPrintPreviewProgressPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario7');
    await wf.executeScenario('PS-01_Scenario7', data);
  });

});