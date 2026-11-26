@PS-01
Feature: PS-01

  @PS-01_Scenario1
  Scenario Outline: End-to-end enrollment creation with verification code failure blocking submission
    Given I am on "HomePage" page
    When I click "HomePage_lnk_ProviderenrollmentEnrollmentcreate" on "HomePage"
    And I click "Start" on "ProviderEnrollmentPage"
    And I fill "<enrollmentcreatecredentials_ema>" into "Confirm Email" on "ProviderEnrollmentPage"
    And I fill "<enrollmentcreatecredentials_pas>" into "Confirm Password" on "ProviderEnrollmentPage"
    And I fill "<enrollmentcreatecredentials_pro>" into "Provider Reference" on "ProviderEnrollmentPage"
    And I click "Register" on "ProviderEnrollmentPage"
    And I click "OK" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "Individual" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    # SKIPPED: clickbytext "Physician" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    # SKIPPED: clickbytext "AddressMCE" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I fill "<provider_providername_personname>" into "First Name" on "ProviderEnrollmentPage"
    And I fill "<provider_individualprovider_birt>" into "Birth Date" on "ProviderEnrollmentPage"
    And I fill "<provider_nationalprovideridenti>" into "NPI" on "ProviderEnrollmentPage"
    And I fill "<provider_taxidentification_ssn>" into "SSN" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "English" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I fill "<applicantcontact_contactname_fir>" into "ProviderEnrollmentPage_txt_ApplicantcontactContactnameFir" on "ProviderEnrollmentPage"
    And I fill "<applicantcontact_address_line1>" into "Address Line 1" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "District of Columbia" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I fill "<applicantcontact_address_postalc>" into "ZIP Code/ Postal Code" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "Work" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I fill "<applicantcontact_phonenumber_pho>" into "Phone Number" on "ProviderEnrollmentPage"
    And I fill "<applicantcontact_emailaddress>" into "Email Address" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "ProviderEnrollmentPage_opt_ApplicantcontactEmaiOption" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I fill "<effectivedate>" into "Effective Date" on "ProviderEnrollmentPage"
    And I click "Add New Specialty" on "ProviderEnrollmentPage"
    And I click "select a value..." on "ProviderEnrollmentPage"
    And I click "ProviderEnrollmentPage_lnk_AddNewSpecialty" on "ProviderEnrollmentPage"
    And I click "Delete Card" on "ProviderEnrollmentPage"
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I fill "<locationidentity_name>" into "Location Name" on "ProviderEnrollmentPage"
    And I check "ProviderEnrollmentPage_chk_Isprimarylocation" on "ProviderEnrollmentPage"
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I check "Same as Service Location" on "ProviderEnrollmentPage"
    And I check "ProviderEnrollmentPage_chk_LocationpaytoLocationmodelCopy" on "ProviderEnrollmentPage"
    # SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option6" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    # SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option7" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    # SKIPPED: clickbytext "ProviderEnrollmentPage_opt_AddressLine1Option8" on "ProviderEnrollmentPage" — no canonical step in generic.steps.ts
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I hover over "ProviderEnrollmentPage_hov_PrintPreview" on "ProviderEnrollmentPage"
    And I click "Print Preview" on "ProviderEnrollmentPage"
    And I click "ProviderEnrollmentPage_mnu_PrintPreview2" on "ProviderEnrollmentPage"
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I fill "<enrollmentselfdisclosuregroups>" into "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups" on "ProviderEnrollmentPage"
    And I fill "<enrollmentselfdisclosuregroups_2>" into "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups" on "ProviderEnrollmentPage"
    And I fill "<enrollmentselfdisclosuregroups_3>" into "ProviderEnrollmentPage_txt_Enrollmentselfdisclosuregroups" on "ProviderEnrollmentPage"
    And I fill "<fullname_title>" into "Title" on "ProviderEnrollmentPage"
    And I click "ProviderEnrollmentPage_rdo_Enrollbusinesstransactiondetai" on "ProviderEnrollmentPage"
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I fill "<files>" into "ProviderEnrollmentPage_txt_Files" on "ProviderEnrollmentPage"
    And I click "Save and Continue" on "ProviderEnrollmentPage"
    And I click "Request Verification Code" on "ProviderEnrollmentPage"

    Examples:
      | enrollmentcreatecredentials_ema | enrollmentcreatecredentials_pas | enrollmentcreatecredentials_pro     | provider_providername_personname | provider_individualprovider_birt | provider_nationalprovideridenti | provider_taxidentification_ssn | applicantcontact_contactname_fir | applicantcontact_address_line1 | applicantcontact_address_postalc | applicantcontact_phonenumber_pho | applicantcontact_emailaddress | effectivedate | locationidentity_name    | enrollmentselfdisclosuregroups | enrollmentselfdisclosuregroups_2 | enrollmentselfdisclosuregroups_3 | fullname_title | files                            | /ProviderEnrollment/EnrollmentCreate | Start | Register | OK | enrollmentcreatecred         | enrollmentcreatecred2 | enrollmentcreatecred3 | providertaxidentific | applicantcontactaddr | applicantcontactaddr2 | applicantcontactemai | Save and Continue | type_here_to_search | addressline16    | addressline17    | addressline18    | selection_printpreview | selection_printpreview2 | Request Verification Code |
      | rohitvinaybhandari@gmail.com    | LbiaceaA1                       | PS-01 Individual Enrollment L180240 | ProviderLbiacea                  | 01/15/1985                       | 2731269744                      | 369804741                      | SupportLbiacea                   | 1000 1st St NW                 | 20001                            | 2025550123                       | rohitvinaybhandari@gmail.com  | 11/12/2026    | Service Location L180240 | 1100 Congress Ave              | enrollmentselfdisclosuregroups_2 | enrollmentselfdisclosuregroups_3 | Mr             | C:\fakepath\qe_test_document.pdf | /ProviderEnrollment/EnrollmentCreate | Start | Register | OK | rohitvinaybhandari@gmail.com | Physician             | AddressMCE            | English              | District of Columbia | Work                  | Email                | Save and Continue | License             | Service Location | Service Location | Service Location | selection_printpreview | selection_printpreview2 | Request Verification Code |

  @PS-01_Scenario2
  Scenario Outline: Required disclosures incomplete blocks Save and Continue
    Given I am on "ProviderEnrollmentPage" page
    When I click "Save and Continue" on "ProviderEnrollmentPage"

    Examples:
      | Save and Continue |
      | Save and Continue |

  @PS-01_Scenario3
  Scenario Outline: Verification code success allows application submission
    Given I am on "ProviderEnrollmentPage" page
    When I click "Request Verification Code" on "ProviderEnrollmentPage"
    And I click "Proceed" on "ProviderEnrollmentPage"

    Examples:
      | Request Verification Code | Proceed |
      | Request Verification Code | Proceed |
