
import { test } from '@playwright/test';
import { Pages } from '../pom/pages/Pages';
import { LoanreqapprovalWorkflow } from '../pom/workflows/LoanreqapprovalWorkflow';
import { getData } from '../utils/testdata-loader';

test.describe('LoanReqApproval', () => {

  test('Scenario 1 - Test Scenario', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoanreqapprovalWorkflow(pages);
    const data = getData('LoanReqApproval_Scenario1');
    await wf.TestScenario_1(data);
  });


  test('Scenario 2 - Test Scenario', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoanreqapprovalWorkflow(pages);
    const data = getData('LoanReqApproval_Scenario2');
    await wf.TestScenario_2(data);
  });


  test('Scenario 3 - Test Scenario', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new LoanreqapprovalWorkflow(pages);
    const data = getData('LoanReqApproval_Scenario3');
    await wf.TestScenario_3(data);
  });


});