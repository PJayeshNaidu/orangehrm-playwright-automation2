import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { ContactFlowWorkflow } from '../pom/workflows/ContactFlowWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('ContactFlow', () => {
  test.beforeEach(async ({ page }) => {
    const startUrl = process.env.BASE_URL || 'https://automationintesting.online/';
    if (startUrl) {
      await page.goto(startUrl);
    }
    await page.waitForLoadState('domcontentloaded');
  });

  test('Scenario 1 - Test Scenario: End-to-end authenticated ContactFlow with admin login and logout (Rule: CF-AUTH-001, CF-SESSION-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario1');
    await wf.executeScenario('ContactFlow_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Homepage contact section visibility via scrolling (Rule: CF-CONTACT-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario2');
    await wf.executeScenario('ContactFlow_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Contact form valid submission with all required fields (Rule: CF-CONTACT-SUBMIT-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario3');
    await wf.executeScenario('ContactFlow_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Contact form blocked when required Name field is blank (Rule: CF-CONTACT-NAME-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario4');
    await wf.executeScenario('ContactFlow_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Contact form blocked when Email format is invalid (Rule: CF-CONTACT-EMAIL-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario5');
    await wf.executeScenario('ContactFlow_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Contact form blocked when Phone does not meet length constraints (Rule: CF-CONTACT-PHONE-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario6');
    await wf.executeScenario('ContactFlow_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Unauthenticated user blocked from interacting with contact form (Rule: CF-AUTH-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario7');
    await wf.executeScenario('ContactFlow_Scenario7', data);
  });

  test('Scenario 8 - Test Scenario: Session expiry blocks contact form submission mid-flow (Rule: CF-SESSION-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario8');
    await wf.executeScenario('ContactFlow_Scenario8', data);
  });

  test('Scenario 9 - Test Scenario: Admin panel navigation requires authenticated session (Rule: CF-ADMIN-NAV-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario9');
    await wf.executeScenario('ContactFlow_Scenario9', data);
  });

  test('Scenario 10 - Test Scenario: Admin login success with valid credentials (Rule: CF-ADMIN-LOGIN-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario10');
    await wf.executeScenario('ContactFlow_Scenario10', data);
  });

  test('Scenario 11 - Test Scenario: Admin login failure with invalid credentials (Rule: CF-ADMIN-LOGIN-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario11');
    await wf.executeScenario('ContactFlow_Scenario11', data);
  });

  test('Scenario 12 - Test Scenario: Admin rooms overview dashboard view-only behavior (Rule: CF-ADMIN-ROOMS-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario12');
    await wf.executeScenario('ContactFlow_Scenario12', data);
  });

  test('Scenario 13 - Test Scenario: Admin logout invalidates session and blocks further admin access (Rule: CF-ADMIN-LOGOUT-001, CF-SEC-SESSION-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario13');
    await wf.executeScenario('ContactFlow_Scenario13', data);
  });

  test('Scenario 14 - Test Scenario: Logging of significant ContactFlow actions (Rule: CF-LOG-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new ContactFlowWorkflow(pages);
    const data = loadScenarioData('ContactFlow_Scenario14');
    await wf.executeScenario('ContactFlow_Scenario14', data);
  });
});
