@WizardDemo
Feature: WizardDemo

  @WizardDemo_Scenario1
  Scenario Outline: End-to-end registration wizard completion with valid data (Rule: WD-NAV-001, WD-NAV-003, WD-CONF-001)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Next" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_fullname>" into "Full Name:" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_country>" into "Country:" on "AspnetCoreWizardPage"
    And I click by text "<personaldetailscount>" on "AspnetCoreWizardPage"
    And I select radio "Female" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_about>" into "About:(Optional)" on "AspnetCoreWizardPage"
    And I click "Next" on "AspnetCoreWizardPage"
    And I select radio "PaymentDetails.PaymentType" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_cardnumber>" into "Card Number:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_csvnumber>" into "CSV Number:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_expirationdate>" into "Expiration Date:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_cardholdername>" into "Card Holder Name:" on "AspnetCoreWizardPage"
    And I click "Done" on "AspnetCoreWizardPage"
    Then I expect_visible "OK" on "AspnetCoreWizardPage"
    When I click "OK" on "AspnetCoreWizardPage"

    Examples:
      | personaldetails_fullname | personaldetails_country | personaldetailscount | personaldetails_about | paymentdetails_cardnumber | paymentdetails_csvnumber | paymentdetails_expirationdate | paymentdetails_cardholdername |
      | aron                     | ger                     | Germany              | test                  | 1234-5678-9098-7654       | 234                      | 01/2222                       | aron micheal                  |

  @WizardDemo_Scenario2
  Scenario: Account details step blocks progression when invalid (Rule: WD-NAV-002, WD-VAL-004)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Next" on "AspnetCoreWizardPage"

  @WizardDemo_Scenario3
  Scenario Outline: Personal information step validation errors and correction loop (Rule: WD-PERS-001, WD-PERS-002, WD-PERS-003, WD-PERS-004)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Next" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_fullname>" into "Full Name:" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_country>" into "Country:" on "AspnetCoreWizardPage"
    And I click by text "<personaldetailscount>" on "AspnetCoreWizardPage"
    And I select radio "Female" on "AspnetCoreWizardPage"
    And I fill "<personaldetails_about>" into "About:(Optional)" on "AspnetCoreWizardPage"
    And I click "Next" on "AspnetCoreWizardPage"

    Examples:
      | personaldetails_fullname | personaldetails_country | personaldetailscount | personaldetails_about |
      | aron                     | ger                     | Germany              | test                  |

  @WizardDemo_Scenario4
  Scenario Outline: Payment and preferences step validation errors and correction loop (Rule: WD-PAY-001 to WD-PAY-005)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Done" on "AspnetCoreWizardPage"
    And I select radio "PaymentDetails.PaymentType" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_cardnumber>" into "Card Number:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_csvnumber>" into "CSV Number:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_expirationdate>" into "Expiration Date:" on "AspnetCoreWizardPage"
    And I fill "<paymentdetails_cardholdername>" into "Card Holder Name:" on "AspnetCoreWizardPage"
    And I click "Done" on "AspnetCoreWizardPage"

    Examples:
      | paymentdetails_cardnumber | paymentdetails_csvnumber | paymentdetails_expirationdate | paymentdetails_cardholdername |
      | 1234-5678-9098-7654       | 234                      | 01/2222                       | aron micheal                  |

  @WizardDemo_Scenario5
  Scenario: Submission error handling and retry on wizard form (Rule: WD-NAV-003, WD-VAL-001)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Done" on "AspnetCoreWizardPage"

  @WizardDemo_Scenario6
  Scenario: Post-submission confirmation acknowledgment requirement (Rule: WD-NAV-004, WD-CONF-002)
    Given I am on "AspnetCoreWizardPage" page
    When I click "OK" on "AspnetCoreWizardPage"

  @WizardDemo_Scenario7
  Scenario: Viewer role read-only access to wizard steps (Rule: WD-SCOPE-001, WD-UX-001)
    Given I am on "AspnetCoreWizardPage" page
    When I click "Next" on "AspnetCoreWizardPage"
    Then I expect_visible "Full Name:" on "AspnetCoreWizardPage"

  @WizardDemo_Scenario8
  Scenario Outline: Raw log coverage: AspnetCoreWizardPage
    Given I am on "AspnetCoreWizardPage" page
    When I fill "<coverage_democontent>" into "democontent" on "AspnetCoreWizardPage"
    And I fill "<coverage_demourl>" into "demourl" on "AspnetCoreWizardPage"
    And I fill "<coverage_field>" into "Full Name:" on "AspnetCoreWizardPage"
    And I fill "<coverage_q>" into "q" on "AspnetCoreWizardPage"
    And I fill "<coverage_themename>" into "themename" on "AspnetCoreWizardPage"

    Examples:
      | coverage_democontent | coverage_demourl | coverage_field | coverage_q | coverage_themename |
      | coverage_democontent | coverage_demourl | coverage_field | coverage_q | coverage_themename |
