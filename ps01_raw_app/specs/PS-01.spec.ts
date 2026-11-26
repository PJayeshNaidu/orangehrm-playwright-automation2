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
  test('Scenario 1 - Test Scenario: End-to-end enrollment creation to Agreement/Submit with verification-code failure (Rule: BR-SUB-010)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario1');
    await wf.executeScenario('PS-01_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Welcome page rendering and Start Enrollment action (Rule: BR-ENR-001, BR-ENR-002, BR-ENR-003)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario2');
    await wf.executeScenario('PS-01_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Registration validation for email, password, and provider reference (Rule: BR-ENR-010, BR-ENR-011, BR-ENR-012)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario3');
    await wf.executeScenario('PS-01_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: General Information required fields and Save and Continue idempotency (Rule: BR-GEN-002, BR-GEN-003, BR-GEN-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario4');
    await wf.executeScenario('PS-01_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Specialties primary specialty requirement and duplicate rejection (Rule: BR-SPC-010, BR-SPC-020, BR-SPC-021)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario5');
    await wf.executeScenario('PS-01_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Disclosures required forms blocking Save and Continue (Rule: BR-DISC-001, BR-DISC-010-014)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario6');
    await wf.executeScenario('PS-01_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Agreement/Submit page identity and service location summary with verification-code success path (Rule: BR-SUB-001, BR-SUB-002, BR-SUB-003, BR-SUB-020, BR-SUB-021)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario7');
    await wf.executeScenario('PS-01_Scenario7', data);
  });

  test('Scenario 8 - Raw log coverage: HomePage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario8');
    await wf.executeScenario('PS-01_Scenario8', data);
  });

  test('Scenario 9 - Raw log coverage: ProviderEnrollmentPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario9');
    await wf.executeScenario('PS-01_Scenario9', data);
  });

  test('Scenario 10 - Raw log coverage: ProviderEnrollmentPrintPreviewProgressPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new PS01Workflow(pages);
    const data = loadScenarioData('PS-01_Scenario10');
    await wf.executeScenario('PS-01_Scenario10', data);
  });
});
