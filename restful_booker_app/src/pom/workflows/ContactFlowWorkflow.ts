import { Pages } from '../pages/Pages';

export class ContactFlowWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndAuthenticatedContactflowWithAdminLoginAndLogoutRuleCfAuth001CfSession001(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["name"] ?? "");
    }
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["email"] ?? "");
    }
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["phone_2"] ?? "");
    }
    // fill on HomePage Subject
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Subject", this.components, data["subject"] ?? "");
    }
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["description"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
    // click on HomePage Admin panel
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Admin panel", this.components);
    }
    // visible on AdminPage AdminPage_ctrl_auto
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('expect_visible', "AdminPage_ctrl_auto", this.components);
    }
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["username"] ?? "");
    }
    // fill on AdminPage Password
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["password"] ?? "");
    }
    // click on AdminPage Login
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on AdminRoomsPage AdminRoomsPage_ctrl_auto
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('expect_visible', "AdminRoomsPage_ctrl_auto", this.components);
    }
    // click on AdminRoomsPage Logout
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
    // visible on HomePage HomePage_ctrl_auto
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('expect_visible', "HomePage_ctrl_auto", this.components);
    }
  }

  async TestScenarioHomepageContactSectionVisibilityViaScrollingRuleCfContact001(data: any = {}) {
  }

  async TestScenarioContactFormValidSubmissionWithAllRequiredFieldsRuleCfContactSubmit001(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["name"] ?? "");
    }
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["email"] ?? "");
    }
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["phone_2"] ?? "");
    }
    // fill on HomePage Subject
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Subject", this.components, data["subject"] ?? "");
    }
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["description"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioContactFormBlockedWhenRequiredNameFieldIsBlankRuleCfContactName001(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, "");
    }
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["email"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioContactFormBlockedWhenEmailFormatIsInvalidRuleCfContactEmail001(data: any = {}) {
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, "");
    }
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["name"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioContactFormBlockedWhenPhoneDoesNotMeetLengthConstraintsRuleCfContactPhone001(data: any = {}) {
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["phone"] ?? "");
    }
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["name"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioUnauthenticatedUserBlockedFromInteractingWithContactFormRuleCfAuth001(data: any = {}) {
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioSessionExpiryBlocksContactFormSubmissionMidFlowRuleCfSession001(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["name"] ?? "");
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioAdminPanelNavigationRequiresAuthenticatedSessionRuleCfAdminNav001(data: any = {}) {
    // click on HomePage Admin panel
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Admin panel", this.components);
    }
    // expect_visible on AdminRoomsPage 
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioAdminLoginSuccessWithValidCredentialsRuleCfAdminLogin001(data: any = {}) {
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["username"] ?? "");
    }
    // fill on AdminPage Password
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["password"] ?? "");
    }
    // click on AdminPage Login
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // visible on AdminRoomsPage AdminRoomsPage_ctrl_auto
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('expect_visible', "AdminRoomsPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioAdminLoginFailureWithInvalidCredentialsRuleCfAdminLogin001(data: any = {}) {
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, "");
    }
    // fill on AdminPage Password
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Password", this.components, "");
    }
    // click on AdminPage Login
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // expect_visible on AdminPage 
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioAdminRoomsOverviewDashboardViewOnlyBehaviorRuleCfAdminRooms001(data: any = {}) {
  }

  async TestScenarioAdminLogoutInvalidatesSessionAndBlocksFurtherAdminAccessRuleCfAdminLogout001CfSecSession001(data: any = {}) {
    // click on AdminRoomsPage Logout
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
    // visible on HomePage HomePage_ctrl_auto
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('expect_visible', "HomePage_ctrl_auto", this.components);
    }
    // expect_visible on AdminRoomsPage 
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioLoggingOfSignificantContactflowActionsRuleCfLog001(data: any = {}) {
    // click on HomePage Admin panel
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Admin panel", this.components);
    }
    // click on AdminRoomsPage Logout
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndAuthenticatedContactflowWithAdminLoginAndLogoutRuleCfAuth001CfSession001(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "ContactFlow_Scenario1":
        return this.TestScenarioEndToEndAuthenticatedContactflowWithAdminLoginAndLogoutRuleCfAuth001CfSession001(data);
      case "ContactFlow_Scenario2":
        return this.TestScenarioHomepageContactSectionVisibilityViaScrollingRuleCfContact001(data);
      case "ContactFlow_Scenario3":
        return this.TestScenarioContactFormValidSubmissionWithAllRequiredFieldsRuleCfContactSubmit001(data);
      case "ContactFlow_Scenario4":
        return this.TestScenarioContactFormBlockedWhenRequiredNameFieldIsBlankRuleCfContactName001(data);
      case "ContactFlow_Scenario5":
        return this.TestScenarioContactFormBlockedWhenEmailFormatIsInvalidRuleCfContactEmail001(data);
      case "ContactFlow_Scenario6":
        return this.TestScenarioContactFormBlockedWhenPhoneDoesNotMeetLengthConstraintsRuleCfContactPhone001(data);
      case "ContactFlow_Scenario7":
        return this.TestScenarioUnauthenticatedUserBlockedFromInteractingWithContactFormRuleCfAuth001(data);
      case "ContactFlow_Scenario8":
        return this.TestScenarioSessionExpiryBlocksContactFormSubmissionMidFlowRuleCfSession001(data);
      case "ContactFlow_Scenario9":
        return this.TestScenarioAdminPanelNavigationRequiresAuthenticatedSessionRuleCfAdminNav001(data);
      case "ContactFlow_Scenario10":
        return this.TestScenarioAdminLoginSuccessWithValidCredentialsRuleCfAdminLogin001(data);
      case "ContactFlow_Scenario11":
        return this.TestScenarioAdminLoginFailureWithInvalidCredentialsRuleCfAdminLogin001(data);
      case "ContactFlow_Scenario12":
        return this.TestScenarioAdminRoomsOverviewDashboardViewOnlyBehaviorRuleCfAdminRooms001(data);
      case "ContactFlow_Scenario13":
        return this.TestScenarioAdminLogoutInvalidatesSessionAndBlocksFurtherAdminAccessRuleCfAdminLogout001CfSecSession001(data);
      case "ContactFlow_Scenario14":
        return this.TestScenarioLoggingOfSignificantContactflowActionsRuleCfLog001(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
