
import { test } from '@playwright/test';
import { Pages } from '../pom/pages/Pages';
import { TransferfundsWorkflow } from '../pom/workflows/TransferfundsWorkflow';
import { getData } from '../utils/testdata-loader';

test.describe('TransferFunds', () => {

  test('Scenario 1 - Test Scenario', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new TransferfundsWorkflow(pages);
    const data = getData('TransferFunds_Scenario1');
    await wf.TestScenario_1(data);
  });


  test('Scenario 2 - Test Scenario', async ({ page }) => {
    const pages = new Pages(page);
    const wf = new TransferfundsWorkflow(pages);
    const data = getData('TransferFunds_Scenario2');
    await wf.TestScenario_2(data);
  });


});