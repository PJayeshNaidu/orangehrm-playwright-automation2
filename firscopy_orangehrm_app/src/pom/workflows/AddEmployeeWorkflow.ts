import { Pages } from '../pages/Pages';

export class AddEmployeeWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndAddAndVerifyEmployeeWithAuthenticatedAdminRuleBrFlow001BrFlow002(data: any = {}) {
    // fill on WebPhpLoginPage Nom d'utilisateur
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Nom d'utilisateur", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Mot de passe
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Mot de passe", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Connexion
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Connexion", this.components);
    }
    // visible on WebPhpDashboardPage WebPhpDashboardPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('expect_visible', "WebPhpDashboardPage_ctrl_auto", this.components);
    }
    // fill on WebPhpDashboardPage Rechercher
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('fill', "Rechercher", this.components, data["perfs"] ?? "");
    }
    // click on WebPhpDashboardPage Mes Infos
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('click', "Mes Infos", this.components);
    }
    // click on WebPhpPimViewPersonalDetailsEmpNumberPage Dashboard
    { const pageObj = this.pages.get("WebPhpPimViewPersonalDetailsEmpNumberPage")!;
      await pageObj.performAction('click', "Dashboard", this.components);
    }
    // click on WebPhpDashboardPage PIM
    { const pageObj = this.pages.get("WebPhpDashboardPage")!;
      await pageObj.performAction('click', "PIM", this.components);
    }
    // visible on WebPhpPimViewEmployeeListPage WebPhpPimViewEmployeeListPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('expect_visible', "WebPhpPimViewEmployeeListPage_ctrl_auto", this.components);
    }
    // click on WebPhpPimViewEmployeeListPage Add
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('click', "Add", this.components);
    }
    // visible on WebPhpPimAddEmployeePage WebPhpPimAddEmployeePage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('expect_visible', "WebPhpPimAddEmployeePage_ctrl_auto", this.components);
    }
    // fill on WebPhpPimAddEmployeePage First Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["Sarah"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Middle Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Middle Name", this.components, data["Jane"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Last Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["Conor"] ?? "");
    }
    // click on WebPhpPimAddEmployeePage Save
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
    // visible on WebPhpPimViewPersonalDetailsEmpNumberPage WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpPimViewPersonalDetailsEmpNumberPage")!;
      await pageObj.performAction('expect_visible', "WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto", this.components);
    }
    // click on WebPhpPimViewPersonalDetailsEmpNumberPage Employee List
    { const pageObj = this.pages.get("WebPhpPimViewPersonalDetailsEmpNumberPage")!;
      await pageObj.performAction('click', "Employee List", this.components);
    }
    // fill on WebPhpPimViewEmployeeListPage Type for hints...
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('fill', "Type for hints...", this.components, data["Sarah Conor"] ?? "");
    }
    // click on WebPhpPimViewEmployeeListPage Rechercher
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('click', "Rechercher", this.components);
    }
    // visible on WebPhpPimViewEmployeeListPage WebPhpPimViewEmployeeListPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('expect_visible', "WebPhpPimViewEmployeeListPage_ctrl_auto", this.components);
    }
    // selectMuiOption on WebPhpPimViewEmployeeListPage Déconnexion
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.selectMuiOption("Reason", data["déconnexion"] ?? "Déconnexion");
    }
  }

  async TestScenarioLoginInputValidationWithEmptyUsernameRuleBrAuth002BrUx001(data: any = {}) {
    // fill on WebPhpLoginPage Mot de passe
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Mot de passe", this.components, data["admin123"] ?? "");
    }
    // click on WebPhpLoginPage Connexion
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Connexion", this.components);
    }
  }

  async TestScenarioLoginInputValidationWithEmptyPasswordRuleBrAuth003BrUx001(data: any = {}) {
    // fill on WebPhpLoginPage Nom d'utilisateur
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Nom d'utilisateur", this.components, data["Admin"] ?? "");
    }
    // click on WebPhpLoginPage Connexion
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Connexion", this.components);
    }
  }

  async TestScenarioAuthenticationFailureWithInvalidCredentialsRuleBrAuth004(data: any = {}) {
    // fill on WebPhpLoginPage Nom d'utilisateur
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Nom d'utilisateur", this.components, data["Admin"] ?? "");
    }
    // fill on WebPhpLoginPage Mot de passe
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('fill', "Mot de passe", this.components, data["wrong_password"] ?? "");
    }
    // click on WebPhpLoginPage Connexion
    { const pageObj = this.pages.get("WebPhpLoginPage")!;
      await pageObj.performAction('click', "Connexion", this.components);
    }
  }

  async TestScenarioUnauthenticatedAccessToPimRedirectsToLoginRuleBrAuth001BrPim001(data: any = {}) {
  }

  async TestScenarioAddEmployeeMandatoryFirstNameValidationRuleBrEmp001BrEmp004(data: any = {}) {
    // fill on WebPhpPimAddEmployeePage Middle Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Middle Name", this.components, data["Jane"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Last Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["Conor"] ?? "");
    }
    // click on WebPhpPimAddEmployeePage Save
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
  }

  async TestScenarioAddEmployeeMandatoryLastNameValidationRuleBrEmp002BrEmp004(data: any = {}) {
    // fill on WebPhpPimAddEmployeePage First Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["Sarah"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Middle Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Middle Name", this.components, data["Jane"] ?? "");
    }
    // click on WebPhpPimAddEmployeePage Save
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
  }

  async TestScenarioAddEmployeeMiddleNameOptionalValidationRuleBrEmp003(data: any = {}) {
    // fill on WebPhpPimAddEmployeePage First Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["Sarah"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Last Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["Conor"] ?? "");
    }
    // click on WebPhpPimAddEmployeePage Save
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
  }

  async TestScenarioAddEmployeeInvalidCharactersInMiddleNameRuleBrEmp003BrUx001(data: any = {}) {
    // fill on WebPhpPimAddEmployeePage First Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["Sarah"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Middle Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Middle Name", this.components, data["invalid"] ?? "");
    }
    // fill on WebPhpPimAddEmployeePage Last Name
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["Conor"] ?? "");
    }
    // click on WebPhpPimAddEmployeePage Save
    { const pageObj = this.pages.get("WebPhpPimAddEmployeePage")!;
      await pageObj.performAction('click', "Save", this.components);
    }
  }

  async TestScenarioEmployeeListSearchWithValidNameAndNoResultsRuleBrSearch001BrSearch002(data: any = {}) {
    // fill on WebPhpPimViewEmployeeListPage Type for hints...
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('fill', "Type for hints...", this.components, data["Nonexistent Employee"] ?? "");
    }
    // click on WebPhpPimViewEmployeeListPage Rechercher
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('click', "Rechercher", this.components);
    }
    // visible on WebPhpPimViewEmployeeListPage WebPhpPimViewEmployeeListPage_ctrl_auto
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('expect_visible', "WebPhpPimViewEmployeeListPage_ctrl_auto", this.components);
    }
  }

  async TestScenarioEmployeeListSearchInputInvalidCharactersRuleBrSearch001BrUx001(data: any = {}) {
    // fill on WebPhpPimViewEmployeeListPage Type for hints...
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('fill', "Type for hints...", this.components, data["script"] ?? "");
    }
    // click on WebPhpPimViewEmployeeListPage Rechercher
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.performAction('click', "Rechercher", this.components);
    }
  }

  async TestScenarioPersonalDetailsNameConsistencyAfterAddEmployeeRuleBrPersonal001(data: any = {}) {
  }

  async TestScenarioLogoutTerminatesSessionAndBlocksFurtherPimAccessRuleBrSession002(data: any = {}) {
    // selectMuiOption on WebPhpPimViewEmployeeListPage Déconnexion
    { const pageObj = this.pages.get("WebPhpPimViewEmployeeListPage")!;
      await pageObj.selectMuiOption("Reason", data["déconnexion"] ?? "Déconnexion");
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndAddAndVerifyEmployeeWithAuthenticatedAdminRuleBrFlow001BrFlow002(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "AddEmployee_Scenario1":
        return this.TestScenarioEndToEndAddAndVerifyEmployeeWithAuthenticatedAdminRuleBrFlow001BrFlow002(data);
      case "AddEmployee_Scenario2":
        return this.TestScenarioLoginInputValidationWithEmptyUsernameRuleBrAuth002BrUx001(data);
      case "AddEmployee_Scenario3":
        return this.TestScenarioLoginInputValidationWithEmptyPasswordRuleBrAuth003BrUx001(data);
      case "AddEmployee_Scenario4":
        return this.TestScenarioAuthenticationFailureWithInvalidCredentialsRuleBrAuth004(data);
      case "AddEmployee_Scenario5":
        return this.TestScenarioUnauthenticatedAccessToPimRedirectsToLoginRuleBrAuth001BrPim001(data);
      case "AddEmployee_Scenario6":
        return this.TestScenarioAddEmployeeMandatoryFirstNameValidationRuleBrEmp001BrEmp004(data);
      case "AddEmployee_Scenario7":
        return this.TestScenarioAddEmployeeMandatoryLastNameValidationRuleBrEmp002BrEmp004(data);
      case "AddEmployee_Scenario8":
        return this.TestScenarioAddEmployeeMiddleNameOptionalValidationRuleBrEmp003(data);
      case "AddEmployee_Scenario9":
        return this.TestScenarioAddEmployeeInvalidCharactersInMiddleNameRuleBrEmp003BrUx001(data);
      case "AddEmployee_Scenario10":
        return this.TestScenarioEmployeeListSearchWithValidNameAndNoResultsRuleBrSearch001BrSearch002(data);
      case "AddEmployee_Scenario11":
        return this.TestScenarioEmployeeListSearchInputInvalidCharactersRuleBrSearch001BrUx001(data);
      case "AddEmployee_Scenario12":
        return this.TestScenarioPersonalDetailsNameConsistencyAfterAddEmployeeRuleBrPersonal001(data);
      case "AddEmployee_Scenario13":
        return this.TestScenarioLogoutTerminatesSessionAndBlocksFurtherPimAccessRuleBrSession002(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
