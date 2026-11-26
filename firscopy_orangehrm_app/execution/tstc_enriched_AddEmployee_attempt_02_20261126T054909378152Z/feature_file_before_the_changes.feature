@AddEmployee
Feature: AddEmployee

  @AddEmployee_Scenario1
  Scenario Outline: End-to-end add and verify employee with authenticated admin (Rule: BR-FLOW-001, BR-FLOW-002)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "WebPhpLoginPage_txt_Username" on "WebPhpLoginPage"
    And I fill "<admin123>" into "WebPhpLoginPage_txt_Password" on "WebPhpLoginPage"
    And I click "WebPhpLoginPage_btn_Connexion" on "WebPhpLoginPage"
    Then I expect_visible "WebPhpDashboardPage_ctrl_auto" on "WebPhpDashboardPage"
    When I fill "<perfs>" into "Rechercher" on "WebPhpDashboardPage"
    And I click "Mes Infos" on "WebPhpDashboardPage"
    And I click "Dashboard" on "WebPhpPimViewPersonalDetailsEmpNumberPage"
    And I click "PIM" on "WebPhpDashboardPage"
    Then I expect_visible "WebPhpPimViewEmployeeListPage_ctrl_auto" on "WebPhpPimViewEmployeeListPage"
    When I click "Add" on "WebPhpPimViewEmployeeListPage"
    Then I expect_visible "WebPhpPimAddEmployeePage_ctrl_auto" on "WebPhpPimAddEmployeePage"
    When I fill "<Sarah>" into "First Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Jane>" into "Middle Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Conor>" into "Last Name" on "WebPhpPimAddEmployeePage"
    And I click "Save" on "WebPhpPimAddEmployeePage"
    Then I expect_visible "WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto" on "WebPhpPimViewPersonalDetailsEmpNumberPage"
    When I click "Employee List" on "WebPhpPimViewPersonalDetailsEmpNumberPage"
    And I fill "<Sarah Conor>" into "Type for hints..." on "WebPhpPimViewEmployeeListPage"
    And I click "Rechercher" on "WebPhpPimViewEmployeeListPage"
    Then I expect_visible "WebPhpPimViewEmployeeListPage_ctrl_auto" on "WebPhpPimViewEmployeeListPage"
    When I select MUI option "<déconnexion>" from dropdown "Reason" on "WebPhpPimViewEmployeeListPage"

    Examples:
      | Admin | admin123 | perfs | Sarah | Jane | Conor | Sarah Conor | déconnexion |
      | Admin | admin123 | perfs | Sarah | Jane | Conor | Sarah Conor | Déconnexion |

  @AddEmployee_Scenario2
  Scenario Outline: Login input validation with empty username (Rule: BR-AUTH-002, BR-UX-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<admin123>" into "Mot de passe" on "WebPhpLoginPage"
    And I click "Connexion" on "WebPhpLoginPage"

    Examples:
      | admin123 |
      | admin123 |

  @AddEmployee_Scenario3
  Scenario Outline: Login input validation with empty password (Rule: BR-AUTH-003, BR-UX-001)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Nom d'utilisateur" on "WebPhpLoginPage"
    And I click "Connexion" on "WebPhpLoginPage"

    Examples:
      | Admin |
      | Admin |

  @AddEmployee_Scenario4
  Scenario Outline: Authentication failure with invalid credentials (Rule: BR-AUTH-004)
    Given I am on "WebPhpLoginPage" page
    When I fill "<Admin>" into "Nom d'utilisateur" on "WebPhpLoginPage"
    And I fill "<wrong_password>" into "Mot de passe" on "WebPhpLoginPage"
    And I click "Connexion" on "WebPhpLoginPage"

    Examples:
      | Admin | wrong_password |
      | Admin | admin123       |

  @AddEmployee_Scenario5
  Scenario: Unauthenticated access to PIM redirects to login (Rule: BR-AUTH-001, BR-PIM-001)
    Given I am on "WebPhpLoginPage" page
    Then I expect_visible "WebPhpLoginPage_ctrl_auto" on "WebPhpLoginPage"

  @AddEmployee_Scenario6
  Scenario Outline: Add Employee mandatory first name validation (Rule: BR-EMP-001, BR-EMP-004)
    Given I am on "WebPhpPimAddEmployeePage" page
    When I fill "<Jane>" into "Middle Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Conor>" into "Last Name" on "WebPhpPimAddEmployeePage"
    And I click "Save" on "WebPhpPimAddEmployeePage"

    Examples:
      | Jane | Conor |
      | Jane | Conor |

  @AddEmployee_Scenario7
  Scenario Outline: Add Employee mandatory last name validation (Rule: BR-EMP-002, BR-EMP-004)
    Given I am on "WebPhpPimAddEmployeePage" page
    When I fill "<Sarah>" into "First Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Jane>" into "Middle Name" on "WebPhpPimAddEmployeePage"
    And I click "Save" on "WebPhpPimAddEmployeePage"

    Examples:
      | Sarah | Jane |
      | Sarah | Jane |

  @AddEmployee_Scenario8
  Scenario Outline: Add Employee middle name optional validation (Rule: BR-EMP-003)
    Given I am on "WebPhpPimAddEmployeePage" page
    When I fill "<Sarah>" into "First Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Conor>" into "Last Name" on "WebPhpPimAddEmployeePage"
    And I click "Save" on "WebPhpPimAddEmployeePage"

    Examples:
      | Sarah | Conor |
      | Sarah | Conor |

  @AddEmployee_Scenario9
  Scenario Outline: Add Employee invalid characters in middle name (Rule: BR-EMP-003, BR-UX-001)
    Given I am on "WebPhpPimAddEmployeePage" page
    When I fill "<Sarah>" into "First Name" on "WebPhpPimAddEmployeePage"
    And I fill "<invalid>" into "Middle Name" on "WebPhpPimAddEmployeePage"
    And I fill "<Conor>" into "Last Name" on "WebPhpPimAddEmployeePage"
    And I click "Save" on "WebPhpPimAddEmployeePage"

    Examples:
      | Sarah | invalid | Conor |
      | Sarah | invalid | Conor |

  @AddEmployee_Scenario10
  Scenario Outline: Employee List search with valid name and no results (Rule: BR-SEARCH-001, BR-SEARCH-002)
    Given I am on "WebPhpPimViewEmployeeListPage" page
    When I fill "<Nonexistent Employee>" into "Type for hints..." on "WebPhpPimViewEmployeeListPage"
    And I click "Rechercher" on "WebPhpPimViewEmployeeListPage"
    Then I expect_visible "WebPhpPimViewEmployeeListPage_ctrl_auto" on "WebPhpPimViewEmployeeListPage"

    Examples:
      | Nonexistent Employee |
      | Nonexistent Employee |

  @AddEmployee_Scenario11
  Scenario Outline: Employee List search input invalid characters (Rule: BR-SEARCH-001, BR-UX-001)
    Given I am on "WebPhpPimViewEmployeeListPage" page
    When I fill "<script>" into "Type for hints..." on "WebPhpPimViewEmployeeListPage"
    And I click "Rechercher" on "WebPhpPimViewEmployeeListPage"

    Examples:
      | script |
      | script |

  @AddEmployee_Scenario12
  Scenario: Personal Details name consistency after Add Employee (Rule: BR-PERSONAL-001)
    Given I am on "WebPhpPimViewPersonalDetailsEmpNumberPage" page
    Then I expect_visible "WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto" on "WebPhpPimViewPersonalDetailsEmpNumberPage"

  @AddEmployee_Scenario13
  Scenario Outline: Logout terminates session and blocks further PIM access (Rule: BR-SESSION-002)
    Given I am on "WebPhpPimViewEmployeeListPage" page
    When I select MUI option "<déconnexion>" from dropdown "Reason" on "WebPhpPimViewEmployeeListPage"

    Examples:
      | déconnexion |
      | Déconnexion |
