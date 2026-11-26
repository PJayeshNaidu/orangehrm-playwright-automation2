import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { WizardDemoWorkflow } from '../pom/workflows/WizardDemoWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('WizardDemo', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('https://demos.telerik.com/aspnet-core/wizard');
    await page.waitForLoadState('domcontentloaded');
  });

  test('Scenario 1 - Test Scenario: End-to-end registration wizard completion with valid data (Rule: WD-NAV-001, WD-NAV-003, WD-CONF-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario1');
    await wf.executeScenario('WizardDemo_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Account details step blocks progression when invalid (Rule: WD-NAV-002, WD-VAL-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario2');
    await wf.executeScenario('WizardDemo_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Personal information step validation errors and correction loop (Rule: WD-PERS-001, WD-PERS-002, WD-PERS-003, WD-PERS-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario3');
    await wf.executeScenario('WizardDemo_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Payment and preferences step validation errors and correction loop (Rule: WD-PAY-001 to WD-PAY-005)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario4');
    await wf.executeScenario('WizardDemo_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Submission error handling and retry on wizard form (Rule: WD-NAV-003, WD-VAL-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario5');
    await wf.executeScenario('WizardDemo_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Post-submission confirmation acknowledgment requirement (Rule: WD-NAV-004, WD-CONF-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario6');
    await wf.executeScenario('WizardDemo_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Viewer role read-only access to wizard steps (Rule: WD-SCOPE-001, WD-UX-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario7');
    await wf.executeScenario('WizardDemo_Scenario7', data);
  });

  test('Scenario 8 - Raw log coverage: AspnetCoreWizardPage', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new WizardDemoWorkflow(pages);
    const data = loadScenarioData('WizardDemo_Scenario8');
    await wf.executeScenario('WizardDemo_Scenario8', data);
  });
});
