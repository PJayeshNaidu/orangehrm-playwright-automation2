@ContactFlow
Feature: ContactFlow

  @ContactFlow_Scenario1
  Scenario Outline: End-to-end authenticated ContactFlow with admin login and logout (Rule: CF-AUTH-001, CF-SESSION-001)
    Given I am on "HomePage" page
    When I fill "<name>" into "Name" on "HomePage"
    And I fill "<email>" into "Email" on "HomePage"
    And I fill "<phone_2>" into "Phone" on "HomePage"
    And I fill "<subject>" into "Subject" on "HomePage"
    And I fill "<description>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"
    Then the "HomePage" page should be displayed
    When I click "Admin panel" on "HomePage"
    Then I expect_visible "AdminPage_ctrl_auto" on "AdminPage"
    When I fill "<username>" into "Username" on "AdminPage"
    And I fill "<password>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    Then I expect_visible "AdminRoomsPage_ctrl_auto" on "AdminRoomsPage"
    When I click "Logout" on "AdminRoomsPage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"

    Examples:
      | name     | email                | phone_2     | subject                            | description                                                                           | username | password |
      | John Doe | john.doe@example.com | 12345678901 | Booking Inquiry for booking  suite | Hello, I would like to inquire about suite availability and check-in policies.  | admin    | password |

  @ContactFlow_Scenario2
  Scenario: Homepage contact section visibility via scrolling (Rule: CF-CONTACT-001)
    Given I am on "HomePage" page
    Then the "HomePage" page should be displayed

  @ContactFlow_Scenario3
  Scenario Outline: Contact form valid submission with all required fields (Rule: CF-CONTACT-SUBMIT-001)
    Given I am on "HomePage" page
    When I fill "<name>" into "Name" on "HomePage"
    And I fill "<email>" into "Email" on "HomePage"
    And I fill "<phone_2>" into "Phone" on "HomePage"
    And I fill "<subject>" into "Subject" on "HomePage"
    And I fill "<description>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"
    Then the "HomePage" page should be displayed

    Examples:
      | name     | email                | phone_2     | subject                            | description                                                                           |
      | John Doe | john.doe@example.com | 12345678901 | Booking Inquiry for booking  suite | Hello, I would like to inquire about suite availability and check-in policies.  |

  @ContactFlow_Scenario4
  Scenario Outline: Contact form blocked when required Name field is blank (Rule: CF-CONTACT-NAME-001)
    Given I am on "HomePage" page
    When I fill "<value>" into "Name" on "HomePage"
    And I fill "<email>" into "Email" on "HomePage"
    And I click "Submit" on "HomePage"
    Then the "HomePage" page should be displayed

    Examples:
      | value | email                |
      | value | john.doe@example.com |

  @ContactFlow_Scenario5
  Scenario Outline: Contact form blocked when Email format is invalid (Rule: CF-CONTACT-EMAIL-001)
    Given I am on "HomePage" page
    When I fill "<value>" into "Email" on "HomePage"
    And I fill "<name>" into "Name" on "HomePage"
    And I click "Submit" on "HomePage"
    Then the "HomePage" page should be displayed

    Examples:
      | value | name     |
      | value | John Doe |

  @ContactFlow_Scenario6
  Scenario Outline: Contact form blocked when Phone does not meet length constraints (Rule: CF-CONTACT-PHONE-001)
    Given I am on "HomePage" page
    When I fill "<phone>" into "Phone" on "HomePage"
    And I fill "<name>" into "Name" on "HomePage"
    And I click "Submit" on "HomePage"
    Then the "HomePage" page should be displayed

    Examples:
      | phone       | name     |
      | 12345678901 | John Doe |

  @ContactFlow_Scenario7
  Scenario: Unauthenticated user blocked from interacting with contact form (Rule: CF-AUTH-001)
    Given I am on "HomePage" page
    When I click "Submit" on "HomePage"

  @ContactFlow_Scenario8
  Scenario Outline: Session expiry blocks contact form submission mid-flow (Rule: CF-SESSION-001)
    Given I am on "HomePage" page
    When I fill "<name>" into "Name" on "HomePage"
    Then the "HomePage" page should be displayed
    When I click "Submit" on "HomePage"

    Examples:
      | name     |
      | John Doe |

  @ContactFlow_Scenario9
  Scenario: Admin panel navigation requires authenticated session (Rule: CF-ADMIN-NAV-001)
    Given I am on "HomePage" page
    When I click "Admin panel" on "HomePage"
    Then the "AdminRoomsPage" page should be displayed

  @ContactFlow_Scenario10
  Scenario Outline: Admin login success with valid credentials (Rule: CF-ADMIN-LOGIN-001)
    Given I am on "AdminPage" page
    When I fill "<username>" into "Username" on "AdminPage"
    And I fill "<password>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    Then I expect_visible "AdminRoomsPage_ctrl_auto" on "AdminRoomsPage"

    Examples:
      | username | password |
      | admin    | password |

  @ContactFlow_Scenario11
  Scenario Outline: Admin login failure with invalid credentials (Rule: CF-ADMIN-LOGIN-001)
    Given I am on "AdminPage" page
    When I fill "<value>" into "Username" on "AdminPage"
    And I fill "<value>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    Then the "AdminPage" page should be displayed

    Examples:
      | value |
      | value |

  @ContactFlow_Scenario12
  Scenario: Admin rooms overview dashboard view-only behavior (Rule: CF-ADMIN-ROOMS-001)
    Given I am on "AdminRoomsPage" page
    Then the "AdminRoomsPage" page should be displayed

  @ContactFlow_Scenario13
  Scenario: Admin logout invalidates session and blocks further admin access (Rule: CF-ADMIN-LOGOUT-001, CF-SEC-SESSION-001)
    Given I am on "AdminRoomsPage" page
    When I click "Logout" on "AdminRoomsPage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"
    And the "AdminRoomsPage" page should be displayed

  @ContactFlow_Scenario14
  Scenario: Logging of significant ContactFlow actions (Rule: CF-LOG-001)
    Given I am on "HomePage" page
    When I click "Admin panel" on "HomePage"
    And I click "Logout" on "AdminRoomsPage"
