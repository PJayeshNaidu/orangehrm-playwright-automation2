@PurchaseItem
Feature: PurchaseItem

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

  @PurchaseItem_Scenario2
  Scenario Outline: Login fails with invalid credentials and user retries successfully
    Given I am on "HomePage" page
    When I fill "<invalid_username>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"

    Examples:
      | invalid_username | password     | user_name |
      | invalid_username | secret_sauce | user_name |

  @PurchaseItem_Scenario3
  Scenario Outline: Checkout info validation error when required fields are missing
    Given I am on "CheckoutStepOneHtmlPage" page
    When I fill "<value>" into "First Name" on "CheckoutStepOneHtmlPage"
    And I fill "<value>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<value>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"
    And I fill "<firstname>" into "First Name" on "CheckoutStepOneHtmlPage"
    And I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"

    Examples:
      | value | firstname | lastname | postalcode |
      | value | John      | Doe      | 12345      |

  @PurchaseItem_Scenario4
  Scenario: Missing confirmation message is reported after finishing checkout

  @PurchaseItem_Scenario5
  Scenario Outline: View-only user cannot add items or proceed through checkout
    Given I am on "HomePage" page
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I click "Add to cart" on "InventoryHtmlPage"
    And I click "1" on "InventoryHtmlPage"
    And I click "Checkout" on "CartHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"
    And I click "Finish" on "CheckoutStepTwoHtmlPage"
    And I click "Logout" on "CheckoutCompleteHtmlPage"

    Examples:
      | user_name | password     |
      | user_name | secret_sauce |
