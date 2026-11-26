Telerik Registration Wizard Demo – Full Registration Flow
@scenario_end_to_end_registration_wizard_completion_with_valid_data_rule_wd_nav_001_wd_nav_003_wd_conf_001
Test Scenario: End-to-end registration wizard completion with valid data (Rule: WD-NAV-001, WD-NAV-003, WD-CONF-001)
   As a REGISTRATION_WIZARD_USER I want to Complete the full Telerik registration wizard flow from landing to confirmation so that Verify guided step sequence, successful submission via Done, and confirmation acknowledgment … having permissions Full wizard interaction including navigation, data entry, submission, and confirmation acknowledgment
   - User opens the Telerik Wizard demo page "/aspnet-core/wizard" and views the initial account details step.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User opens the Telerik Wizard demo page "/aspnet-core/wizard" and views the initial account details step.">>
      - AspnetCoreWizardPage_ctrl_auto is visible and the wizard initial step content is rendered.
      - Wizard step indicator shows the first step as active and no subsequent steps are marked active.
   - User reviews the initial account details step without changing any fields.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_btn_Next]
      - AspnetCoreWizardPage_btn_Next is visible and enabled on the account details step.
      - Account details fields remain with their default values and no validation messages are displayed before clicking Next.
   - User clicks "Next" on the account details step.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - Clicking AspnetCoreWizardPage_btn_Next triggers validation for account details fields.
      - On valid account details, the wizard transitions from the account details step to the personal information step (P2) and the Next button remains available for the new step.
   - User enters "aron" in the full name field on the personal information step.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsFullname | data: personaldetails_fullname]
      - AspnetCoreWizardPage_txt_PersonaldetailsFullname accepts text input and its value is updated to the test data key personaldetails_fullname.
      - No validation error message is shown for the full name field after entry and the field is not marked invalid.
   - User enters "ger" in the country field on the personal information step.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsCountry | data: personaldetails_country]
      - AspnetCoreWizardPage_txt_PersonaldetailsCountry accepts text input and its value is updated to the test data key personaldetails_country.
      - An autocomplete or list of country options becomes visible and populated based on the entered prefix.
   - User selects "Germany" from the populated country list.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_opt_PersonaldetailsCountOption | data: personaldetails_country]
      - Clicking AspnetCoreWizardPage_opt_PersonaldetailsCountOption selects the Germany option for the country field.
      - The country field displays Germany as the final selected value and no country validation error is visible.
   - User selects "Female" in the gender radio group.— [AspnetCoreWizardPage | select_radio | AspnetCoreWizardPage_rdo_Gender]
      - AspnetCoreWizardPage_rdo_Gender is visible and the Female option can be selected.
      - After selection, the gender field is marked as valid and no gender-related validation error is displayed.
   - User enters "test" in the about text field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsAbout | data: personaldetails_about]
      - AspnetCoreWizardPage_txt_PersonaldetailsAbout accepts text input and its value is updated to the test data key personaldetails_about.
      - No validation error message is shown for the about field after entry and the field is not marked invalid.
   - User clicks "Next" on the personal information step.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - Clicking AspnetCoreWizardPage_btn_Next triggers validation for all personal information fields (full name, country, gender, about).
      - On successful validation, the wizard transitions from the personal information step to the payment and preferences step (P3).
   - User selects "Visa" in the payment type radio group.— [AspnetCoreWizardPage | select_radio | AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype]
      - AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype is visible and the Visa option can be selected.
      - After selection, the payment type field is marked as valid and no payment type validation error is displayed.
   - User enters "1234-5678-9098-7654" in the card number field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCardnumber | data: paymentdetails_cardnumber]
      - AspnetCoreWizardPage_txt_PaymentdetailsCardnumber accepts text input and its value is updated to the test data key paymentdetails_cardnumber.
      - The card number field passes format and length validation and no card number error message is displayed.
   - User enters "234" in the CSV number field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber | data: paymentdetails_csvnumber]
      - AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber accepts numeric input and its value is updated to the test data key paymentdetails_csvnumber.
      - The CSV field enforces numeric-only input, meets length constraints, and no CSV validation error is displayed.
   - User enters "month/2222" in the expiration date field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate | data: paymentdetails_expirationdate]
      - AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate accepts text input and its value is updated to the test data key paymentdetails_expirationdate.
      - The expiration date field passes format and future-date validation and no expiration date error message is displayed.
   - User enters "aron micheal" in the card holder name field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCardholdername | data: paymentdetails_cardholdername]
      - AspnetCoreWizardPage_txt_PaymentdetailsCardholdername accepts text input and its value is updated to the test data key paymentdetails_cardholdername.
      - The card holder name field is non-empty and no card holder name validation error is displayed.
   - User clicks "Done" to submit the wizard form from the payment and preferences step.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Done]
      - AspnetCoreWizardPage_btn_Done is visible and enabled when all payment and preference fields are valid.
      - Clicking AspnetCoreWizardPage_btn_Done triggers final validation and submits the wizard, transitioning to the confirmation node (P4).
   - A registration confirmation dialog is shown after successful submission.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_btn_Ok]
      - A confirmation dialog overlay is visible on AspnetCoreWizardPage and contains the AspnetCoreWizardPage_btn_Ok control.
      - While the confirmation dialog is open, AspnetCoreWizardPage_btn_Done is not actionable and underlying wizard inputs cannot be modified.
   - User clicks "OK" on the confirmation dialog to acknowledge completion.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Ok]
      - Clicking AspnetCoreWizardPage_btn_Ok closes the confirmation dialog overlay.
      - After the dialog closes, the wizard is in its end state with no further submission actions available and no additional steps to progress.
@scenario_account_details_step_blocks_progression_when_invalid_rule_wd_nav_002_wd_val_004
Test Scenario: Account details step blocks progression when invalid (Rule: WD-NAV-002, WD-VAL-004)
   As a REGISTRATION_WIZARD_USER I want to Attempt to proceed from account details step with missing required data so that Verify navigation is blocked and validation errors are shown for account details … having permissions Full wizard interaction including navigation and data entry on account details step
   - User is on the account details step of the wizard page "/aspnet-core/wizard" with required fields blank.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_btn_Next]
      - AspnetCoreWizardPage_btn_Next is visible on the account details step and required account fields are displayed.
      - Required account fields are empty for this test and no personal or payment fields are yet visible.
   - User clicks "Next" on the account details step with required fields blank.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - Clicking AspnetCoreWizardPage_btn_Next with blank required account fields does not navigate to the personal information step.
      - Validation error messages appear for each blank required account field and the step indicator remains on the account details step.
   - User corrects the invalid account details fields with valid values.— [AspnetCoreWizardPage | fill]
      - After entering valid values into all required account details fields, previously displayed error messages are cleared.
      - AspnetCoreWizardPage_btn_Next becomes enabled for progression and clicking it now allows navigation to the next step.
@scenario_personal_information_step_validation_errors_and_correction_loop_rule_wd_pers_001_wd_pers_002_wd_pers_003_wd_pers_004
Test Scenario: Personal information step validation errors and correction loop (Rule: WD-PERS-001, WD-PERS-002, WD-PERS-003, WD-PERS-004)
   As a REGISTRATION_WIZARD_USER I want to Enter invalid or incomplete personal information and attempt to proceed so that Verify personal information validation errors, correction, and successful progression … having permissions Full wizard interaction including navigation and data entry on personal information step
   - User has navigated to the personal information step on "/aspnet-core/wizard" with all personal fields initially empty.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_txt_PersonaldetailsFullname]
      - AspnetCoreWizardPage_txt_PersonaldetailsFullname, AspnetCoreWizardPage_txt_PersonaldetailsCountry, AspnetCoreWizardPage_rdo_Gender, and AspnetCoreWizardPage_txt_PersonaldetailsAbout are visible on the personal information step.
      - All personal information fields are empty and no payment fields are yet visible.
   - User clicks "Next" on the personal information step with all fields blank.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - Clicking AspnetCoreWizardPage_btn_Next with all personal information fields blank does not navigate to the payment and preferences step.
      - Validation error messages are displayed for full name, country, gender, and about fields and the step indicator remains on the personal information step.
   - User enters "aron" in the full name field to correct the error.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsFullname | data: personaldetails_fullname]
      - AspnetCoreWizardPage_txt_PersonaldetailsFullname value is updated to the test data key personaldetails_fullname.
      - The validation error message associated with the full name field is cleared and the field is marked valid.
   - User enters "ger" in the country field and selects "Germany" from the list.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsCountry | data: personaldetails_country]
      - AspnetCoreWizardPage_txt_PersonaldetailsCountry value is updated to the test data key personaldetails_country and an options list is displayed.
      - Country options list includes Germany and is visible for selection.
   - User selects "Germany" from the country options list.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_opt_PersonaldetailsCountOption | data: personaldetails_country]
      - Clicking AspnetCoreWizardPage_opt_PersonaldetailsCountOption selects Germany as the country.
      - The country field error message is cleared and the field is marked valid.
   - User selects "Female" in the gender radio group.— [AspnetCoreWizardPage | select_radio | AspnetCoreWizardPage_rdo_Gender]
      - AspnetCoreWizardPage_rdo_Gender allows selecting the Female option.
      - The gender field error message is cleared and the field is marked valid after selection.
   - User enters "test" in the about text field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PersonaldetailsAbout | data: personaldetails_about]
      - AspnetCoreWizardPage_txt_PersonaldetailsAbout value is updated to the test data key personaldetails_about.
      - The about field error message is cleared and the field is marked valid after entry.
   - User clicks "Next" on the personal information step after correcting all fields.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - Clicking AspnetCoreWizardPage_btn_Next after all personal fields are valid navigates to the payment and preferences step.
      - No personal information validation errors remain visible when progression occurs.
@scenario_payment_and_preferences_step_validation_errors_and_correction_loop_rule_wd_pay_001_to_wd_pay_005
Test Scenario: Payment and preferences step validation errors and correction loop (Rule: WD-PAY-001 to WD-PAY-005)
   As a REGISTRATION_WIZARD_USER I want to Enter invalid payment details and attempt to submit via Done so that Verify payment step validation errors, correction, and successful submission readiness … having permissions Full wizard interaction including data entry and submission on payment and preferences step
   - User is on the payment and preferences step on "/aspnet-core/wizard" with all payment fields initially empty.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_txt_PaymentdetailsCardnumber]
      - AspnetCoreWizardPage_txt_PaymentdetailsCardnumber, AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber, AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate, AspnetCoreWizardPage_txt_PaymentdetailsCardholdername, and AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype are visible.
      - All payment-related fields are empty and AspnetCoreWizardPage_btn_Done is visible for submission.
   - User clicks "Done" with all payment fields blank.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Done]
      - Clicking AspnetCoreWizardPage_btn_Done with blank payment fields does not submit the wizard or navigate away from the payment step.
      - Validation error messages are displayed for payment type, card number, CSV, expiration date, and cardholder name fields.
   - User selects "Visa" in the payment type radio group.— [AspnetCoreWizardPage | select_radio | AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype]
      - AspnetCoreWizardPage_rdo_PaymentdetailsPaymenttype allows selecting the Visa option.
      - The payment type error message is cleared and the field is marked valid after selection.
   - User enters "1234-5678-9098-7654" in the card number field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCardnumber | data: paymentdetails_cardnumber]
      - AspnetCoreWizardPage_txt_PaymentdetailsCardnumber value is updated to the test data key paymentdetails_cardnumber.
      - The card number error message is cleared and the field meets format and length constraints.
   - User enters "234" in the CSV number field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber | data: paymentdetails_csvnumber]
      - AspnetCoreWizardPage_txt_PaymentdetailsCsvnumber value is updated to the test data key paymentdetails_csvnumber.
      - The CSV error message is cleared and the field enforces numeric-only input and correct length.
   - User enters "month/2222" in the expiration date field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate | data: paymentdetails_expirationdate]
      - AspnetCoreWizardPage_txt_PaymentdetailsExpirationdate value is updated to the test data key paymentdetails_expirationdate.
      - The expiration date error message is cleared and the field meets format and future-date constraints.
   - User enters "aron micheal" in the card holder name field.— [AspnetCoreWizardPage | fill | AspnetCoreWizardPage_txt_PaymentdetailsCardholdername | data: paymentdetails_cardholdername]
      - AspnetCoreWizardPage_txt_PaymentdetailsCardholdername value is updated to the test data key paymentdetails_cardholdername.
      - The cardholder name error message is cleared and the field is non-empty and marked valid.
   - User clicks "Done" after correcting all payment fields.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Done]
      - Clicking AspnetCoreWizardPage_btn_Done when all payment fields are valid submits the wizard and transitions to the confirmation node.
      - No payment-related validation errors remain visible at the time of submission.
@scenario_submission_error_handling_and_retry_on_wizard_form_rule_wd_nav_003_wd_val_001
Test Scenario: Submission error handling and retry on wizard form (Rule: WD-NAV-003, WD-VAL-001)
   As a REGISTRATION_WIZARD_USER I want to Handle a submission failure after clicking Done and retry so that Verify submission error display and ability to retry submission … having permissions Full wizard interaction including submission and retry on payment and preferences step
   - User has completed all wizard steps and is on the payment and preferences step ready to submit.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_btn_Done]
      - AspnetCoreWizardPage_btn_Done is visible and enabled, indicating all required payment fields are valid.
      - No client-side validation error messages are present on the payment and preferences step before submission.
   - User clicks "Done" and the submission fails server-side.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Done]
      - Clicking AspnetCoreWizardPage_btn_Done sends a submission request and the wizard remains on the payment and preferences step when the server-side failure occurs.
      - A submission error message (e.g., E4) is displayed on the page and the user can still interact with the payment step controls.
   - User reviews the submission error and retries submission from the wizard.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Done]
      - After the error is displayed, clicking AspnetCoreWizardPage_btn_Done again triggers a new submission attempt.
      - On successful retry, the error message is cleared and the registration confirmation dialog becomes visible.
@scenario_post_submission_confirmation_acknowledgment_requirement_rule_wd_nav_004_wd_conf_002
Test Scenario: Post-submission confirmation acknowledgment requirement (Rule: WD-NAV-004, WD-CONF-002)
   As a REGISTRATION_WIZARD_USER I want to Acknowledge the registration confirmation dialog after successful submission so that Verify that confirmation is shown and must be explicitly acknowledged via OK … having permissions Full wizard interaction including viewing and acknowledging confirmation dialog
   - Wizard form submission has succeeded and a confirmation dialog is displayed.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_btn_Ok]
      - A confirmation dialog overlay is visible on AspnetCoreWizardPage and contains the AspnetCoreWizardPage_btn_Ok control.
      - Underlying wizard controls such as AspnetCoreWizardPage_btn_Done are not actionable while the confirmation dialog is displayed.
   - User clicks "OK" on the confirmation dialog.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Ok]
      - Clicking AspnetCoreWizardPage_btn_Ok closes the confirmation dialog overlay.
      - After the dialog closes, the wizard is in its end state and no further progression or submission actions are available.
@scenario_viewer_role_read_only_access_to_wizard_steps_rule_wd_scope_001_wd_ux_001
Test Scenario: Viewer role read-only access to wizard steps (Rule: WD-SCOPE-001, WD-UX-001)
   As a REGISTRATION_WIZARD_VIEWER I want to Navigate to the wizard demo and inspect steps without editing so that Verify viewer can only view wizard pages and cannot modify fields or progress steps … having permissions Read-only access to wizard pages with no ability to edit fields or submit
   - Viewer opens the Telerik Wizard demo page "/aspnet-core/wizard".— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Viewer opens the Telerik Wizard demo page "/aspnet-core/wizard".">>
      - AspnetCoreWizardPage_ctrl_auto is visible and the initial wizard step content is rendered for the viewer role.
      - Editable controls such as text boxes and radio buttons are present but rendered in disabled or read-only state for REGISTRATION_WIZARD_VIEWER.
   - Viewer attempts to click "Next" on the account details step.— [AspnetCoreWizardPage | click | AspnetCoreWizardPage_btn_Next]
      - AspnetCoreWizardPage_btn_Next is either disabled or clicking it does not change the wizard step for REGISTRATION_WIZARD_VIEWER.
      - No submission or progression request is sent and the step indicator remains on the initial account details step.
   - Viewer inspects personal information and payment fields without editing.— [AspnetCoreWizardPage | expect_visible | AspnetCoreWizardPage_txt_PersonaldetailsFullname]
      - Personal information and payment fields (e.g., AspnetCoreWizardPage_txt_PersonaldetailsFullname, AspnetCoreWizardPage_txt_PaymentdetailsCardnumber) are visible but cannot be edited (read-only or disabled) for REGISTRATION_WIZARD_VIEWER.
      - Viewer cannot trigger submission or cancellation actions; AspnetCoreWizardPage_btn_Done remains disabled or non-functional for this role.
Roles (reused across scenarios):
- REGISTRATION_WIZARD_USER: Interactive user who can fully operate the Telerik registration wizard demo, including filling steps, validating data, navigating, submitting, and acknowledging confirmation.
- REGISTRATION_WIZARD_VIEWER: Read-only user who can view the Telerik registration wizard demo steps and confirmation but cannot edit fields, progress the wizard, submit, or cancel.