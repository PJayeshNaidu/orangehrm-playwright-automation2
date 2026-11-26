import { Pages } from '../pages/Pages';

export class HardcoreCheckoutFlowWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndPurchaseAndLogoutWithValidStandardUserCredentials(data: any = {}) {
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
    // click on InventoryHtmlPage 2
    { const pageObj = this.pages.get("InventoryHtmlPage")!;
      await pageObj.performAction('click', "2", this.components);
    }
    // click on CartHtmlPage Remove
    { const pageObj = this.pages.get("CartHtmlPage")!;
      await pageObj.performAction('click', "Remove", this.components);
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

  async TestScenarioLoginAttemptWithInvalidCredentialsShowsErrorAndAllowsRetry(data: any = {}) {
    // fill on HomePage Username
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Username", this.components, data["user_name"] ?? "");
    }
    // fill on HomePage Password
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('fill', "Password", this.components, "");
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

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndPurchaseAndLogoutWithValidStandardUserCredentials(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "HardcoreCheckoutFlow_Scenario1":
        return this.TestScenarioEndToEndPurchaseAndLogoutWithValidStandardUserCredentials(data);
      case "HardcoreCheckoutFlow_Scenario2":
        return this.TestScenarioLoginAttemptWithInvalidCredentialsShowsErrorAndAllowsRetry(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
