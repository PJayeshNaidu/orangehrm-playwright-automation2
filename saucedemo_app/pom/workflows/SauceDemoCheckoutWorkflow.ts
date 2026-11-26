import { Pages } from '../pages/Pages';

export class SauceDemoCheckoutWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndCheckoutFlowWithValidLoginAndLogoutRuleInputsMustBeValidated(data: any = {}) {
    // fill on HomePage Username
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Username", this.components, data["user_name"] ?? "");
    }
    // fill on HomePage Password
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Password", this.components, data["password"] ?? "");
    }
    // click on HomePage Login
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // expect_visible on InventoryHtmlPage 
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // click on InventoryHtmlPage 3
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "3", this.components);
    }
    // expect_visible on CartHtmlPage 
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CartHtmlPage CartHtmlPage_btn_ContinueShopping
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "CartHtmlPage_btn_ContinueShopping", this.components);
    }
    // expect_visible on InventoryHtmlPage 
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // click on InventoryHtmlPage 4
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "4", this.components);
    }
    // expect_visible on CartHtmlPage 
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CartHtmlPage CartHtmlPage_btn_ContinueShopping
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "CartHtmlPage_btn_ContinueShopping", this.components);
    }
    // click on InventoryHtmlPage Remove
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Remove", this.components);
    }
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // click on InventoryHtmlPage 4
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "4", this.components);
    }
    // click on CartHtmlPage Checkout
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "Checkout", this.components);
    }
    // expect_visible on CheckoutStepOneHtmlPage 
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // fill on CheckoutStepOneHtmlPage First Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["firstname"] ?? "");
    }
    // fill on CheckoutStepOneHtmlPage Last Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["lastname"] ?? "");
    }
    // fill on CheckoutStepOneHtmlPage Zip/Postal Code
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Zip/Postal Code", this.components, data["postalcode"] ?? "");
    }
    // click on CheckoutStepOneHtmlPage Continue
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('click', "Continue", this.components);
    }
    // expect_visible on CheckoutStepTwoHtmlPage 
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CheckoutStepTwoHtmlPage Finish
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.performAction('click', "Finish", this.components);
    }
    // expect_visible on CheckoutCompleteHtmlPage 
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CheckoutCompleteHtmlPage Open Menu
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Open Menu", this.components);
    }
    // click on CheckoutCompleteHtmlPage Logout
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioLoginPagePositiveFlowWithValidCredentialsRuleInputsMustBeValidated(data: any = {}) {
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
    // fill on HomePage Username
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Username", this.components, data["user_name"] ?? "");
    }
    // fill on HomePage Password
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Password", this.components, data["password"] ?? "");
    }
    // click on HomePage Login
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
    // expect_visible on InventoryHtmlPage 
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioLoginPageNegativeFlowWithInvalidCredentialsRuleInvalidInputsMustShowActionableErrorMessages(data: any = {}) {
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
    // fill on HomePage Username
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Username", this.components, data["invalid_user_name"] ?? "");
    }
    // fill on HomePage Password
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Password", this.components, data["invalid_password"] ?? "");
    }
    // click on HomePage Login
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Login", this.components);
    }
  }

  async TestScenarioInventoryPagePositiveFlowForAddingItemsToCart(data: any = {}) {
    // expect_visible on InventoryHtmlPage 
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // visible on InventoryHtmlPage 3
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('expect_visible', "3", this.components);
    }
  }

  async TestScenarioInventoryPageNegativeFlowForRemovingItemsFromCart(data: any = {}) {
    // click on InventoryHtmlPage Remove
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Remove", this.components);
    }
  }

  async TestScenarioCartPagePositiveFlowForViewingAndContinuingShopping(data: any = {}) {
    // expect_visible on CartHtmlPage 
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CartHtmlPage CartHtmlPage_btn_ContinueShopping
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "CartHtmlPage_btn_ContinueShopping", this.components);
    }
  }

  async TestScenarioCartPageNegativeFlowForUpdatingCartItems(data: any = {}) {
    // expect_visible on CartHtmlPage 
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CartHtmlPage CartHtmlPage_btn_Remove
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "CartHtmlPage_btn_Remove", this.components);
    }
  }

  async TestScenarioCheckoutInformationPagePositiveFlowWithRequiredFieldsPopulatedRuleInputsMustBeValidated(data: any = {}) {
    // expect_visible on CheckoutStepOneHtmlPage 
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // fill on CheckoutStepOneHtmlPage First Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["firstname"] ?? "");
    }
    // fill on CheckoutStepOneHtmlPage Last Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["lastname"] ?? "");
    }
    // fill on CheckoutStepOneHtmlPage Zip/Postal Code
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Zip/Postal Code", this.components, data["postalcode"] ?? "");
    }
    // click on CheckoutStepOneHtmlPage Continue
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('click', "Continue", this.components);
    }
  }

  async TestScenarioCheckoutInformationPageNegativeFlowWithMissingRequiredFieldsRuleInputsMustBeValidated(data: any = {}) {
    // expect_visible on CheckoutStepOneHtmlPage 
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // fill on CheckoutStepOneHtmlPage Last Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, data["lastname"] ?? "");
    }
    // fill on CheckoutStepOneHtmlPage Zip/Postal Code
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Zip/Postal Code", this.components, data["postalcode"] ?? "");
    }
    // click on CheckoutStepOneHtmlPage Continue
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('click', "Continue", this.components);
    }
  }

  async TestScenarioCheckoutOverviewPagePositiveFlowForVerifyingItemsAndFinishingOrder(data: any = {}) {
    // expect_visible on CheckoutStepTwoHtmlPage 
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CheckoutStepTwoHtmlPage Finish
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.performAction('click', "Finish", this.components);
    }
  }

  async TestScenarioCheckoutCompletePagePositiveFlowForVerifyingConfirmation(data: any = {}) {
    // expect_visible on CheckoutCompleteHtmlPage 
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async TestScenarioSessionNavigationAndLogoutViaMenuRuleSignificantActionsMustBeLoggedWithActorAndTimestamp(data: any = {}) {
    // expect_visible on CheckoutCompleteHtmlPage 
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.assertPageLoaded();
    }
    // click on CheckoutCompleteHtmlPage Open Menu
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Open Menu", this.components);
    }
    // click on CheckoutCompleteHtmlPage Logout
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
    // expect_visible on HomePage 
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.assertPageLoaded();
    }
  }

  async RawLogCoverageInventoryhtmlpage(data: any = {}) {
    // select on InventoryHtmlPage sort_products
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('selectOption', "sort_products", this.components, data["coverage_sort_products"] ?? "");
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndCheckoutFlowWithValidLoginAndLogoutRuleInputsMustBeValidated(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "SauceDemoCheckout_Scenario1":
        return this.TestScenarioEndToEndCheckoutFlowWithValidLoginAndLogoutRuleInputsMustBeValidated(data);
      case "SauceDemoCheckout_Scenario2":
        return this.TestScenarioLoginPagePositiveFlowWithValidCredentialsRuleInputsMustBeValidated(data);
      case "SauceDemoCheckout_Scenario3":
        return this.TestScenarioLoginPageNegativeFlowWithInvalidCredentialsRuleInvalidInputsMustShowActionableErrorMessages(data);
      case "SauceDemoCheckout_Scenario4":
        return this.TestScenarioInventoryPagePositiveFlowForAddingItemsToCart(data);
      case "SauceDemoCheckout_Scenario5":
        return this.TestScenarioInventoryPageNegativeFlowForRemovingItemsFromCart(data);
      case "SauceDemoCheckout_Scenario6":
        return this.TestScenarioCartPagePositiveFlowForViewingAndContinuingShopping(data);
      case "SauceDemoCheckout_Scenario7":
        return this.TestScenarioCartPageNegativeFlowForUpdatingCartItems(data);
      case "SauceDemoCheckout_Scenario8":
        return this.TestScenarioCheckoutInformationPagePositiveFlowWithRequiredFieldsPopulatedRuleInputsMustBeValidated(data);
      case "SauceDemoCheckout_Scenario9":
        return this.TestScenarioCheckoutInformationPageNegativeFlowWithMissingRequiredFieldsRuleInputsMustBeValidated(data);
      case "SauceDemoCheckout_Scenario10":
        return this.TestScenarioCheckoutOverviewPagePositiveFlowForVerifyingItemsAndFinishingOrder(data);
      case "SauceDemoCheckout_Scenario11":
        return this.TestScenarioCheckoutCompletePagePositiveFlowForVerifyingConfirmation(data);
      case "SauceDemoCheckout_Scenario12":
        return this.TestScenarioSessionNavigationAndLogoutViaMenuRuleSignificantActionsMustBeLoggedWithActorAndTimestamp(data);
      case "SauceDemoCheckout_Scenario13":
        return this.RawLogCoverageInventoryhtmlpage(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
