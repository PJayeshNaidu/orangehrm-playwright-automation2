@Demo
Feature: Demo Self-Healing Verification

  @Demo_Scenario1
  Scenario: Contact form submit with step repair
    Given I navigate on "HomePage" page
    When I fill "Jane Doe" into "Name" on "HomePage"
    And I fill "jane.doe@example.com" into "Email" on "HomePage"
    And I fill "012345678901" into "Phone" on "HomePage"
    And I fill "Booking Inquiry for Suite" into "Subject" on "HomePage"
    And I fill "Hello, I would like to inquire about suite availability." into "description" on "HomePage"
    And I click "Submit" on "HomePage"
    Then I expect_visible "HomePage_ctrl_auto" on "HomePage"
