import { Pages } from '../pages/Pages';

export class ParaBankTransferFlowWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndSuccessfulLoginTransferAndLogout(data: any = {}) {
    // fill on ParabankPage username
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "username", this.components, data["username"] ?? "");
    }
    // fill on ParabankPage password
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "password", this.components, data["password"] ?? "");
    }
    // click on ParabankPage Log In
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Log In", this.components);
    }
    // click on ParabankPage Transfer Funds
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Transfer Funds", this.components);
    }
    // fill on ParabankPage input
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "input", this.components, data["input"] ?? "");
    }
    // click on ParabankPage ParabankPage_btn_Transfer
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "ParabankPage_btn_Transfer", this.components);
    }
    // click on ParabankPage Log Out
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Log Out", this.components);
    }
  }

  async TestScenarioLoginFailureWithInvalidCredentialsShowsErrorAndPreventsAccess(data: any = {}) {
    // fill on ParabankPage username
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "username", this.components, data["username"] ?? "");
    }
    // fill on ParabankPage password
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "password", this.components, data["password"] ?? "");
    }
    // click on ParabankPage Log In
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Log In", this.components);
    }
  }

  async TestScenarioTransferFailureWithInvalidAmountShowsErrorAndPreventsCompletion(data: any = {}) {
    // click on ParabankPage Transfer Funds
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Transfer Funds", this.components);
    }
    // fill on ParabankPage input
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('fill', "input", this.components, data["invalid_amount"] ?? "");
    }
    // click on ParabankPage ParabankPage_btn_Transfer
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "ParabankPage_btn_Transfer", this.components);
    }
  }

  async TestScenarioUnauthenticatedVisitorCannotAccessAccountsOverviewOrTransferFunds(data: any = {}) {
  }

  async TestScenarioLogoutPreventsFurtherAccessToAuthenticatedPages(data: any = {}) {
    // click on ParabankPage Log Out
    { const pageObj = this.pages.get("ParabankPage")!;
      await pageObj.performAction('click', "Log Out", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndSuccessfulLoginTransferAndLogout(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "ParaBankTransferFlow_Scenario1":
        return this.TestScenarioEndToEndSuccessfulLoginTransferAndLogout(data);
      case "ParaBankTransferFlow_Scenario2":
        return this.TestScenarioLoginFailureWithInvalidCredentialsShowsErrorAndPreventsAccess(data);
      case "ParaBankTransferFlow_Scenario3":
        return this.TestScenarioTransferFailureWithInvalidAmountShowsErrorAndPreventsCompletion(data);
      case "ParaBankTransferFlow_Scenario4":
        return this.TestScenarioUnauthenticatedVisitorCannotAccessAccountsOverviewOrTransferFunds(data);
      case "ParaBankTransferFlow_Scenario5":
        return this.TestScenarioLogoutPreventsFurtherAccessToAuthenticatedPages(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
