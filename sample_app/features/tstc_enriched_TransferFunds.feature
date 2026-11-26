Feature: Transfer Funds

  Scenario Outline: As a EndUser I want to transfer funds so that Funds are successfully transferred to the recipient … having permissions EndUser
    When I click "ctrl_Login" on "LoginPage"
    And I click "lnk_Transfer" on "DashboardPage"
    And I fill "<data>" into "txt_ReceiverId" on "TransferPage"
    And I fill "<data>" into "txt_Amount" on "TransferPage"
    And I click "lnk_Transfer" on "TransferPage"
    Then I expect_visible "lnk_Transactions" on "TransactionsPage"
    When I click "ctrl_Logout" on "TransactionsPage"

    Examples:
      | data |
      |  |

  Scenario Outline: As a EndUser I want to attempt to transfer funds with invalid input so that User receives an error message for invalid input … having permissions EndUser
    When I click "ctrl_Login" on "LoginPage"
    And I click "lnk_Transfer" on "DashboardPage"
    And I fill "<data>" into "txt_ReceiverId" on "TransferPage"
    And I click "lnk_Transfer" on "TransferPage"
    And I click "ctrl_Logout" on "TransactionsPage"

    Examples:
      | data |
      |  |
