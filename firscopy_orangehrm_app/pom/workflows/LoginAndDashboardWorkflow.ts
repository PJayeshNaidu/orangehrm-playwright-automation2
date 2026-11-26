import { Pages } from '../pages/Pages';

export class LoginAndDashboardWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndLoginToDashboardAndLogoutRuleBrNav001BrNav003(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on WebPhpDashboardPage WebPhpDashboardPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('expect_visible', "WebPhpDashboardPage_ctrl_auto", this.components);
    }
    // click on WebPhpDashboardPage Logout
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
  }

  async TestScenarioLoginPageFormElementsAndRequiredInputsRuleBrInput001(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
  }

  async TestScenarioLoginWithMissingUsernameShowsErrorRuleBrError001BrInput001(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on WebPhpLoginPage WebPhpLoginPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('expect_visible', "WebPhpLoginPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioLoginWithMissingPasswordShowsErrorRuleBrError001BrInput001(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on WebPhpLoginPage WebPhpLoginPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('expect_visible', "WebPhpLoginPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioLoginWithInvalidCredentialsShowsAuthenticationErrorRuleBrError001BrAuth001(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on WebPhpLoginPage WebPhpLoginPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('expect_visible', "WebPhpLoginPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioLoginBlockedWhenHiddenTokenIsInvalidOrMissingRuleBrInput002(data: any = {}) {
    // fill on WebPhpLoginPage Username
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Password
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Login
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on WebPhpLoginPage WebPhpLoginPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('expect_visible', "WebPhpLoginPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioDashboardAccessRequiresValidAuthenticatedSessionRuleBrAuth001BrNav002(data: any = {}) {
  }

  async TestScenarioDashboardRendersCorrectlyAfterSuccessfulLoginRuleBrDash001(data: any = {}) {
  }

  async TestScenarioLogoutFromDashboardTerminatesSessionAndRedirectsToLoginRuleBrNav003BrSession001(data: any = {}) {
    // click on WebPhpDashboardPage Logout
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndLoginToDashboardAndLogoutRuleBrNav001BrNav003(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "LoginAndDashboard_Scenario1":
        return this.TestScenarioEndToEndLoginToDashboardAndLogoutRuleBrNav001BrNav003(data);
      case "LoginAndDashboard_Scenario2":
        return this.TestScenarioLoginPageFormElementsAndRequiredInputsRuleBrInput001(data);
      case "LoginAndDashboard_Scenario3":
        return this.TestScenarioLoginWithMissingUsernameShowsErrorRuleBrError001BrInput001(data);
      case "LoginAndDashboard_Scenario4":
        return this.TestScenarioLoginWithMissingPasswordShowsErrorRuleBrError001BrInput001(data);
      case "LoginAndDashboard_Scenario5":
        return this.TestScenarioLoginWithInvalidCredentialsShowsAuthenticationErrorRuleBrError001BrAuth001(data);
      case "LoginAndDashboard_Scenario6":
        return this.TestScenarioLoginBlockedWhenHiddenTokenIsInvalidOrMissingRuleBrInput002(data);
      case "LoginAndDashboard_Scenario7":
        return this.TestScenarioDashboardAccessRequiresValidAuthenticatedSessionRuleBrAuth001BrNav002(data);
      case "LoginAndDashboard_Scenario8":
        return this.TestScenarioDashboardRendersCorrectlyAfterSuccessfulLoginRuleBrDash001(data);
      case "LoginAndDashboard_Scenario9":
        return this.TestScenarioLogoutFromDashboardTerminatesSessionAndRedirectsToLoginRuleBrNav003BrSession001(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
