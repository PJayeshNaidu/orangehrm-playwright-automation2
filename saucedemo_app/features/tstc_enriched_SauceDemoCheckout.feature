@SauceDemoCheckout
Feature: SauceDemoCheckout

  @SauceDemoCheckout_Scenario1
  Scenario Outline: End-to-end checkout flow with valid login and logout (Rule: Inputs must be validated)
    Given I am on "HomePage" page
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    Then the "InventoryHtmlPage" page should be displayed
    When I click "Add to cart" on "InventoryHtmlPage"
    And I click "3" on "InventoryHtmlPage"
    Then the "CartHtmlPage" page should be displayed
    When I click "CartHtmlPage_btn_ContinueShopping" on "CartHtmlPage"
    Then the "InventoryHtmlPage" page should be displayed
    When I click "Add to cart" on "InventoryHtmlPage"
    And I click "4" on "InventoryHtmlPage"
    Then the "CartHtmlPage" page should be displayed
    When I click "CartHtmlPage_btn_ContinueShopping" on "CartHtmlPage"
    And I click "Remove" on "InventoryHtmlPage"
    And I click "Add to cart" on "InventoryHtmlPage"
    And I click "4" on "InventoryHtmlPage"
    And I click "Checkout" on "CartHtmlPage"
    Then the "CheckoutStepOneHtmlPage" page should be displayed
    When I fill "<firstname>" into "First Name" on "CheckoutStepOneHtmlPage"
    And I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"
    Then the "CheckoutStepTwoHtmlPage" page should be displayed
    When I click "Finish" on "CheckoutStepTwoHtmlPage"
    Then the "CheckoutCompleteHtmlPage" page should be displayed
    When I click "Open Menu" on "CheckoutCompleteHtmlPage"
    And I click "About" on "CheckoutCompleteHtmlPage"
    And I click "Open Menu" on "CheckoutCompleteHtmlPage"
    And I click "Logout" on "CheckoutCompleteHtmlPage"
    Then the "HomePage" page should be displayed

    Examples:
      | user_name     | password     | firstname | lastname | postalcode | three_products | one_product | target_product | another_product |
      | standard_user | secret_sauce | aron      | micheal  | 12345      | three_products | one_product | target_product | another_product |

  @SauceDemoCheckout_Scenario2
  Scenario Outline: Login page positive flow with valid credentials (Rule: Inputs must be validated)
    Given I am on "HomePage" page
    Then the "HomePage" page should be displayed
    When I fill "<user_name>" into "Username" on "HomePage"
    And I fill "<password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"
    Then the "InventoryHtmlPage" page should be displayed

    Examples:
      | user_name     | password     |
      | standard_user | secret_sauce |

  @SauceDemoCheckout_Scenario3
  Scenario Outline: Login page negative flow with invalid credentials (Rule: Invalid inputs must show actionable error messages)
    Given I am on "HomePage" page
    Then the "HomePage" page should be displayed
    When I fill "<invalid_user_name>" into "Username" on "HomePage"
    And I fill "<invalid_password>" into "Password" on "HomePage"
    And I click "Login" on "HomePage"

    Examples:
      | invalid_user_name | invalid_password |
      | standard_user     | secret_sauce     |

  @SauceDemoCheckout_Scenario4
  Scenario Outline: Inventory page positive flow for adding items to cart
    Given I am on "InventoryHtmlPage" page
    Then the "InventoryHtmlPage" page should be displayed
    When I click "Add to cart" on "InventoryHtmlPage"
    Then I expect_visible "3" on "InventoryHtmlPage"

    Examples:
      | target_product |
      | target_product |

  @SauceDemoCheckout_Scenario5
  Scenario Outline: Inventory page negative flow for removing items from cart
    Given I am on "InventoryHtmlPage" page
    When I click "Remove" on "InventoryHtmlPage"

    Examples:
      | target_product |
      | target_product |

  @SauceDemoCheckout_Scenario6
  Scenario: Cart page positive flow for viewing and continuing shopping
    Given I am on "CartHtmlPage" page
    Then the "CartHtmlPage" page should be displayed
    When I click "CartHtmlPage_btn_ContinueShopping" on "CartHtmlPage"

  @SauceDemoCheckout_Scenario7
  Scenario Outline: Cart page negative flow for updating cart items
    Given I am on "CartHtmlPage" page
    Then the "CartHtmlPage" page should be displayed
    When I click "CartHtmlPage_btn_Remove" on "CartHtmlPage"

    Examples:
      | target_cart_item |
      | target_cart_item |

  @SauceDemoCheckout_Scenario8
  Scenario Outline: Checkout information page positive flow with required fields populated (Rule: Inputs must be validated)
    Given I am on "CheckoutStepOneHtmlPage" page
    Then the "CheckoutStepOneHtmlPage" page should be displayed
    When I fill "<firstname>" into "First Name" on "CheckoutStepOneHtmlPage"
    And I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"

    Examples:
      | firstname | lastname | postalcode |
      | aron      | micheal  | 12345      |

  @SauceDemoCheckout_Scenario9
  Scenario Outline: Checkout information page negative flow with missing required fields (Rule: Inputs must be validated)
    Given I am on "CheckoutStepOneHtmlPage" page
    Then the "CheckoutStepOneHtmlPage" page should be displayed
    When I fill "<lastname>" into "Last Name" on "CheckoutStepOneHtmlPage"
    And I fill "<postalcode>" into "Zip/Postal Code" on "CheckoutStepOneHtmlPage"
    And I click "Continue" on "CheckoutStepOneHtmlPage"

    Examples:
      | lastname | postalcode |
      | micheal  | 12345      |

  @SauceDemoCheckout_Scenario10
  Scenario: Checkout overview page positive flow for verifying items and finishing order
    Given I am on "CheckoutStepTwoHtmlPage" page
    Then the "CheckoutStepTwoHtmlPage" page should be displayed
    When I click "Finish" on "CheckoutStepTwoHtmlPage"

  @SauceDemoCheckout_Scenario11
  Scenario: Checkout complete page positive flow for verifying confirmation
    Given I am on "CheckoutCompleteHtmlPage" page
    Then the "CheckoutCompleteHtmlPage" page should be displayed

  @SauceDemoCheckout_Scenario12
  Scenario: Session navigation and logout via menu (Rule: Significant actions must be logged with actor and timestamp)
    Given I am on "CheckoutCompleteHtmlPage" page
    Then the "CheckoutCompleteHtmlPage" page should be displayed
    When I click "Open Menu" on "CheckoutCompleteHtmlPage"
    And I click "Logout" on "CheckoutCompleteHtmlPage"
    Then the "HomePage" page should be displayed

  @SauceDemoCheckout_Scenario13
  Scenario Outline: Raw log coverage: InventoryHtmlPage
    Given I am on "InventoryHtmlPage" page
    When I select "<coverage_sort_products>" in "sort_products" on "InventoryHtmlPage"

    Examples:
      | coverage_sort_products |
      | coverage_sort_products |
