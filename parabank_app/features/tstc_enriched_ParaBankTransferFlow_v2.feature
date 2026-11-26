@ParaBankTransferFlow_v2
Feature: ParaBankTransferFlow_v2

  @ParaBankTransferFlow_v2_Scenario1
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
      | john     | demo     | 50    |

  @ParaBankTransferFlow_v2_Scenario2
  Scenario Outline: Failed login with invalid credentials shows error and stays on login page
    Given I am on "ParabankPage" page
    When I fill "<username>" into "username" on "ParabankPage"
    And I fill "<password>" into "password" on "ParabankPage"
    And I click "Log In" on "ParabankPage"

    Examples:
      | username | password |
      | john     | demo     |

  @ParaBankTransferFlow_v2_Scenario3
  Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds pages directly

  @ParaBankTransferFlow_v2_Scenario4
  Scenario Outline: Transfer failure keeps user on Transfer Funds page with error
    Given I am on "ParabankPage" page
    When I fill "<invalid_amount>" into "input" on "ParabankPage"
    And I click "ParabankPage_btn_Transfer" on "ParabankPage"

    Examples:
      | invalid_amount |
      | invalid_amount |

  @ParaBankTransferFlow_v2_Scenario5
  Scenario: Post-logout access to protected pages requires re-authentication
