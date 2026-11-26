@CHAIN_purchase_plan
@DRIVER_PurchaseItem_Scenario1
Feature: purchase_plan (Composite)

  # Auto-generated composite feature
  # Source execution plan: saucedemo_app\execution_plans\execution_plan_purchase_plan.json


  @PurchaseItem_Scenario1
  Scenario Outline: Standard checkout user completes backpack purchase end-to-end
    Given I am on "HomePage" page
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I click "Add to cart" on "InventoryHtmlPage"
    And I click "1" on "InventoryHtmlPage"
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
      | standard_user | secret_sauce | John      | Doe      | 12345      |
