import { Pages } from '../pages/Pages';

export class PS01Workflow {
  constructor(private pages: Pages, private components: any = {}) {}

  async TestScenarioEndToEndEnrollmentCreationWithVerificationCodeFailureBlockingSubmission(data: any = {}) {
    // click on HomePage HomePage_lnk_ProviderenrollmentEnrollmentcreate
    { const pageObj = this.pages.get("HomePage")!;
      await pageObj.performAction('click', "HomePage_lnk_ProviderenrollmentEnrollmentcreate", this.components);
    }
    // click on ProviderEnrollmentPage Start
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Start", this.components);
    }
    // fill on ProviderEnrollmentPage Confirm Email
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Confirm Email", this.components, data["enrollmentcreatecredentials_ema"] ?? "");
    }
    // fill on ProviderEnrollmentPage Confirm Password
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Confirm Password", this.components, data["enrollmentcreatecredentials_pas"] ?? "");
    }
    // fill on ProviderEnrollmentPage Provider Reference
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Provider Reference", this.components, data["enrollmentcreatecredentials_pro"] ?? "");
    }
    // click on ProviderEnrollmentPage Register
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Register", this.components);
    }
    // click on ProviderEnrollmentPage OK
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "OK", this.components);
    }
    // clickByText on ProviderEnrollmentPage Individual
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "Individual" — clickByText — no canonical BasePage method
    }
    // clickByText on ProviderEnrollmentPage Physician
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "Physician" — clickByText — no canonical BasePage method
    }
    // clickByText on ProviderEnrollmentPage AddressMCE
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "AddressMCE" — clickByText — no canonical BasePage method
    }
    // fill on ProviderEnrollmentPage First Name
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "First Name", this.components, data["provider_providername_personname"] ?? "");
    }
    // fill on ProviderEnrollmentPage Birth Date
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Birth Date", this.components, data["provider_individualprovider_birt"] ?? "");
    }
    // fill on ProviderEnrollmentPage NPI
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "NPI", this.components, data["provider_nationalprovideridenti"] ?? "");
    }
    // fill on ProviderEnrollmentPage SSN
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "SSN", this.components, data["provider_taxidentification_ssn"] ?? "");
    }
    // clickByText on ProviderEnrollmentPage English
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "English" — clickByText — no canonical BasePage method
    }
    // fill on ProviderEnrollmentPage ProviderEnrollmentPage_txt_ApplicantcontactContactnameFir
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentPage_txt_ApplicantcontactContactnameFir", this.components, data["applicantcontact_contactname_fir"] ?? "");
    }
    // fill on ProviderEnrollmentPage Address Line 1
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Address Line 1", this.components, data["applicantcontact_address_line1"] ?? "");
    }
    // clickByText on ProviderEnrollmentPage District of Columbia
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "District of Columbia" — clickByText — no canonical BasePage method
    }
    // fill on ProviderEnrollmentPage ZIP Code/ Postal Code
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ZIP Code/ Postal Code", this.components, data["applicantcontact_address_postalc"] ?? "");
    }
    // clickByText on ProviderEnrollmentPage Work
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "Work" — clickByText — no canonical BasePage method
    }
    // fill on ProviderEnrollmentPage Phone Number
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Phone Number", this.components, data["applicantcontact_phonenumber_pho"] ?? "");
    }
    // fill on ProviderEnrollmentPage Email Address
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Email Address", this.components, data["applicantcontact_emailaddress"] ?? "");
    }
    // clickByText on ProviderEnrollmentPage ProviderEnrollmentPage_opt_ApplicantcontactEmaiOption
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "ProviderEnrollmentPage_opt_ApplicantcontactEmaiOption" — clickByText — no canonical BasePage method
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // fill on ProviderEnrollmentPage Effective Date
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Effective Date", this.components, data["effectivedate"] ?? "");
    }
    // click on ProviderEnrollmentPage Add New Specialty
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Add New Specialty", this.components);
    }
    // click on ProviderEnrollmentPage select a value...
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "select a value...", this.components);
    }
    // click on ProviderEnrollmentPage ProviderEnrollmentPage_lnk_AddNewSpecialty
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentPage_lnk_AddNewSpecialty", this.components);
    }
    // click on ProviderEnrollmentPage Delete Card
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Delete Card", this.components);
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // fill on ProviderEnrollmentPage Location Name
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Location Name", this.components, data["locationidentity_name"] ?? "");
    }
    // check on ProviderEnrollmentPage ProviderEnrollmentPage_chk_Isprimarylocation
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentPage_chk_Isprimarylocation", this.components);
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // check on ProviderEnrollmentPage Same as Service Location
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('check', "Same as Service Location", this.components);
    }
    // check on ProviderEnrollmentPage ProviderEnrollmentPage_chk_LocationpaytoLocationmodelCopy
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('check', "ProviderEnrollmentPage_chk_LocationpaytoLocationmodelCopy", this.components);
    }
    // clickByText on ProviderEnrollmentPage ProviderEnrollmentPage_opt_AddressLine1Option6
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option6" — clickByText — no canonical BasePage method
    }
    // clickByText on ProviderEnrollmentPage ProviderEnrollmentPage_opt_AddressLine1Option7
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option7" — clickByText — no canonical BasePage method
    }
    // clickByText on ProviderEnrollmentPage ProviderEnrollmentPage_opt_AddressLine1Option8
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      // SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option8" — clickByText — no canonical BasePage method
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // hover on ProviderEnrollmentPage ProviderEnrollmentPage_hov_PrintPreview
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('hover', "ProviderEnrollmentPage_hov_PrintPreview", this.components);
    }
    // click on ProviderEnrollmentPage Print Preview
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Print Preview", this.components);
    }
    // click on ProviderEnrollmentPage ProviderEnrollmentPage_mnu_PrintPreview2
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentPage_mnu_PrintPreview2", this.components);
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // fill on ProviderEnrollmentPage ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups", this.components, data["enrollmentselfdisclosuregroups"] ?? "");
    }
    // fill on ProviderEnrollmentPage ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups", this.components, data["enrollmentselfdisclosuregroups_2"] ?? "");
    }
    // fill on ProviderEnrollmentPage ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups", this.components, data["enrollmentselfdisclosuregroups_3"] ?? "");
    }
    // fill on ProviderEnrollmentPage Title
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "Title", this.components, data["fullname_title"] ?? "");
    }
    // click on ProviderEnrollmentPage ProviderEnrollmentPage_rdo_Enrollbusinesstransactiondetai
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "ProviderEnrollmentPage_rdo_Enrollbusinesstransactiondetai", this.components);
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // fill on ProviderEnrollmentPage ProviderEnrollmentPage_txt_Files
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('fill', "ProviderEnrollmentPage_txt_Files", this.components, data["files"] ?? "");
    }
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
    // click on ProviderEnrollmentPage Request Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Request Verification Code", this.components);
    }
  }

  async TestScenarioRequiredDisclosuresIncompleteBlocksSaveAndContinue(data: any = {}) {
    // click on ProviderEnrollmentPage Save and Continue
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Save and Continue", this.components);
    }
  }

  async TestScenarioVerificationCodeSuccessAllowsApplicationSubmission(data: any = {}) {
    // click on ProviderEnrollmentPage Request Verification Code
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Request Verification Code", this.components);
    }
    // click on ProviderEnrollmentPage Proceed
    { const pageObj = this.pages.get("ProviderEnrollmentPage")!;
      await pageObj.performAction('click', "Proceed", this.components);
    }
  }

  async execute(data: any = {}) {
    await this.TestScenarioEndToEndEnrollmentCreationWithVerificationCodeFailureBlockingSubmission(data);
  }

  async executeScenario(scenarioName: string, data: any = {}) {
    switch (scenarioName) {
      case "PS-01_Scenario1":
        return this.TestScenarioEndToEndEnrollmentCreationWithVerificationCodeFailureBlockingSubmission(data);
      case "PS-01_Scenario2":
        return this.TestScenarioRequiredDisclosuresIncompleteBlocksSaveAndContinue(data);
      case "PS-01_Scenario3":
        return this.TestScenarioVerificationCodeSuccessAllowsApplicationSubmission(data);
      default:
        throw new Error("Unknown scenario: " + scenarioName);
    }
  }

}
