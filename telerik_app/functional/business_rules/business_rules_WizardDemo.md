# WizardDemo Registration Business Rules  
_Telerik Wizard Demo – Account Details, Personal Information, User Preferences, Registration Confirmation_  

---

## 1. Wizard Navigation & Step Progression Rules

### 1.1 Step Sequence Enforcement

1. **Rule ID:** WD-NAV-001  
   **Description:** The registration wizard must be completed in a fixed sequence of steps.  
   - **Validation Logic / Conditions:**  
     - User must start at the initial wizard step (Account/Personal Details entry).  
     - User can only proceed to the next step by clicking the “Next” button on the current step.  
     - The “Done” button is only available on the final step (e.g., Payment/User Preferences/Confirmation).  
   - **Impact on User Experience:**  
     - Ensures a guided, linear registration flow.  
     - Prevents users from skipping required information and reduces confusion about what to do next.

2. **Rule ID:** WD-NAV-002  
   **Description:** Navigation to the next step is blocked if current step validation fails.  
   - **Validation Logic / Conditions:**  
     - On “Next” click, all required fields on the current step must pass validation.  
     - If any field is invalid or missing, the wizard remains on the current step and displays error messages.  
   - **Impact on User Experience:**  
     - Users receive immediate feedback and can correct issues before moving forward.  
     - Reduces incomplete or invalid registrations.

3. **Rule ID:** WD-NAV-003  
   **Description:** Final submission is triggered only via the “Done” button on the last step.  
   - **Validation Logic / Conditions:**  
     - Clicking “Done” initiates validation of all fields on the final step (and any step-specific validations that must be rechecked).  
     - If validation passes, the wizard form is submitted.  
     - If validation fails, submission is blocked and errors are shown.  
   - **Impact on User Experience:**  
     - Provides a clear completion action.  
     - Prevents accidental or premature submission.

4. **Rule ID:** WD-NAV-004  
   **Description:** Post-submission confirmation requires explicit user acknowledgment.  
   - **Validation Logic / Conditions:**  
     - After successful form submission, a confirmation dialog or message is displayed.  
     - User must click “OK” to acknowledge completion and close the confirmation.  
   - **Impact on User Experience:**  
     - Confirms that registration has been successfully completed.  
     - Provides a clear end to the wizard process.

---

## 2. Personal Details (Account/Personal Information) Rules

### 2.1 Full Name

5. **Rule ID:** WD-PERS-001  
   **Description:** Full Name is required and must be entered as non-empty text.  
   - **Validation Logic / Conditions:**  
     - Field: `PersonalDetails.FullName`  
     - Required: Yes  
     - Must contain at least one non-whitespace character.  
     - May be limited to alphabetic characters plus standard name punctuation (e.g., spaces, hyphen, apostrophe) depending on implementation.  
   - **Impact on User Experience:**  
     - Users must provide a name to proceed.  
     - Missing or invalid name shows an error message near the field, guiding users to correct it.

### 2.2 Country Selection

6. **Rule ID:** WD-PERS-002  
   **Description:** Country must be selected from the provided list.  
   - **Validation Logic / Conditions:**  
     - Field: `PersonalDetails.Country`  
     - Required: Yes  
     - User input (e.g., “ger”) must resolve to a valid country option (e.g., “Germany”) from the wizard’s country list.  
     - The final value must be a recognized country entry; free-form text that does not match a list item is invalid.  
   - **Impact on User Experience:**  
     - Ensures standardized country data.  
     - If the typed value does not match a valid option, an error message prompts the user to select a valid country.

### 2.3 Gender Selection

7. **Rule ID:** WD-PERS-003  
   **Description:** Gender must be selected from the available radio options.  
   - **Validation Logic / Conditions:**  
     - Field: `PersonalDetails.Gender` (radio group)  
     - Required: Yes  
     - User must choose one of the provided options (e.g., “Female”, “Male”, or other configured choices).  
     - No default selection is assumed unless explicitly configured; absence of selection is invalid.  
   - **Impact on User Experience:**  
     - Users are prompted to choose a gender before proceeding.  
     - If no option is selected, an error message appears and the wizard does not advance.

### 2.4 About / Description

8. **Rule ID:** WD-PERS-004  
   **Description:** About/Description field must contain valid text within allowed limits.  
   - **Validation Logic / Conditions:**  
     - Field: `PersonalDetails.About`  
     - Required: Yes (for this scenario, user entered “test”)  
     - Must contain at least one non-whitespace character.  
     - May be subject to a maximum character length (e.g., 500 or 1000 characters) to prevent excessively long input.  
   - **Impact on User Experience:**  
     - Encourages users to provide a brief description.  
     - If empty or exceeding length limits, an error message indicates what needs to be corrected.

---

## 3. Payment Details / User Preferences Rules

### 3.1 Payment Type Selection

9. **Rule ID:** WD-PAY-001  
   **Description:** Payment Type must be selected from the available radio options.  
   - **Validation Logic / Conditions:**  
     - Field: `PaymentDetails.PaymentType` (radio group)  
     - Required: Yes  
     - User must choose one of the configured payment types (e.g., “Visa”).  
     - No selection is invalid and blocks progression or submission.  
   - **Impact on User Experience:**  
     - Users clearly see available payment options.  
     - Missing selection triggers an error message and prevents completion.

### 3.2 Card Number

10. **Rule ID:** WD-PAY-002  
    **Description:** Card Number must be a valid payment card number in the expected format.  
    - **Validation Logic / Conditions:**  
      - Field: `PaymentDetails.CardNumber`  
      - Required: Yes  
      - Must contain only digits (with optional formatting characters such as spaces or hyphens).  
      - Must meet length constraints for card numbers (e.g., 13–19 digits after stripping formatting).  
      - May be validated using a standard card checksum algorithm (e.g., Luhn) depending on implementation.  
    - **Impact on User Experience:**  
      - Users are guided to enter a properly formatted card number.  
      - Invalid length or characters result in an error message explaining the expected format (e.g., “Enter a valid card number”).

### 3.3 CSV / Security Code

11. **Rule ID:** WD-PAY-003  
    **Description:** CSV (security code) must be a valid numeric code of the expected length.  
    - **Validation Logic / Conditions:**  
      - Field: `PaymentDetails.CSVNumber`  
      - Required: Yes  
      - Must contain only digits.  
      - Must meet length constraints (typically 3 or 4 digits, depending on card type).  
    - **Impact on User Experience:**  
      - Users are prompted to enter a numeric security code.  
      - Non-numeric or incorrect length values trigger an error message indicating the required format.

### 3.4 Expiration Date

12. **Rule ID:** WD-PAY-004  
    **Description:** Expiration Date must be a valid future date in the expected format.  
    - **Validation Logic / Conditions:**  
      - Field: `PaymentDetails.ExpirationDate`  
      - Required: Yes  
      - Must follow the configured date format (e.g., `MM/YYYY` or `month/YYYY`).  
      - Must represent a valid calendar month and year.  
      - Must be greater than or equal to the current month/year (card cannot be expired).  
    - **Impact on User Experience:**  
      - Users are guided to enter a recognizable expiration date.  
      - Invalid format or past date results in an error message explaining the correct format and requirement for a future date.

### 3.5 Cardholder Name

13. **Rule ID:** WD-PAY-005  
    **Description:** Cardholder Name must be provided and must be valid text.  
    - **Validation Logic / Conditions:**  
      - Field: `PaymentDetails.CardHolderName`  
      - Required: Yes  
      - Must contain at least one non-whitespace character.  
      - May be limited to alphabetic characters plus standard name punctuation (spaces, hyphens, apostrophes).  
    - **Impact on User Experience:**  
      - Users must enter the name as it appears on the card.  
      - Empty or invalid input triggers an error message near the field.

---

## 4. Validation & Error Messaging Rules

### 4.1 General Input Validation

14. **Rule ID:** WD-VAL-001  
    **Description:** All user inputs across wizard steps must be validated before progression or submission.  
    - **Validation Logic / Conditions:**  
      - On each “Next” click, validate all required fields on the current step.  
      - On “Done” click, validate all required fields on the final step and any cross-field dependencies.  
      - Validation includes: required checks, type checks (text, numeric, date), format checks, and any business constraints (e.g., future date).  
    - **Impact on User Experience:**  
      - Ensures data integrity and reduces errors downstream.  
      - Users receive immediate feedback on invalid entries.

15. **Rule ID:** WD-VAL-002  
    **Description:** Invalid inputs must trigger actionable error messages.  
    - **Validation Logic / Conditions:**  
      - When a field fails validation, an error message is displayed adjacent to the field or in a clearly visible area.  
      - Error messages must:  
        - Indicate which field is invalid.  
        - Explain why it is invalid (e.g., “This field is required”, “Enter a valid card number”).  
        - Provide guidance on how to correct the input (e.g., “Use MM/YYYY format”).  
    - **Impact on User Experience:**  
      - Users understand exactly what is wrong and how to fix it.  
      - Reduces frustration and repeated errors.

16. **Rule ID:** WD-VAL-003  
    **Description:** Error messages must be cleared or updated when the user corrects the input.  
    - **Validation Logic / Conditions:**  
      - When a previously invalid field is corrected and passes validation, its error message is removed.  
      - If the field remains invalid, the error message persists or updates to reflect the current issue.  
    - **Impact on User Experience:**  
      - Provides real-time feedback and a sense of progress.  
      - Prevents stale or misleading error messages.

### 4.2 Required Fields Enforcement

17. **Rule ID:** WD-VAL-004  
    **Description:** Required fields must not be left blank.  
    - **Validation Logic / Conditions:**  
      - Fields marked as required (e.g., Full Name, Country, Gender, About, Payment Type, Card Number, CSV, Expiration Date, Cardholder Name) must contain valid values before the user can proceed or submit.  
      - Whitespace-only input is treated as blank and invalid.  
    - **Impact on User Experience:**  
      - Users are compelled to provide all essential information.  
      - Missing required data is clearly indicated, preventing incomplete registrations.

---

## 5. Confirmation & Completion Rules

18. **Rule ID:** WD-CONF-001  
    **Description:** Successful registration must result in a confirmation display.  
    - **Validation Logic / Conditions:**  
      - After all validations pass and the wizard form is submitted via “Done”, a confirmation message or dialog is shown indicating successful completion.  
      - The confirmation must reflect that the registration wizard has been completed.  
    - **Impact on User Experience:**  
      - Users receive clear assurance that their registration is complete.  
      - Reduces uncertainty about whether the process succeeded.

19. **Rule ID:** WD-CONF-002  
    **Description:** Confirmation must be explicitly acknowledged by the user.  
    - **Validation Logic / Conditions:**  
      - User must click the “OK” button on the confirmation dialog or message to close it.  
      - No further action is taken until the user acknowledges the confirmation.  
    - **Impact on User Experience:**  
      - Ensures users see and acknowledge the outcome of their registration.  
      - Provides a clear end-state and transition back to the demo or next activity.

---

## 6. User Experience & Consistency Rules

20. **Rule ID:** WD-UX-001  
    **Description:** Wizard steps must clearly indicate current progress and next actions.  
    - **Validation Logic / Conditions:**  
      - Each step displays its title (e.g., Personal Details, Payment Details/User Preferences, Confirmation).  
      - Navigation buttons (“Next”, “Done”) are clearly labeled and enabled/disabled based on validation state.  
    - **Impact on User Experience:**  
      - Users understand where they are in the process and what to do next.  
      - Reduces confusion and improves usability.

21. **Rule ID:** WD-UX-002  
    **Description:** Input fields must use intuitive labels and formats aligned with their validation rules.  
    - **Validation Logic / Conditions:**  
      - Labels and placeholders must reflect required formats (e.g., date format for Expiration Date).  
      - Any constraints (e.g., numeric-only for CSV) should be implied by the field’s presentation and reinforced by error messages.  
    - **Impact on User Experience:**  
      - Users can infer correct input formats without trial and error.  
      - Minimizes validation failures and speeds completion.

---

## 7. Scope & Feature Boundaries

22. **Rule ID:** WD-SCOPE-001  
    **Description:** Rules apply only to the WizardDemo registration flow on the wizard page.  
    - **Validation Logic / Conditions:**  
      - All rules in this document govern the behavior of the wizard where the user:  
        - Navigates to the Telerik Wizard demo.  
        - Fills account/personal details.  
        - Proceeds through personal information and user preferences/payment details.  
        - Completes registration via the confirmation step.  
      - Unrelated features (e.g., financial transfers or other demos) are explicitly excluded.  
    - **Impact on User Experience:**  
      - Ensures consistent behavior within the registration wizard.  
      - Avoids confusion with other features or flows outside this demo.