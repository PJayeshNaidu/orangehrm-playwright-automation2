Feature: Loan Request and Approval Scenario

  Scenario Outline: As a EndUser I want to submits a loan request so that initiate the loan approval process … having permissions EndUser permissions
    When I click "ctrl_Login" on "LoginPage"
    And I fill "<amount_case1>" into "txt_Amount" on "LoanApplicationPage"
    And I click "ctrl_ApplyForLoan" on "LoanApplicationPage"

    Examples:
      | amount_case1 |
      |  |

  Scenario: As a Approver I want to reviews and approves a loan request so that finalize the loan approval … having permissions Approver permissions
    When I click "ctrl_Login" on "LoginPage"
    Then I expect_visible "ctrl_Approve" on "StaffDashboardPage"
    When I click "ctrl_Approve" on "StaffDashboardPage"
    And I click "ctrl_Approve" on "StaffDashboardPage"

  Scenario: As a Admin I want to manages user roles and permissions so that ensure proper access control … having permissions Admin permissions
    When I click "ctrl_Login" on "LoginPage"
    Then I expect_visible "ctrl_Approve" on "StaffDashboardPage"
    When I click "ctrl_Approve" on "StaffDashboardPage"
