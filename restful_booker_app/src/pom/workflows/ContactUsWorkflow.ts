import { Pages } from '../pages/Pages';

export class ContactUsWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndAuthenticatedContactInquiryAndAdminRoomsAccessRuleBrAuth01BrSession01BrForm06BrAdmin01(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["Jane Doe"] ?? "");
    }
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["jane.doe@example.com"] ?? "");
    }
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["phone"] ?? "");
    }
    // fill on HomePage Subject
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Subject", this.components, data["Booking Inquiry for Suite"] ?? "");
    }
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["Hello, I would like to inquire about suite availability and check-in policies."] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // visible on HomePage HomePage_ctrl_auto
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('expect_visible', "HomePage_ctrl_auto", this.components);
    }
    // click on HomePage Admin panel
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Admin panel", this.components);
    }
    // visible on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('expect_visible', "Username", this.components);
    }
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["admin"] ?? "");
    }
    // fill on AdminPage Password
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["passwrod"] ?? "");
    }
    // click on AdminPage Login
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('click', "Login", this.components);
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

  async TestScenarioContactSectionVisibilityAndLoadingInViewportRuleBrSession01BrLog01(data: any = {}) {
  }

  async TestScenarioContactFormValidSubmissionWithAllRequiredFieldsRuleBrForm01ToBrForm06(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, data["Jane Doe"] ?? "");
    }
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["jane.doe@example.com"] ?? "");
    }
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["phone"] ?? "");
    }
    // fill on HomePage Subject
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Subject", this.components, data["Booking Inquiry for Suite"] ?? "");
    }
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["Hello, I would like to inquire about suite availability and check-in policies."] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
    // visible on HomePage HomePage_ctrl_auto
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('expect_visible', "HomePage_ctrl_auto", this.components);
    }
  }

  async TestScenarioContactFormBlockedWhenNameFieldIsInvalidRuleBrForm01BrForm06(data: any = {}) {
    // fill on HomePage Name
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Name", this.components, "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioContactFormBlockedWhenEmailFieldIsInvalidRuleBrForm02BrForm06(data: any = {}) {
    // fill on HomePage Email
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Email", this.components, data["invalid-email-format"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioContactFormBlockedWhenPhoneFieldIsInvalidRuleBrForm03BrForm06(data: any = {}) {
    // fill on HomePage Phone
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Phone", this.components, data["invalid-phone"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioContactFormBlockedWhenSubjectFieldIsInvalidRuleBrForm04BrForm06(data: any = {}) {
    // fill on HomePage Subject
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Subject", this.components, data["Hi"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioContactFormBlockedWhenDescriptionFieldIsInvalidRuleBrForm05BrForm06(data: any = {}) {
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["Short"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioContactFormSubmissionBlockedWhenSessionExpiresBeforeSubmitRuleBrSession01BrForm06(data: any = {}) {
    // fill on HomePage description
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "description", this.components, data["Valid description before session expiry"] ?? "");
    }
    // click on HomePage Submit
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Submit", this.components);
    }
  }

  async TestScenarioUnauthenticatedUserBlockedFromUsingContactFormRuleBrAuth01(data: any = {}) {
  }

  async TestScenarioNavigationToAdminPanelFromHomepageAndAccessControlRuleBrNav01BrLog03(data: any = {}) {
    // click on HomePage Admin panel
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Admin panel", this.components);
    }
    // visible on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('expect_visible', "Username", this.components);
    }
  }

  async TestScenarioAdminLoginFailureWithIncorrectPasswordRuleBrAdmin01BrLog04(data: any = {}) {
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["admin"] ?? "");
    }
    // fill on AdminPage Password
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Password", this.components, data["passwrod"] ?? "");
    }
    // click on AdminPage Login
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
  }

  async TestScenarioAdminLoginSuccessWithCorrectCredentialsAndRoomsOverviewAccessRuleBrAdmin01BrLog04(data: any = {}) {
    // fill on AdminPage Username
    { const pageObj = this.pages.get("AdminPage")!;
      await pageObj.performAction('fill', "Username", this.components, data["admin"] ?? "");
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

  async TestScenarioRoomsOverviewDashboardFieldsPresenceAndLoadingState(data: any = {}) {
  }

  async TestScenarioAdminLogoutTerminatesSessionAndRedirectsToHomepageRuleBrAdmin02BrLog04(data: any = {}) {
    // click on AdminRoomsPage Logout
    { const pageObj = this.pages.get("AdminRoomsPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
    // visible on HomePage HomePage_ctrl_auto
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('expect_visible', "HomePage_ctrl_auto", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndAuthenticatedContactInquiryAndAdminRoomsAccessRuleBrAuth01BrSession01BrForm06BrAdmin01(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "ContactUs_Scenario1":
        return this.TestScenarioEndToEndAuthenticatedContactInquiryAndAdminRoomsAccessRuleBrAuth01BrSession01BrForm06BrAdmin01(data);
      case "ContactUs_Scenario2":
        return this.TestScenarioContactSectionVisibilityAndLoadingInViewportRuleBrSession01BrLog01(data);
      case "ContactUs_Scenario3":
        return this.TestScenarioContactFormValidSubmissionWithAllRequiredFieldsRuleBrForm01ToBrForm06(data);
      case "ContactUs_Scenario4":
        return this.TestScenarioContactFormBlockedWhenNameFieldIsInvalidRuleBrForm01BrForm06(data);
      case "ContactUs_Scenario5":
        return this.TestScenarioContactFormBlockedWhenEmailFieldIsInvalidRuleBrForm02BrForm06(data);
      case "ContactUs_Scenario6":
        return this.TestScenarioContactFormBlockedWhenPhoneFieldIsInvalidRuleBrForm03BrForm06(data);
      case "ContactUs_Scenario7":
        return this.TestScenarioContactFormBlockedWhenSubjectFieldIsInvalidRuleBrForm04BrForm06(data);
      case "ContactUs_Scenario8":
        return this.TestScenarioContactFormBlockedWhenDescriptionFieldIsInvalidRuleBrForm05BrForm06(data);
      case "ContactUs_Scenario9":
        return this.TestScenarioContactFormSubmissionBlockedWhenSessionExpiresBeforeSubmitRuleBrSession01BrForm06(data);
      case "ContactUs_Scenario10":
        return this.TestScenarioUnauthenticatedUserBlockedFromUsingContactFormRuleBrAuth01(data);
      case "ContactUs_Scenario11":
        return this.TestScenarioNavigationToAdminPanelFromHomepageAndAccessControlRuleBrNav01BrLog03(data);
      case "ContactUs_Scenario12":
        return this.TestScenarioAdminLoginFailureWithIncorrectPasswordRuleBrAdmin01BrLog04(data);
      case "ContactUs_Scenario13":
        return this.TestScenarioAdminLoginSuccessWithCorrectCredentialsAndRoomsOverviewAccessRuleBrAdmin01BrLog04(data);
      case "ContactUs_Scenario14":
        return this.TestScenarioRoomsOverviewDashboardFieldsPresenceAndLoadingState(data);
      case "ContactUs_Scenario15":
        return this.TestScenarioAdminLogoutTerminatesSessionAndRedirectsToHomepageRuleBrAdmin02BrLog04(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
