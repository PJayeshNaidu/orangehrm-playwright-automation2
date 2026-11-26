import { Pages } from '../pages/Pages';

export class PurchaseItemWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioStandardCheckoutUserCompletesBackpackPurchaseEndToEnd(data: any = {}) {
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
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // click on InventoryHtmlPage 1
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "1", this.components);
    }
    // click on CartHtmlPage Checkout
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "Checkout", this.components);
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
    // click on CheckoutStepTwoHtmlPage Finish
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.performAction('click', "Finish", this.components);
    }
    // click on CheckoutCompleteHtmlPage Open Menu
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Open Menu", this.components);
    }
    // click on CheckoutCompleteHtmlPage Logout
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
  }

  async TestScenarioLoginFailsWithInvalidCredentialsAndUserRetriesSuccessfully(data: any = {}) {
    // fill on HomePage Username
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Username", this.components, data["invalid_username"] ?? "");
    }
    // fill on HomePage Password
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Password", this.components, data["password"] ?? "");
    }
    // click on HomePage Login
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "Login", this.components);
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
  }

  async TestScenarioCheckoutInfoValidationErrorWhenRequiredFieldsAreMissing(data: any = {}) {
    // fill on CheckoutStepOneHtmlPage First Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "First Name", this.components, "");
    }
    // fill on CheckoutStepOneHtmlPage Last Name
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Last Name", this.components, "");
    }
    // fill on CheckoutStepOneHtmlPage Zip/Postal Code
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('fill', "Zip/Postal Code", this.components, "");
    }
    // click on CheckoutStepOneHtmlPage Continue
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('click', "Continue", this.components);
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

  async TestScenarioMissingConfirmationMessageIsReportedAfterFinishingCheckout(data: any = {}) {
  }

  async TestScenarioViewOnlyUserCannotAddItemsOrProceedThroughCheckout(data: any = {}) {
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
    // click on InventoryHtmlPage Add to cart
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "Add to cart", this.components);
    }
    // click on InventoryHtmlPage 1
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "1", this.components);
    }
    // click on CartHtmlPage Checkout
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "Checkout", this.components);
    }
    // click on CheckoutStepOneHtmlPage Continue
    { const pageObj = this.pages.get("CheckoutStepOneHtmlPage")!;
      await pageObj.performAction('click', "Continue", this.components);
    }
    // click on CheckoutStepTwoHtmlPage Finish
    { const pageObj = this.pages.get("CheckoutStepTwoHtmlPage")!;
      await pageObj.performAction('click', "Finish", this.components);
    }
    // click on CheckoutCompleteHtmlPage Logout
    { const pageObj = this.pages.get("CheckoutCompleteHtmlPage")!;
      await pageObj.performAction('click', "Logout", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioStandardCheckoutUserCompletesBackpackPurchaseEndToEnd(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "PurchaseItem_Scenario1":
        return this.TestScenarioStandardCheckoutUserCompletesBackpackPurchaseEndToEnd(data);
      case "PurchaseItem_Scenario2":
        return this.TestScenarioLoginFailsWithInvalidCredentialsAndUserRetriesSuccessfully(data);
      case "PurchaseItem_Scenario3":
        return this.TestScenarioCheckoutInfoValidationErrorWhenRequiredFieldsAreMissing(data);
      case "PurchaseItem_Scenario4":
        return this.TestScenarioMissingConfirmationMessageIsReportedAfterFinishingCheckout(data);
      case "PurchaseItem_Scenario5":
        return this.TestScenarioViewOnlyUserCannotAddItemsOrProceedThroughCheckout(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
