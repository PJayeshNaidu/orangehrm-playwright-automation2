@ContactUs
Feature: ContactUs

  @ContactUs_Scenario1
  Scenario Outline: End-to-end authenticated contact inquiry and admin rooms access (Rule: BR-AUTH-01, BR-SESSION-01, BR-FORM-06, BR-ADMIN-01)
    Given I am on "HomePage" page
    When I fill "<Jane Doe>" into "Name" on "HomePage"
    And I fill "<jane.doe@example.com>" into "Email" on "HomePage"
    And I fill "<phone>" into "Phone" on "HomePage"
    And I fill "<Booking Inquiry for Suite>" into "Subject" on "HomePage"
    And I fill "<Hello, I would like to inquire about suite availability and check-in policies.>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"
    When I click "Admin panel" on "HomePage"
    Then I expect_visible "Username" on "AdminPage"
    When I fill "<admin>" into "Username" on "AdminPage"
    And I fill "<passwrod>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    And I fill "<password>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    Then I expect_visible "AdminRoomsPage_ctrl_auto" on "AdminRoomsPage"
    When I click "Logout" on "AdminRoomsPage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"

    Examples:
      | Jane Doe | jane.doe@example.com | phone        | Booking Inquiry for Suite | Hello, I would like to inquire about suite availability and check-in policies. | admin | passwrod | password |
      | Jane Doe | jane.doe@example.com | 012345678901 | Booking Inquiry for Suite | Hello, I would like to inquire about suite availability and check-in policies. | admin | passwrod | password |

  @ContactUs_Scenario2
  Scenario: Contact section visibility and loading in viewport (Rule: BR-SESSION-01, BR-LOG-01)

  @ContactUs_Scenario3
  Scenario Outline: Contact form valid submission with all required fields (Rule: BR-FORM-01 to BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<Jane Doe>" into "Name" on "HomePage"
    And I fill "<jane.doe@example.com>" into "Email" on "HomePage"
    And I fill "<phone>" into "Phone" on "HomePage"
    And I fill "<Booking Inquiry for Suite>" into "Subject" on "HomePage"
    And I fill "<Hello, I would like to inquire about suite availability and check-in policies.>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"

    Examples:
      | Jane Doe | jane.doe@example.com | phone        | Booking Inquiry for Suite | Hello, I would like to inquire about suite availability and check-in policies. |
      | Jane Doe | jane.doe@example.com | 012345678901 | Booking Inquiry for Suite | Hello, I would like to inquire about suite availability and check-in policies. |

  @ContactUs_Scenario4
  Scenario Outline: Contact form blocked when Name field is invalid (Rule: BR-FORM-01, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<value>" into "Name" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | value |
      | value |

  @ContactUs_Scenario5
  Scenario Outline: Contact form blocked when Email field is invalid (Rule: BR-FORM-02, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<invalid-email-format>" into "Email" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | invalid-email-format |
      | jane.doe@example.com |

  @ContactUs_Scenario6
  Scenario Outline: Contact form blocked when Phone field is invalid (Rule: BR-FORM-03, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<invalid-phone>" into "Phone" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | invalid-phone |
      | 012345678901  |

  @ContactUs_Scenario7
  Scenario Outline: Contact form blocked when Subject field is invalid (Rule: BR-FORM-04, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<Hi>" into "Subject" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | Hi |
      | Hi |

  @ContactUs_Scenario8
  Scenario Outline: Contact form blocked when Description field is invalid (Rule: BR-FORM-05, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<Short>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | Short |
      | Short |

  @ContactUs_Scenario9
  Scenario Outline: Contact form submission blocked when session expires before submit (Rule: BR-SESSION-01, BR-FORM-06)
    Given I am on "HomePage" page
    When I fill "<Valid description before session expiry>" into "description" on "HomePage"
    And I click "Submit" on "HomePage"

    Examples:
      | Valid description before session expiry                                        |
      | Hello, I would like to inquire about suite availability and check-in policies. |

  @ContactUs_Scenario10
  Scenario: Unauthenticated user blocked from using contact form (Rule: BR-AUTH-01)

  @ContactUs_Scenario11
  Scenario: Navigation to admin panel from homepage and access control (Rule: BR-NAV-01, BR-LOG-03)
    Given I am on "HomePage" page
    When I click "Admin panel" on "HomePage"
    Then I expect_visible "Username" on "AdminPage"

  @ContactUs_Scenario12
  Scenario Outline: Admin login failure with incorrect password (Rule: BR-ADMIN-01, BR-LOG-04)
    Given I am on "AdminPage" page
    When I fill "<admin>" into "Username" on "AdminPage"
    And I fill "<passwrod>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"

    Examples:
      | admin | passwrod |
      | admin | passwrod |

  @ContactUs_Scenario13
  Scenario Outline: Admin login success with correct credentials and rooms overview access (Rule: BR-ADMIN-01, BR-LOG-04)
    Given I am on "AdminPage" page
    When I fill "<admin>" into "Username" on "AdminPage"
    And I fill "<password>" into "Password" on "AdminPage"
    And I click "Login" on "AdminPage"
    Then I expect_visible "AdminRoomsPage_ctrl_auto" on "AdminRoomsPage"

    Examples:
      | admin | password |
      | admin | password |

  @ContactUs_Scenario14
  Scenario: Rooms overview dashboard fields presence and loading state

  @ContactUs_Scenario15
  Scenario: Admin logout terminates session and redirects to homepage (Rule: BR-ADMIN-02, BR-LOG-04)
    Given I am on "AdminRoomsPage" page
    When I click "Logout" on "AdminRoomsPage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"
