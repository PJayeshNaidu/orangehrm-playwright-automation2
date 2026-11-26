@CHAIN_parabank_transfer
@DRIVER_ParaBankTransferFlow_Scenario1
Feature: parabank_transfer (Composite)

  # Auto-generated composite feature
  # Source execution plan: C:\temp\Packaged-mss-qe-scripts-generator-workflow\parabank_app\execution_plans\execution_plan_parabank_transfer.json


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
