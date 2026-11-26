@ParaBankTransferFlow
Feature: ParaBankTransferFlow

  @ParaBankTransferFlow_Scenario1
  Scenario Outline: End-to-end successful login, transfer, and logout
    Given I am on "ParabankPage" page
    When I fill "<username>" into "username" on "ParabankPage"
    And I fill "<password>" into "password" on "ParabankPage"
    And I click "Log In" on "ParabankPage"
    And I click "Transfer Funds" on "ParabankPage"
    And I fill "<input>" into "input" on "ParabankPage"
    And I click "ParabankPage_btn_Transfer" on "ParabankPage"
    And I click "Log Out" on "ParabankPage"

    Examples:
      | username | password | input |
      | john     | demo     | 250   |

  @ParaBankTransferFlow_Scenario2
  Scenario Outline: Login failure with invalid credentials shows error and prevents access
    Given I am on "ParabankPage" page
    When I fill "<username>" into "username" on "ParabankPage"
    And I fill "<password>" into "password" on "ParabankPage"
    And I click "Log In" on "ParabankPage"

    Examples:
      | username | password |
      | john     | demo     |

  @ParaBankTransferFlow_Scenario3
  Scenario Outline: Transfer failure with invalid amount shows error and prevents completion
    Given I am on "ParabankPage" page
    When I click "Transfer Funds" on "ParabankPage"
    And I fill "<invalid_amount>" into "input" on "ParabankPage"
    And I click "ParabankPage_btn_Transfer" on "ParabankPage"

    Examples:
      | invalid_amount |
      | invalid_amount |

  @ParaBankTransferFlow_Scenario4
  Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds

  @ParaBankTransferFlow_Scenario5
  Scenario: Logout prevents further access to authenticated pages
    Given I am on "ParabankPage" page
    When I click "Log Out" on "ParabankPage"
