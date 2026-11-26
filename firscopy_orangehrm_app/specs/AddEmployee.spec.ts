import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { Pages } from '../pom/pages/Pages';
import { AddEmployeeWorkflow } from '../pom/workflows/AddEmployeeWorkflow';

function loadScenarioData(scenarioId: string): Record<string, unknown> {
  const dataPath = path.resolve(__dirname, '../testdata', `${scenarioId}.json`);
  try {
    return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
  } catch {
    return {};
  }
}

test.describe('AddEmployee', () => {
  test.beforeEach(async ({ page }) => {
    const startUrl = process.env.BASE_URL || 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/login';
    if (startUrl) {
      await page.goto(startUrl);
    }
    await page.waitForLoadState('domcontentloaded');
  });

  test('Scenario 1 - Test Scenario: End-to-end add and verify employee with authenticated admin (Rule: BR-FLOW-001, BR-FLOW-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario1');
    await wf.executeScenario('AddEmployee_Scenario1', data);
  });

  test('Scenario 2 - Test Scenario: Login input validation with empty username (Rule: BR-AUTH-002, BR-UX-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario2');
    await wf.executeScenario('AddEmployee_Scenario2', data);
  });

  test('Scenario 3 - Test Scenario: Login input validation with empty password (Rule: BR-AUTH-003, BR-UX-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario3');
    await wf.executeScenario('AddEmployee_Scenario3', data);
  });

  test('Scenario 4 - Test Scenario: Authentication failure with invalid credentials (Rule: BR-AUTH-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario4');
    await wf.executeScenario('AddEmployee_Scenario4', data);
  });

  test('Scenario 5 - Test Scenario: Unauthenticated access to PIM redirects to login (Rule: BR-AUTH-001, BR-PIM-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario5');
    await wf.executeScenario('AddEmployee_Scenario5', data);
  });

  test('Scenario 6 - Test Scenario: Add Employee mandatory first name validation (Rule: BR-EMP-001, BR-EMP-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario6');
    await wf.executeScenario('AddEmployee_Scenario6', data);
  });

  test('Scenario 7 - Test Scenario: Add Employee mandatory last name validation (Rule: BR-EMP-002, BR-EMP-004)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario7');
    await wf.executeScenario('AddEmployee_Scenario7', data);
  });

  test('Scenario 8 - Test Scenario: Add Employee middle name optional validation (Rule: BR-EMP-003)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario8');
    await wf.executeScenario('AddEmployee_Scenario8', data);
  });

  test('Scenario 9 - Test Scenario: Add Employee invalid characters in middle name (Rule: BR-EMP-003, BR-UX-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario9');
    await wf.executeScenario('AddEmployee_Scenario9', data);
  });

  test('Scenario 10 - Test Scenario: Employee List search with valid name and no results (Rule: BR-SEARCH-001, BR-SEARCH-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario10');
    await wf.executeScenario('AddEmployee_Scenario10', data);
  });

  test('Scenario 11 - Test Scenario: Employee List search input invalid characters (Rule: BR-SEARCH-001, BR-UX-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario11');
    await wf.executeScenario('AddEmployee_Scenario11', data);
  });

  test('Scenario 12 - Test Scenario: Personal Details name consistency after Add Employee (Rule: BR-PERSONAL-001)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario12');
    await wf.executeScenario('AddEmployee_Scenario12', data);
  });

  test('Scenario 13 - Test Scenario: Logout terminates session and blocks further PIM access (Rule: BR-SESSION-002)', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new AddEmployeeWorkflow(pages);
    const data = loadScenarioData('AddEmployee_Scenario13');
    await wf.executeScenario('AddEmployee_Scenario13', data);
  });
});
