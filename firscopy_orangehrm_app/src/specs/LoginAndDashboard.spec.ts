import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { LoginAndDashboardWorkflow } from '../pom/workflows/LoginAndDashboardWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('LoginAndDashboard', () => {
  test.beforeEach(async ({ page }) => {
    const startUrl = process.env.BASE_URL || 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/login';
    if (startUrl) {
      await page.goto(startUrl);
    }
    await page.waitForLoadState('domcontentloaded');
  });

  test('Scenario 1 - Test Scenario: End-to-end login to dashboard and logout (Rule: BR-NAV-001, BR-NAV-003)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario1');
    await wf.executeScenario('LoginAndDashboard_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login page form elements and required inputs (Rule: BR-INPUT-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario2');
    await wf.executeScenario('LoginAndDashboard_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Login with missing username shows error (Rule: BR-ERROR-001, BR-INPUT-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario3');
    await wf.executeScenario('LoginAndDashboard_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Login with missing password shows error (Rule: BR-ERROR-001, BR-INPUT-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario4');
    await wf.executeScenario('LoginAndDashboard_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Login with invalid credentials shows authentication error (Rule: BR-ERROR-001, BR-AUTH-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario5');
    await wf.executeScenario('LoginAndDashboard_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Login blocked when hidden token is invalid or missing (Rule: BR-INPUT-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario6');
    await wf.executeScenario('LoginAndDashboard_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Dashboard access requires valid authenticated session (Rule: BR-AUTH-001, BR-NAV-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario7');
    await wf.executeScenario('LoginAndDashboard_Scenario7', data);
  });

  test('Scenario 8 - Test Scenario: Dashboard renders correctly after successful login (Rule: BR-DASH-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario8');
    await wf.executeScenario('LoginAndDashboard_Scenario8', data);
  });

  test('Scenario 9 - Test Scenario: Logout from dashboard terminates session and redirects to login (Rule: BR-NAV-003, BR-SESSION-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoginAndDashboardWorkflow(pages);
    const data = loadScenarioData('LoginAndDashboard_Scenario9');
    await wf.executeScenario('LoginAndDashboard_Scenario9', data);
  });
});
