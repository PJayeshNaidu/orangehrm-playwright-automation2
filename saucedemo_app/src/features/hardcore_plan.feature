@CHAIN_hardcore_plan
@DRIVER_HardcoreCheckoutFlow_Scenario1
Feature: hardcore_plan (Composite)

  # Auto-generated composite feature
  # Source execution plan: C:\temp\Packaged-mss-qe-scripts-generator-workflow\saucedemo_app\execution_plans\execution_plan_hardcore_plan.json


  @HardcoreCheckoutFlow_Scenario1
  Scenario Outline: End-to-end purchase and logout with valid standard_user credentials
    Given I am on "HomePage" page
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I click "Add to cart" on "InventoryHtmlPage"
    And I click "2" on "InventoryHtmlPage"
    And I click "Remove" on "CartHtmlPage"
    And I click "Checkout" on "CartHtmlPage"
    And I fill "<firstname>" into "First Name" on "CheckoutStepOneHtmlPage"
    And I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"
    And I click "Finish" on "CheckoutStepTwoHtmlPage"
    And I click "Open Menu" on "CheckoutCompleteHtmlPage"
    And I click "Logout" on "CheckoutCompleteHtmlPage"

    Examples:
      | user_name     | password     | firstname | lastname | postalcode |
      | standard_user | secret_sauce | Alex      | Morgan   | 94103      |
