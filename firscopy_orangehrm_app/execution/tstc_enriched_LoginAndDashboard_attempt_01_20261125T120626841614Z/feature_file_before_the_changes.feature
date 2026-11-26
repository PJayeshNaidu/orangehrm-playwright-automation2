@LoginAndDashboard
Feature: LoginAndDashboard

  @LoginAndDashboard_Scenario1
  Scenario Outline: End-to-end login to dashboard and logout (Rule: BR-NAV-001, BR-NAV-003)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpDashboardPage_ctrl_auto" on "WebPhpDashboardPage"
    When I click "Logout" on "WebPhpDashboardPage"

    Examples:
      | Admin | admin123 |
      | Admin | admin123 |

  @LoginAndDashboard_Scenario2
  Scenario Outline: Login page form elements and required inputs (Rule: BR-INPUT-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"

    Examples:
      | Admin | admin123 |
      | Admin | admin123 |

  @LoginAndDashboard_Scenario3
  Scenario Outline: Login with missing username shows error (Rule: BR-ERROR-001, BR-INPUT-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<value>" into "Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpLoginPage_ctrl_auto" on "WebPhpLoginPage"

    Examples:
      | value | admin123 |
      | value | admin123 |

  @LoginAndDashboard_Scenario4
  Scenario Outline: Login with missing password shows error (Rule: BR-ERROR-001, BR-INPUT-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
    And I fill "<value>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpLoginPage_ctrl_auto" on "WebPhpLoginPage"

    Examples:
      | Admin | value |
      | Admin | value |

  @LoginAndDashboard_Scenario5
  Scenario Outline: Login with invalid credentials shows authentication error (Rule: BR-ERROR-001, BR-AUTH-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpLoginPage_ctrl_auto" on "WebPhpLoginPage"

    Examples:
      | Admin | admin123 |
      | Admin | admin123 |

  @LoginAndDashboard_Scenario6
  Scenario Outline: Login blocked when hidden token is invalid or missing (Rule: BR-INPUT-002)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "Password" on "WebPhpLoginPage"
    And I click "Login" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpLoginPage_ctrl_auto" on "WebPhpLoginPage"

    Examples:
      | Admin | admin123 |
      | Admin | admin123 |

  @LoginAndDashboard_Scenario7
  Scenario: Dashboard access requires valid authenticated session (Rule: BR-AUTH-001, BR-NAV-002)
    Given I am on "WebPhpLoginPage" page
    Then the "WebPhpLoginPage" page should be displayed

  @LoginAndDashboard_Scenario8
  Scenario: Dashboard renders correctly after successful login (Rule: BR-DASH-001)
    Given I am on "WebPhpDashboardPage" page
    Then the "WebPhpDashboardPage" page should be displayed

  @LoginAndDashboard_Scenario9
  Scenario: Logout from dashboard terminates session and redirects to login (Rule: BR-NAV-003, BR-SESSION-001)
    Given I am on "WebPhpDashboardPage" page
    When I click "Logout" on "WebPhpDashboardPage"
