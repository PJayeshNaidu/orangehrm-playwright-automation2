@HardcoreCheckoutFlow_v3
Feature: HardcoreCheckoutFlow_v3

  @HardcoreCheckoutFlow_v3_Scenario1
  Scenario Outline: End-to-end standard user checkout with cart update and logout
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
      | user_name     | password     | firstname | lastname | postalcode | Sauce Labs Backpack | Sauce Labs Bike Light |
      | standard_user | secret_sauce | Aron      | Mike     | 94103      | Sauce Labs Backpack | Sauce Labs Bike Light |

  @HardcoreCheckoutFlow_v3_Scenario2
  Scenario Outline: Invalid login attempt with incorrect credentials
    Given I am on "HomePage" page
    When I fill "<invalid_username>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    And I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"

    Examples:
      | invalid_username | password     | user_name     |
      | invalid_username | secret_sauce | standard_user |

  @HardcoreCheckoutFlow_v3_Scenario3
  Scenario Outline: Prevent checkout continuation when required information is missing
    Given I am on "CheckoutStepOneHtmlPage" page
    When I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"

    Examples:
      | lastname | postalcode |
      | Mike     | 94103      |

  @HardcoreCheckoutFlow_v3_Scenario4
  Scenario: Observer can only view pages without interacting
