Telerik Registration Wizard Demo – Full Registration Flow

@scenario_end_to_end_registration_wizard_completion_with_valid_data_rule_wd_nav_001_wd_nav_003_wd_conf_001
Test Scenario: End-to-end registration wizard completion with valid data (Rule: WD-NAV-001, WD-NAV-003, WD-CONF-001)
   As a REGISTRATION_WIZARD_USER I want to Complete the full Telerik registration wizard flow from landing to confirmation so that Verify guided step sequence, successful submission via Done, and confirmation acknowledgment
   - Given the user opens the Telerik Wizard demo page "/aspnet-core/wizard"
      - Page "/aspnet-core/wizard" is loaded and the wizard initial step is visible
      - Wizard step indicator shows the first step as active per Rule WD-NAV-001
   - When the user reviews the initial account details step without changing any fields
      - Account details step content is displayed on "/aspnet-core/wizard"
      - Next button for account details step is present but progression depends on validation per Rule WD-NAV-002
   - When the user clicks "Next" on the account details step
      - Clicking AccountDetails.Next triggers validation for account details per Rule WD-VAL-001
      - On passing validation, the wizard transitions to the personal information step node P2 per Rule WD-NAV-001
   - When the user enters "aron" in the full name field
      - PersonalDetails.FullName contains "aron" and is non-empty per Rule WD-PERS-001
      - No validation error is shown for PersonalDetails.FullName after entry per Rule WD-VAL-003
   - When the user enters "ger" in the country field
      - PersonalDetails.Country input value is "ger" before list selection
      - Country autocomplete/list is populated based on "ger" input per Rule WD-PERS-002
   - When the user selects "Germany" from the country list
      - PersonalDetails.Country final selected value is "Germany" per Rule WD-PERS-002
      - No country validation error is displayed after selecting "Germany" per Rule WD-VAL-003
   - When the user selects "Female" in the gender radio group
      - PersonalDetails.Gender has option "Female" selected per Rule WD-PERS-003
      - Gender field shows no validation error after selection per Rule WD-VAL-003
   - When the user enters "test" in the about text field
      - PersonalDetails.About contains "test" and is non-empty per Rule WD-PERS-004
      - No validation error is shown for PersonalDetails.About after entry per Rule WD-VAL-003
   - When the user clicks "Next" on the personal information step
      - Clicking PersonalInformation.Next validates all personal details fields per Rule WD-VAL-001
      - On passing validation, the wizard transitions to the payment and preferences step node P3 per Rule WD-NAV-001
   - When the user selects "Visa" in the payment type radio group
      - PaymentDetails.PaymentType has option "Visa" selected per Rule WD-PAY-001
      - No validation error is shown for PaymentDetails.PaymentType after selection per Rule WD-VAL-003
   - When the user enters "1234-5678-9098-7654" in the card number field
      - PaymentDetails.CardNumber contains "1234-5678-9098-7654" per Rule WD-PAY-002
      - Card number passes format and length validation on this step per Rule WD-VAL-001
   - When the user enters "234" in the CSV number field
      - PaymentDetails.CSVNumber contains "234" and is numeric per Rule WD-PAY-003
      - CSV field shows no validation error after entry per Rule WD-VAL-003
   - When the user enters "month/2222" in the expiration date field
      - PaymentDetails.ExpirationDate contains "month/2222" per Rule WD-PAY-004
      - Expiration date passes format and future-date validation per Rule WD-VAL-001
   - When the user enters "aron micheal" in the card holder name field
      - PaymentDetails.CardHolderName contains "aron micheal" and is non-empty per Rule WD-PAY-005
      - No validation error is shown for PaymentDetails.CardHolderName after entry per Rule WD-VAL-003
   - When the user clicks "Done" to submit the wizard form
      - Clicking PaymentPreferences.Done triggers final step validation per Rule WD-NAV-003 and WD-VAL-001
      - On passing validation, the wizard form is submitted and node P4 is reached per Rule WD-CONF-001
   - Then a registration confirmation dialog is shown after successful submission
      - Confirmation dialog or message is displayed (node P5) indicating successful registration per Rule WD-CONF-001
      - Done button is no longer actionable while confirmation dialog is open per Rule WD-NAV-004
   - When the user clicks "OK" on the confirmation dialog
      - Clicking Confirmation.OK closes the confirmation dialog per Rule WD-CONF-002
      - Wizard process reaches ENDNODE and no further submission is triggered per Rule WD-NAV-004

@scenario_account_details_step_blocks_progression_when_invalid_rule_wd_nav_002_wd_val_004
Test Scenario: Account details step blocks progression when invalid (Rule: WD-NAV-002, WD-VAL-004)
   As a REGISTRATION_WIZARD_USER I want to Attempt to proceed from account details step with missing required data so that Verify navigation is blocked and validation errors are shown for account details
   - Given the user is on the account details step of the wizard page "/aspnet-core/wizard"
      - AccountDetailsStep is active on "/aspnet-core/wizard" per Rule WD-NAV-001
      - Required account fields are visible but left blank for this test per Rule WD-VAL-004
   - When the user clicks "Next" on the account details step with required fields blank
      - Wizard remains on AccountDetailsStep and does not transition to P2 per Rule WD-NAV-002
      - Validation errors are displayed for each blank required account field per Rule WD-VAL-002
   - When the user corrects the invalid account details fields with valid values
      - Previously shown account details error messages are cleared after correction per Rule WD-VAL-003
      - AccountDetails.Next becomes able to progress once all required fields are valid per Rule WD-VAL-004

@scenario_personal_information_step_validation_errors_and_correction_loop_rule_wd_pers_001_wd_pers_002_wd_pers_003_wd_pers_004
Test Scenario: Personal information step validation errors and correction loop (Rule: WD-PERS-001, WD-PERS-002, WD-PERS-003, WD-PERS-004)
   As a REGISTRATION_WIZARD_USER I want to Enter invalid or incomplete personal information and attempt to proceed so that Verify personal information validation errors, correction, and successful progression
   - Given the user has navigated to the personal information step on "/aspnet-core/wizard"
      - PersonalInformationStep is active following account details per Rule WD-NAV-001
      - Full name, country, gender, and about fields are initially empty for this test per Rule WD-VAL-004
   - When the user clicks "Next" on the personal information step with all fields blank
      - Wizard remains on PersonalInformationStep and does not transition to P3 per Rule WD-NAV-002
      - Validation errors are displayed for FullName, Country, Gender, and About fields per Rule WD-VAL-002
   - When the user enters "aron" in the full name field to correct the error
      - Error message for PersonalDetails.FullName is cleared after entering "aron" per Rule WD-VAL-003
      - Full name now satisfies non-empty requirement per Rule WD-PERS-001
   - When the user enters "ger" in the country field and selects "Germany" from the list
      - PersonalDetails.Country final value is "Germany" and matches a valid list option per Rule WD-PERS-002
      - Country-related error message is cleared after selecting "Germany" per Rule WD-VAL-003
   - When the user selects "Female" in the gender radio group
      - Gender selection error is cleared once "Female" is selected per Rule WD-VAL-003
      - PersonalDetails.Gender now meets required selection rule per Rule WD-PERS-003
   - When the user enters "test" in the about text field
      - About field error is cleared after entering "test" per Rule WD-VAL-003
      - PersonalDetails.About meets non-empty requirement per Rule WD-PERS-004
   - When the user clicks "Next" on the personal information step after correcting all fields
      - Wizard transitions from PersonalInformationStep to payment and preferences step P3 per Rule WD-NAV-001
      - No personal information validation errors remain when progressing per Rule WD-VAL-001

@scenario_payment_and_preferences_step_validation_errors_and_correction_loop_rule_wd_pay_001_to_wd_pay_005
Test Scenario: Payment and preferences step validation errors and correction loop (Rule: WD-PAY-001 to WD-PAY-005)
   As a REGISTRATION_WIZARD_USER I want to Enter invalid payment details and attempt to submit via Done so that Verify payment step validation errors, correction, and successful submission readiness
   - Given the user is on the payment and preferences step on "/aspnet-core/wizard"
      - PaymentPreferencesStep is active after personal information per Rule WD-NAV-001
      - Payment type, card number, CSV, expiration date, and cardholder name fields are initially empty for this test per Rule WD-VAL-004
   - When the user clicks "Done" with all payment fields blank
      - Wizard remains on PaymentPreferencesStep and submission is blocked per Rule WD-NAV-003
      - Validation errors are displayed for all required payment fields per Rule WD-VAL-002
   - When the user selects "Visa" in the payment type radio group
      - PaymentDetails.PaymentType error is cleared after selecting "Visa" per Rule WD-VAL-003
      - Payment type now satisfies required selection per Rule WD-PAY-001
   - When the user enters "1234-5678-9098-7654" in the card number field
      - Card number error is cleared after entering "1234-5678-9098-7654" per Rule WD-VAL-003
      - Card number meets format and length constraints per Rule WD-PAY-002
   - When the user enters "234" in the CSV number field
      - CSV error is cleared after entering "234" per Rule WD-VAL-003
      - CSV number meets numeric and length constraints per Rule WD-PAY-003
   - When the user enters "month/2222" in the expiration date field
      - Expiration date error is cleared after entering "month/2222" per Rule WD-VAL-003
      - Expiration date meets format and future-date constraints per Rule WD-PAY-004
   - When the user enters "aron micheal" in the card holder name field
      - Cardholder name error is cleared after entering "aron micheal" per Rule WD-VAL-003
      - Cardholder name meets non-empty text requirement per Rule WD-PAY-005
   - When the user clicks "Done" after correcting all payment fields
      - Wizard proceeds to submit the form (node P4) when all payment validations pass per Rule WD-NAV-003
      - No payment-related validation errors remain at submission per Rule WD-VAL-001

@scenario_submission_error_handling_and_retry_on_wizard_form_rule_wd_nav_003_wd_val_001
Test Scenario: Submission error handling and retry on wizard form (Rule: WD-NAV-003, WD-VAL-001)
   As a REGISTRATION_WIZARD_USER I want to Handle a submission failure after clicking Done and retry so that Verify submission error display and ability to retry submission
   - Given the user has completed all wizard steps and is on the payment and preferences step ready to submit
      - All required payment fields are valid and PaymentPreferences.Done is enabled per Rule WD-NAV-003
      - No client-side validation errors are present before submission per Rule WD-VAL-001
   - When the user clicks "Done" and the submission fails server-side
      - Submission error message E4 is displayed indicating failure per Rule WD-NAV-003
      - Wizard remains in a state where user can review and retry submission (node A18)
   - When the user reviews the submission error and retries submission from the wizard
      - RetrySubmit triggers another submission attempt from node P4
      - On successful retry, confirmation dialog P5 is displayed per Rule WD-CONF-001

@scenario_post_submission_confirmation_acknowledgment_requirement_rule_wd_nav_004_wd_conf_002
Test Scenario: Post-submission confirmation acknowledgment requirement (Rule: WD-NAV-004, WD-CONF-002)
   As a REGISTRATION_WIZARD_USER I want to Acknowledge the registration confirmation dialog after successful submission so that Verify that confirmation is shown and must be explicitly acknowledged via OK
   - Given the wizard form submission has succeeded and a confirmation dialog is displayed
      - RegistrationConfirmationDialog is visible on "/aspnet-core/wizard" per Rule WD-CONF-001
      - Underlying wizard controls are not actionable until confirmation is acknowledged per Rule WD-NAV-004
   - When the user clicks "OK" on the confirmation dialog
      - Confirmation dialog closes after clicking Confirmation.OK per Rule WD-CONF-002
      - Wizard reaches its end state with no further pending actions per Rule WD-SCOPE-001

@scenario_viewer_role_read_only_access_to_wizard_steps_rule_wd_scope_001_wd_ux_001
Test Scenario: Viewer role read-only access to wizard steps (Rule: WD-SCOPE-001, WD-UX-001)
   As a REGISTRATION_WIZARD_VIEWER I want to Navigate to the wizard demo and inspect steps without editing so that Verify viewer can only view wizard pages and cannot modify fields or progress steps
   - Given the viewer opens the Telerik Wizard demo page "/aspnet-core/wizard"
      - Wizard initial step is displayed in view-only mode for REGISTRATION_WIZARD_VIEWER
      - No editable controls are enabled for the viewer role per roles specification
   - When the viewer attempts to click "Next" on the account details step
      - Clicking AccountDetails.Next does not change wizard state for REGISTRATION_WIZARD_VIEWER
      - No submission or progression endpoints are invoked for viewer role per roles specification
   - When the viewer inspects personal information and payment fields without editing
      - PersonalDetails and PaymentDetails fields are visible but disabled or non-editable for REGISTRATION_WIZARD_VIEWER
      - Viewer cannot submit or cancel the wizard per roles specification
Roles (reused across scenarios):
- REGISTRATION_WIZARD_USER: Interactive user who can fully operate the Telerik registration wizard demo, including filling steps, validating data, navigating, submitting, and acknowledging confirmation.
- REGISTRATION_WIZARD_VIEWER: Read-only user who can view the Telerik registration wizard demo steps and confirmation but cannot edit fields, progress the wizard, submit, or cancel.
