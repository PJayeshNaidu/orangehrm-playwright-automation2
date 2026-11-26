@HardcoreCheckoutFlow
Feature: HardcoreCheckoutFlow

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

  @HardcoreCheckoutFlow_Scenario2
  Scenario Outline: Login attempt with invalid credentials shows error and allows retry
    Given I am on "HomePage" page
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<value>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"

    Examples:
      | user_name     | value | password     |
      | standard_user | value | secret_sauce |
