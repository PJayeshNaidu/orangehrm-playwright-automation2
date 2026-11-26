import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { ContactUsWorkflow } from '../pom/workflows/ContactUsWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('ContactUs', () => {
  test.beforeEach(async ({ page }) => {
    const startUrl = process.env.BASE_URL || 'https://automationintesting.online/';
    if (startUrl) {
      await page.goto(startUrl);
    }
    await page.waitForLoadState('domcontentloaded');
  });

  test('Scenario 1 - Test Scenario: End-to-end authenticated contact inquiry and admin rooms access (Rule: BR-AUTH-01, BR-SESSION-01, BR-FORM-06, BR-ADMIN-01)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario1');
    await wf.executeScenario('ContactUs_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Contact section visibility and loading in viewport (Rule: BR-SESSION-01, BR-LOG-01)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario2');
    await wf.executeScenario('ContactUs_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Contact form valid submission with all required fields (Rule: BR-FORM-01 to BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario3');
    await wf.executeScenario('ContactUs_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Contact form blocked when Name field is invalid (Rule: BR-FORM-01, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario4');
    await wf.executeScenario('ContactUs_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Contact form blocked when Email field is invalid (Rule: BR-FORM-02, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario5');
    await wf.executeScenario('ContactUs_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Contact form blocked when Phone field is invalid (Rule: BR-FORM-03, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario6');
    await wf.executeScenario('ContactUs_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Contact form blocked when Subject field is invalid (Rule: BR-FORM-04, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario7');
    await wf.executeScenario('ContactUs_Scenario7', data);
  });

  test('Scenario 8 - Test Scenario: Contact form blocked when Description field is invalid (Rule: BR-FORM-05, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario8');
    await wf.executeScenario('ContactUs_Scenario8', data);
  });

  test('Scenario 9 - Test Scenario: Contact form submission blocked when session expires before submit (Rule: BR-SESSION-01, BR-FORM-06)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario9');
    await wf.executeScenario('ContactUs_Scenario9', data);
  });

  test('Scenario 10 - Test Scenario: Unauthenticated user blocked from using contact form (Rule: BR-AUTH-01)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario10');
    await wf.executeScenario('ContactUs_Scenario10', data);
  });

  test('Scenario 11 - Test Scenario: Navigation to admin panel from homepage and access control (Rule: BR-NAV-01, BR-LOG-03)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario11');
    await wf.executeScenario('ContactUs_Scenario11', data);
  });

  test('Scenario 12 - Test Scenario: Admin login failure with incorrect password (Rule: BR-ADMIN-01, BR-LOG-04)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario12');
    await wf.executeScenario('ContactUs_Scenario12', data);
  });

  test('Scenario 13 - Test Scenario: Admin login success with correct credentials and rooms overview access (Rule: BR-ADMIN-01, BR-LOG-04)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario13');
    await wf.executeScenario('ContactUs_Scenario13', data);
  });

  test('Scenario 14 - Test Scenario: Rooms overview dashboard fields presence and loading state', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario14');
    await wf.executeScenario('ContactUs_Scenario14', data);
  });

  test('Scenario 15 - Test Scenario: Admin logout terminates session and redirects to homepage (Rule: BR-ADMIN-02, BR-LOG-04)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactUsWorkflow(pages);
    const data = loadScenarioData('ContactUs_Scenario15');
    await wf.executeScenario('ContactUs_Scenario15', data);
  });
});
