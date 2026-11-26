import { Pages } from '../pages/Pages';

export class WizardDemoWorkflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndRegistrationWizardCompletionWithValidDataRuleWdNav001WdNav003WdConf001(data: any = {}) {
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
    // fill on AspnetCoreWizardPage Full Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Full Name:", this.components, data["personaldetails_fullname"] ?? "");
    }
    // fill on AspnetCoreWizardPage Country:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Country:", this.components, data["personaldetails_country"] ?? "");
    }
    // clickByText on AspnetCoreWizardPage Germany
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.clickByText(data["personaldetailscount"] ?? "Germany");
    }
    // select_radio on AspnetCoreWizardPage Female
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('select_radio', "Female", this.components);
    }
    // fill on AspnetCoreWizardPage About:(Optional)
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "About:(Optional)", this.components, data["personaldetails_about"] ?? "");
    }
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
    // select_radio on AspnetCoreWizardPage PaymentDetails.PaymentType
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('select_radio', "PaymentDetails.PaymentType", this.components);
    }
    // fill on AspnetCoreWizardPage Card Number:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Card Number:", this.components, data["paymentdetails_cardnumber"] ?? "");
    }
    // fill on AspnetCoreWizardPage CSV Number:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "CSV Number:", this.components, data["paymentdetails_csvnumber"] ?? "");
    }
    // fill on AspnetCoreWizardPage Expiration Date:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Expiration Date:", this.components, data["paymentdetails_expirationdate"] ?? "");
    }
    // fill on AspnetCoreWizardPage Card Holder Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Card Holder Name:", this.components, data["paymentdetails_cardholdername"] ?? "");
    }
    // click on AspnetCoreWizardPage Done
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Done", this.components);
    }
    // visible on AspnetCoreWizardPage OK
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('expect_visible', "OK", this.components);
    }
    // click on AspnetCoreWizardPage OK
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "OK", this.components);
    }
  }

  async TestScenarioAccountDetailsStepBlocksProgressionWhenInvalidRuleWdNav002WdVal004(data: any = {}) {
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
  }

  async TestScenarioPersonalInformationStepValidationErrorsAndCorrectionLoopRuleWdPers001WdPers002WdPers003WdPers004(data: any = {}) {
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
    // fill on AspnetCoreWizardPage Full Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Full Name:", this.components, data["personaldetails_fullname"] ?? "");
    }
    // fill on AspnetCoreWizardPage Country:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Country:", this.components, data["personaldetails_country"] ?? "");
    }
    // clickByText on AspnetCoreWizardPage Germany
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.clickByText(data["personaldetailscount"] ?? "Germany");
    }
    // select_radio on AspnetCoreWizardPage Female
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('select_radio', "Female", this.components);
    }
    // fill on AspnetCoreWizardPage About:(Optional)
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "About:(Optional)", this.components, data["personaldetails_about"] ?? "");
    }
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
  }

  async TestScenarioPaymentAndPreferencesStepValidationErrorsAndCorrectionLoopRuleWdPay001ToWdPay005(data: any = {}) {
    // click on AspnetCoreWizardPage Done
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Done", this.components);
    }
    // select_radio on AspnetCoreWizardPage PaymentDetails.PaymentType
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('select_radio', "PaymentDetails.PaymentType", this.components);
    }
    // fill on AspnetCoreWizardPage Card Number:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Card Number:", this.components, data["paymentdetails_cardnumber"] ?? "");
    }
    // fill on AspnetCoreWizardPage CSV Number:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "CSV Number:", this.components, data["paymentdetails_csvnumber"] ?? "");
    }
    // fill on AspnetCoreWizardPage Expiration Date:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Expiration Date:", this.components, data["paymentdetails_expirationdate"] ?? "");
    }
    // fill on AspnetCoreWizardPage Card Holder Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Card Holder Name:", this.components, data["paymentdetails_cardholdername"] ?? "");
    }
    // click on AspnetCoreWizardPage Done
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Done", this.components);
    }
  }

  async TestScenarioSubmissionErrorHandlingAndRetryOnWizardFormRuleWdNav003WdVal001(data: any = {}) {
    // click on AspnetCoreWizardPage Done
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Done", this.components);
    }
  }

  async TestScenarioPostSubmissionConfirmationAcknowledgmentRequirementRuleWdNav004WdConf002(data: any = {}) {
    // click on AspnetCoreWizardPage OK
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "OK", this.components);
    }
  }

  async TestScenarioViewerRoleReadOnlyAccessToWizardStepsRuleWdScope001WdUx001(data: any = {}) {
    // click on AspnetCoreWizardPage Next
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('click', "Next", this.components);
    }
    // visible on AspnetCoreWizardPage Full Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('expect_visible', "Full Name:", this.components);
    }
  }

  async RawLogCoverageAspnetcorewizardpage(data: any = {}) {
    // fill on AspnetCoreWizardPage democontent
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "democontent", this.components, data["coverage_democontent"] ?? "");
    }
    // fill on AspnetCoreWizardPage demourl
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "demourl", this.components, data["coverage_demourl"] ?? "");
    }
    // fill on AspnetCoreWizardPage Full Name:
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "Full Name:", this.components, data["coverage_field"] ?? "");
    }
    // fill on AspnetCoreWizardPage q
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "q", this.components, data["coverage_q"] ?? "");
    }
    // fill on AspnetCoreWizardPage themename
    { const pageObj = this.pages.get("AspnetCoreWizardPage")!;
      await pageObj.performAction('fill', "themename", this.components, data["coverage_themename"] ?? "");
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndRegistrationWizardCompletionWithValidDataRuleWdNav001WdNav003WdConf001(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "WizardDemo_Scenario1":
        return this.TestScenarioEndToEndRegistrationWizardCompletionWithValidDataRuleWdNav001WdNav003WdConf001(data);
      case "WizardDemo_Scenario2":
        return this.TestScenarioAccountDetailsStepBlocksProgressionWhenInvalidRuleWdNav002WdVal004(data);
      case "WizardDemo_Scenario3":
        return this.TestScenarioPersonalInformationStepValidationErrorsAndCorrectionLoopRuleWdPers001WdPers002WdPers003WdPers004(data);
      case "WizardDemo_Scenario4":
        return this.TestScenarioPaymentAndPreferencesStepValidationErrorsAndCorrectionLoopRuleWdPay001ToWdPay005(data);
      case "WizardDemo_Scenario5":
        return this.TestScenarioSubmissionErrorHandlingAndRetryOnWizardFormRuleWdNav003WdVal001(data);
      case "WizardDemo_Scenario6":
        return this.TestScenarioPostSubmissionConfirmationAcknowledgmentRequirementRuleWdNav004WdConf002(data);
      case "WizardDemo_Scenario7":
        return this.TestScenarioViewerRoleReadOnlyAccessToWizardStepsRuleWdScope001WdUx001(data);
      case "WizardDemo_Scenario8":
        return this.RawLogCoverageAspnetcorewizardpage(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
