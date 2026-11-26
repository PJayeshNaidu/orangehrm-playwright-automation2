```markdown
# Online Provider Enrollment – Application Creation and Submission  
**Feature ID:** PS-01  
**Scope:** Online Provider Enrollment application creation and end‑to‑end submission, from Welcome/Start through Agreement/Submit.  
**Pages Covered:**  
- `/ProviderEnrollment/EnrollmentCreate` (Welcome & Registration / Application Creation)  
- `/ProviderEnrollment/General` (General Information – implied by context)  
- `/ProviderEnrollment/Specialities/`  
- `/ProviderEnrollment/EnrollmentServiceLocation/`  
- `/ProviderEnrollment/Addresses/`  
- `/ProviderEnrollment/CredentialInformation/`  
- `/ProviderEnrollment/ProviderTypeInformation/`  
- `/ProviderEnrollment/EFT/`  
- `/ProviderEnrollment/Disclosures/`  
- `/ProviderEnrollment/EnrollmentAttachment/`  
- `/ProviderEnrollment/Submit/` (Agreement / Submit – End)

---

## 1. Welcome & Application Creation (EnrollmentCreate)

### 1.1 Welcome Page Rendering & Actions

1. **Rule ID:** BR-ENR-001  
   **Description:** The Welcome page must render successfully before any enrollment actions can be taken.  
   **Validation Logic / Conditions:**  
   - On navigation to `/ProviderEnrollment/EnrollmentCreate`, the Welcome page layout must be displayed.  
   - The configured instructional/pre‑checklist HTML block must be present and visible.  
   - The page must show both **Start Enrollment** and **Generate Pre‑Checklist** actions.  
   **Impact on User Experience:**  
   - Users see a clear starting point and instructions, reducing confusion and ensuring they understand prerequisites before starting enrollment.

2. **Rule ID:** BR-ENR-002  
   **Description:** The Welcome page must provide a **Start** action to initiate enrollment application creation.  
   **Validation Logic / Conditions:**  
   - A clickable control labeled **“Start”** (or **Start Enrollment**) must be present.  
   - Clicking **Start** transitions the user from the Welcome page to the registration step on `/ProviderEnrollment/EnrollmentCreate`.  
   **Impact on User Experience:**  
   - Users have an explicit, discoverable action to begin the enrollment process.

3. **Rule ID:** BR-ENR-003  
   **Description:** The instructional/pre‑checklist HTML block must be configurable and displayed on the Welcome page.  
   **Validation Logic / Conditions:**  
   - The instructional block is rendered as HTML content.  
   - Content is present and not empty; it must be visible without additional user interaction.  
   **Impact on User Experience:**  
   - Users receive guidance and pre‑checklist information before starting, helping them gather required data and documents.

---

### 1.2 Registration Credentials & Provider Reference

4. **Rule ID:** BR-ENR-010  
   **Description:** Email address is required for enrollment registration and must be confirmed.  
   **Validation Logic / Conditions:**  
   - Field `EnrollmentCreateCredentials.EmailAddress` is required (cannot be blank).  
   - Field `EnrollmentCreateCredentials.EmailAddressConfirmation` is required.  
   - Email and confirmation must match exactly (case‑insensitive comparison may be applied).  
   - Email must conform to a valid email format (local@domain).  
   - On invalid or mismatched values, registration is blocked and an actionable error message is displayed (e.g., “Email addresses must match” or “Enter a valid email address”).  
   **Impact on User Experience:**  
   - Users must provide a valid, consistent email to proceed.  
   - Clear error messages guide users to correct typos or formatting issues.

5. **Rule ID:** BR-ENR-011  
   **Description:** Password is required for enrollment registration and must be confirmed.  
   **Validation Logic / Conditions:**  
   - Field `EnrollmentCreateCredentials.Password` is required.  
   - Field `EnrollmentCreateCredentials.PasswordConfirmation` is required.  
   - Password and confirmation must match exactly.  
   - Password must meet configured complexity requirements (e.g., minimum length, mix of letters, numbers, and/or symbols; implied by example `LbiaceaA1`).  
   - On invalid or mismatched values, registration is blocked and an actionable error message is displayed (e.g., “Passwords must match” or “Password does not meet complexity requirements”).  
   **Impact on User Experience:**  
   - Users must create a secure password and confirm it correctly.  
   - Immediate feedback helps users correct mismatches or weak passwords.

6. **Rule ID:** BR-ENR-012  
   **Description:** Provider Reference is required to associate the enrollment with the correct provider record.  
   **Validation Logic / Conditions:**  
   - Field `EnrollmentCreateCredentials.ProviderReference` is required.  
   - Value must correspond to a valid provider reference for the enrollment type (e.g., “PS-01 Individual Enrollment L180240”).  
   - If the reference is invalid or not found, registration is blocked and an actionable error message is displayed (e.g., “Provider reference not recognized. Verify and try again.”).  
   **Impact on User Experience:**  
   - Users must supply a valid reference to proceed, ensuring the application is tied to the correct provider.  
   - Clear messaging helps users correct incorrect or outdated references.

7. **Rule ID:** BR-ENR-013  
   **Description:** Registration actions must be idempotent on retry.  
   **Validation Logic / Conditions:**  
   - If the user clicks **Register** multiple times (e.g., due to network delay or error), the system must not create duplicate enrollment applications.  
   - Repeated submissions with the same registration data either:  
     - Return the same Application Tracking Number (ATN), or  
     - Are safely ignored without creating additional ATNs.  
   - Any transient errors must be surfaced with actionable messages and allow safe retry without side effects.  
   **Impact on User Experience:**  
   - Users can safely retry registration without risk of duplicate applications or inconsistent state.  
   - Reduces confusion and support issues caused by multiple ATNs for the same registration.

---

### 1.3 Application Tracking Number (ATN) & Post‑Registration Behavior

8. **Rule ID:** BR-ENR-020  
   **Description:** An Application Tracking Number (ATN) must be issued upon successful registration.  
   **Validation Logic / Conditions:**  
   - On successful validation of email, password, and provider reference, the system generates a unique ATN for the enrollment.  
   - Evidence of ATN issuance must be available on `/ProviderEnrollment/EnrollmentCreate`.  
   **Impact on User Experience:**  
   - Users receive a unique identifier for tracking their application, improving transparency and support interactions.

9. **Rule ID:** BR-ENR-021  
   **Description:** The ATN must be communicated to the user via a completion modal after registration.  
   **Validation Logic / Conditions:**  
   - After clicking **Register** and successful processing, a completion modal is displayed.  
   - The modal must show the ATN clearly and legibly.  
   - The modal must provide an **OK** action to acknowledge and proceed.  
   **Impact on User Experience:**  
   - Users immediately see and can record their ATN.  
   - The modal confirms successful registration and guides users to the next step.

10. **Rule ID:** BR-ENR-022  
    **Description:** After registration, the General Information page must open automatically.  
    **Validation Logic / Conditions:**  
    - On closing the completion modal (e.g., clicking **OK**), the system navigates to the General page for the newly created enrollment.  
    - Evidence must show that the General page opened after registration.  
    **Impact on User Experience:**  
    - Users are seamlessly transitioned into completing the application without needing to manually locate the next page.

11. **Rule ID:** BR-ENR-023  
    **Description:** Registration confirmation notifications may fail; such failures must be detectable and not block application creation.  
    **Validation Logic / Conditions:**  
    - If registration confirmation notification (e.g., email) is not sent successfully, the system records the failure.  
    - Notification failure must not prevent ATN issuance or access to the General page.  
    - An actionable message or status should be available to indicate notification issues (e.g., for support or user awareness).  
    **Impact on User Experience:**  
    - Users can proceed with the enrollment even if confirmation notifications fail.  
    - Reduces frustration by ensuring application creation is not dependent on external messaging systems.

---

## 2. General Information Page

*(General page is implied by context; rules derived from observed fields and navigation.)*

12. **Rule ID:** BR-GEN-001  
    **Description:** Provider type selection (e.g., Individual, Physician) must be captured and becomes locked after progressing to Specialties.  
    **Validation Logic / Conditions:**  
    - On the General page, the user selects provider type (e.g., clicking **Individual**, **Physician**).  
    - After saving General and moving to `/ProviderEnrollment/Specialities/`, provider type is locked/disabled and cannot be changed.  
    **Impact on User Experience:**  
    - Users must choose the correct provider type early; once they progress, they cannot alter it, preventing downstream data inconsistencies.

13. **Rule ID:** BR-GEN-002  
    **Description:** Core provider identity information is required on the General page.  
    **Validation Logic / Conditions:**  
    - Required fields include:  
      - `Provider.ProviderName.PersonName.Last`  
      - `Provider.ProviderName.PersonName.First`  
      - `Provider.IndividualProvider.BirthDate`  
      - `Provider.NationalProviderIdentifier` (NPI)  
      - `Provider.TaxIdentification.SSN`  
    - Birth date must be a valid date and represent a plausible age for a provider.  
    - NPI must conform to valid numeric format and length.  
    - SSN must conform to valid numeric format and length.  
    - Missing or invalid values block **Save and Continue**, with actionable error messages (e.g., “Enter a valid NPI”).  
    **Impact on User Experience:**  
    - Users must provide complete and valid identity information before continuing, ensuring accurate provider records.

14. **Rule ID:** BR-GEN-003  
    **Description:** Applicant contact information is required and must be valid.  
    **Validation Logic / Conditions:**  
    - Required fields include:  
      - `ApplicantContact.ContactName.Last`  
      - `ApplicantContact.ContactName.First`  
      - `ApplicantContact.Address.Line1`  
      - `ApplicantContact.Address.City`  
      - `ApplicantContact.Address.State` (e.g., selection of **District of Columbia**)  
      - `ApplicantContact.Address.PostalCode`  
      - `ApplicantContact.PhoneNumber.PhoneNumber`  
      - `ApplicantContact.EmailAddress`  
      - `ApplicantContact.EmailAddressConfirmation`  
    - Postal code must be valid for the selected state.  
    - Phone number must be non‑blank and conform to valid phone format.  
    - Email and confirmation must match and be valid format.  
    - Contact method selections (e.g., **Work**, **Email**) must be captured where required.  
    - Missing or invalid values block **Save and Continue**, with actionable error messages.  
    **Impact on User Experience:**  
    - Users must provide a reliable contact channel; errors are clearly indicated, helping them correct incomplete or invalid entries.

15. **Rule ID:** BR-GEN-004  
    **Description:** General page must support idempotent **Save and Continue** actions.  
    **Validation Logic / Conditions:**  
    - Clicking **Save and Continue** multiple times must not create duplicate records or inconsistent state.  
    - If the first click succeeds, subsequent clicks should either:  
      - Re‑save the same data safely, or  
      - Be ignored without error.  
    - Any validation errors must be shown consistently on each attempt.  
    **Impact on User Experience:**  
    - Users can safely click **Save and Continue** more than once (e.g., due to perceived lag) without adverse effects.

16. **Rule ID:** BR-GEN-005  
    **Description:** Successful **Save and Continue** from General must open the Specialties page.  
    **Validation Logic / Conditions:**  
    - On passing all validations, navigation proceeds to `/ProviderEnrollment/Specialities/`.  
    - Evidence must show that the Specialties page is displayed and that the left navigation indicates **General Information** as page 1 and **Specialties** as page 2.  
    **Impact on User Experience:**  
    - Users see a clear progression in the workflow and can confirm they have moved from General to Specialties.

---

## 3. Specialties Page

### 3.1 Page Structure & Navigation

17. **Rule ID:** BR-SPC-001  
    **Description:** Specialties page must display in the workflow after General and show appropriate navigation labels.  
    **Validation Logic / Conditions:**  
    - `/ProviderEnrollment/Specialities/` must render the Specialties section.  
    - Left navigation must show:  
      - Page 1: **General Information**  
      - Page 2: **Specialties**  
    **Impact on User Experience:**  
    - Users can see where they are in the workflow and navigate between General and Specialties as needed.

### 3.2 Primary Specialty & Effective Date

18. **Rule ID:** BR-SPC-010  
    **Description:** Primary specialty is mandatory before continuing from the Specialties page.  
    **Validation Logic / Conditions:**  
    - At least one specialty must be designated as **Primary**.  
    - If no primary specialty is selected, **Save and Continue** is blocked.  
    - An actionable error message is displayed (e.g., “Select a primary specialty before continuing.”).  
    **Impact on User Experience:**  
    - Users are forced to identify a primary specialty, ensuring downstream processes have a clear primary classification.

19. **Rule ID:** BR-SPC-011  
    **Description:** Specialty effective date must be on or before the requested effective date for the enrollment.  
    **Validation Logic / Conditions:**  
    - Each specialty record must have an effective date.  
    - Effective date must be validated against the requested effective date (e.g., 11/12/2026).  
    - If a specialty effective date is after the requested effective date, an error message is shown (captured as “effective‑date validation message”).  
    - **Save and Continue** is blocked until effective dates comply.  
    **Impact on User Experience:**  
    - Users receive clear feedback when effective dates are out of range and must adjust them to align with the requested effective date.

20. **Rule ID:** BR-SPC-012  
    **Description:** Saved specialty records must reflect the requested effective date when used as the specialty effective date.  
    **Validation Logic / Conditions:**  
    - For saved specialty records, the effective date must match the requested effective date used (e.g., 11/12/2026) when that is the chosen date.  
    - Evidence must show that the saved primary and additional specialties use the requested effective date as configured.  
    **Impact on User Experience:**  
    - Users can rely on the system to persist the effective date they selected, ensuring consistency between what they entered and what is stored.

### 3.3 Duplicate Specialty & Taxonomy Handling

21. **Rule ID:** BR-SPC-020  
    **Description:** Duplicate specialty entries are not allowed and must be rejected.  
    **Validation Logic / Conditions:**  
    - If more than one Specialty card exists with identical specialty information (duplicate specialty scenario), the system must detect and reject duplicates.  
    - Evidence of multiple Specialty cards (e.g., first and second card) indicates the scenario; the system must enforce uniqueness.  
    - On detection, an actionable error message is displayed and duplicates must be removed or corrected before continuing.  
    **Impact on User Experience:**  
    - Users are prevented from saving redundant specialty records, reducing confusion and ensuring clean data.

22. **Rule ID:** BR-SPC-021  
    **Description:** Duplicate additional taxonomy rows are not allowed and must be rejected.  
    **Validation Logic / Conditions:**  
    - Additional taxonomy rows (e.g., row 0, row 1) must be unique per specialty.  
    - If duplicate additional taxonomy rows exist, the system must flag them and block **Save and Continue**.  
    - After cleanup, only one valid additional taxonomy row should remain.  
    **Impact on User Experience:**  
    - Users receive clear guidance to remove duplicate taxonomy entries, ensuring accurate coding of specialties.

23. **Rule ID:** BR-SPC-022  
    **Description:** Primary and additional specialties must persist correctly with associated taxonomy codes.  
    **Validation Logic / Conditions:**  
    - Saved primary specialty must show its primary taxonomy.  
    - Saved additional specialty records must show their associated taxonomy.  
    - Evidence must confirm that these values are stored and displayed correctly after save.  
    **Impact on User Experience:**  
    - Users can verify that their specialty and taxonomy selections have been correctly captured, increasing confidence in the application’s accuracy.

---

## 4. Service Location & Address Copy Rules

### 4.1 Service Location Creation

24. **Rule ID:** BR-SVC-001  
    **Description:** At least one Service Location must be created with a validated/suggested address and set as Primary.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/EnrollmentServiceLocation/`, the user must create a Service Location.  
    - Address must be validated (e.g., via address suggestion/verification) and the validated/suggested address selected.  
    - One Service Location must be marked as **Primary**.  
    - Evidence must show the created Service Location with primary designation.  
    **Impact on User Experience:**  
    - Users are guided to use standardized addresses and designate a primary location, improving accuracy and downstream processing.

### 4.2 Address Copy Behavior (Pay To, Mail To, Remit To, DBA, Medical Records)

25. **Rule ID:** BR-ADDR-010  
    **Description:** Pay To address can be copied from the primary Service Location and becomes read‑only when “Same as Service Location” is selected.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Addresses/`, when **Same as Service Location** is checked for Pay To:  
      - Pay To address line is populated with the Service Location address.  
      - Pay To address fields are disabled/read‑only.  
    - Evidence must show copied Pay To address and disabled fields.  
    **Impact on User Experience:**  
    - Users save time and avoid data entry errors by copying the Service Location address; they cannot accidentally alter the copied address.

26. **Rule ID:** BR-ADDR-011  
    **Description:** Mail To address can be copied from the primary Service Location and becomes read‑only when “Same as Service Location” is selected.  
    **Validation Logic / Conditions:**  
    - When **Same as = Service Location** is selected for Mail To:  
      - Mail To address line is populated with the Service Location address.  
      - Mail To address fields are disabled/read‑only.  
    **Impact on User Experience:**  
    - Users can quickly align mailing address with the Service Location and are prevented from editing copied values inadvertently.

27. **Rule ID:** BR-ADDR-012  
    **Description:** Remit To address can be copied from the primary Service Location and becomes read‑only when “Same as Service Location” is selected.  
    **Validation Logic / Conditions:**  
    - When **Same as = Service Location** is selected for Remit To:  
      - Remit To address line is populated with the Service Location address.  
      - Remit To address fields are disabled/read‑only.  
    **Impact on User Experience:**  
    - Users can maintain consistent remittance address information with minimal effort and reduced risk of errors.

28. **Rule ID:** BR-ADDR-013  
    **Description:** Doing Business As (DBA) address can be captured using “Same as Service Location” copy selection.  
    **Validation Logic / Conditions:**  
    - When **Same as = Service Location** is selected for DBA:  
      - DBA address line is populated with the Service Location address.  
      - Fields may be disabled/read‑only when copied (consistent with other address copy behaviors).  
    **Impact on User Experience:**  
    - Users can quickly align DBA address with the Service Location, ensuring consistency.

29. **Rule ID:** BR-ADDR-014  
    **Description:** Medical Records Request address can be captured using “Same as Service Location” copy selection.  
    **Validation Logic / Conditions:**  
    - When **Same as = Service Location** is selected for Medical Records Request:  
      - Address line is populated with the Service Location address.  
      - Fields may be disabled/read‑only when copied.  
    **Impact on User Experience:**  
    - Users can easily configure where medical records requests should be sent, leveraging the Service Location address.

---

## 5. Credential Information & Conditional Pages

30. **Rule ID:** BR-CRED-001  
    **Description:** Conditional pages (Capacity, Organization, Associations) must appear in the workflow navigation when applicable.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/CredentialInformation/`, the workflow navigation must show:  
      - **Capacity**  
      - **Organization**  
      - **Associations**  
    - These pages are conditional based on enrollment type and configuration.  
    **Impact on User Experience:**  
    - Users see only relevant steps for their enrollment type, reducing clutter and guiding them through necessary credential information.

31. **Rule ID:** BR-CRED-002  
    **Description:** The workflow must advance past conditional pages to the Credentials page after completing them.  
    **Validation Logic / Conditions:**  
    - After completing Capacity, Organization, and Associations (as applicable), the next page must be **Credentials**.  
    - Evidence must show that the flow advanced to Credentials.  
    **Impact on User Experience:**  
    - Users experience a logical progression through credential‑related steps, with clear indication of current page.

32. **Rule ID:** BR-CRED-003  
    **Description:** The current page and ATN must be visible within the credential information workflow.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/CredentialInformation/`, the interface must display:  
      - The current step/page in the sequence.  
      - The ATN/tracking number for the enrollment.  
    **Impact on User Experience:**  
    - Users can confirm which step they are on and reference their ATN during credential entry, aiding support and tracking.

---

## 6. Provider Type Information & CLIA

33. **Rule ID:** BR-PTI-001  
    **Description:** CLIA certification record must be present before continuing from Provider Type Information when required.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/ProviderTypeInformation/`, if CLIA certification is required for the provider type:  
      - At least one CLIA certification record must be present.  
      - **Save and Continue** is blocked if no CLIA record exists.  
      - An actionable error message must instruct the user to add CLIA certification.  
    **Impact on User Experience:**  
    - Users are required to provide CLIA information when applicable, ensuring regulatory compliance.

---

## 7. EFT & Print Preview Steps

34. **Rule ID:** BR-EFT-001  
    **Description:** EFT panel must be present on the EFT page and reflect the current selection (e.g., “No”).  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/EFT/`, an EFT panel must be displayed.  
    - Current selection (e.g., **No**) must be visible and editable as allowed.  
    - Evidence must show the current step/page for EFT.  
    **Impact on User Experience:**  
    - Users can clearly see and set their EFT preference, with visibility into the current step.

35. **Rule ID:** BR-EFT-002  
    **Description:** After completing prior steps, specific steps must be available in Print Preview, including Credentials, Provider Type, and Other.  
    **Validation Logic / Conditions:**  
    - After completing Step 9 work (as defined by the workflow), Print Preview must show:  
      - **Credentials** step selected/available.  
      - **Provider Type** step selected/available.  
      - **Other** step selected/available.  
    **Impact on User Experience:**  
    - Users can review their application content by step, ensuring all relevant sections are included before submission.

---

## 8. Disclosures

### 8.1 Required Disclosure Forms & Blocking Behavior

36. **Rule ID:** BR-DISC-001  
    **Description:** Save and Continue must be blocked when required disclosure forms are not completed.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Disclosures/`, the system identifies a set of required disclosure forms for the enrollment type.  
    - If any required form is incomplete, **Save and Continue** is blocked.  
    - Evidence must show blocking behavior and associated error messages (e.g., “Complete all required disclosure forms before continuing.”).  
    **Impact on User Experience:**  
    - Users cannot proceed until all required disclosures are completed, ensuring compliance and completeness.

37. **Rule ID:** BR-DISC-002  
    **Description:** The disclosure form set presented must be appropriate for the enrollment type and show form name and current status.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Disclosures/`, the system displays a list of disclosure forms with:  
      - Form name.  
      - Current status (e.g., Not Started, In Progress, Completed).  
    - Evidence must show the form set and statuses.  
    **Impact on User Experience:**  
    - Users can see which forms are required and track completion status, helping them manage their progress.

### 8.2 Specific Disclosure Completion Requirements

38. **Rule ID:** BR-DISC-010  
    **Description:** Provider Self Disclosure form must be completed before submission.  
    **Validation Logic / Conditions:**  
    - The **Provider Self Disclosure** form must reach a Completed status.  
    - If incomplete, **Save and Continue** from Disclosures is blocked.  
    **Impact on User Experience:**  
    - Users are required to disclose provider‑related information, ensuring transparency.

39. **Rule ID:** BR-DISC-011  
    **Description:** Sub‑Contractor Disclosure form must be completed before submission when applicable.  
    **Validation Logic / Conditions:**  
    - The **Sub‑Contractor Disclosure** form must be completed for enrollment types requiring it.  
    - Incomplete status blocks **Save and Continue**.  
    **Impact on User Experience:**  
    - Users must provide information about subcontractors, supporting regulatory and contractual requirements.

40. **Rule ID:** BR-DISC-012  
    **Description:** Ownership and Control Interest disclosure must be completed.  
    **Validation Logic / Conditions:**  
    - The **Ownership and Control Interest** form must be completed.  
    - Incomplete status blocks **Save and Continue**.  
    **Impact on User Experience:**  
    - Users must disclose ownership and control interests, ensuring compliance with ownership transparency requirements.

41. **Rule ID:** BR-DISC-013  
    **Description:** Managing Employees disclosure must be completed.  
    **Validation Logic / Conditions:**  
    - The **Managing Employees** form must be completed.  
    - Incomplete status blocks **Save and Continue**.  
    **Impact on User Experience:**  
    - Users must provide information about managing employees, supporting oversight and compliance.

42. **Rule ID:** BR-DISC-014  
    **Description:** Business Transaction disclosure must be completed.  
    **Validation Logic / Conditions:**  
    - The **Business Transaction** form must be completed.  
    - Incomplete status blocks **Save and Continue**.  
    **Impact on User Experience:**  
    - Users must disclose relevant business transactions, ensuring full disclosure for review.

---

## 9. Attachments

43. **Rule ID:** BR-ATT-001  
    **Description:** Required attachments must be provided before continuing from the Enrollment Attachment page.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/EnrollmentAttachment/`, the system identifies required attachments for the enrollment type.  
    - All required attachments must be uploaded and meet criteria (e.g., file type, size).  
    - If any required attachment is missing, **Save and Continue** is blocked.  
    - Evidence must show that required attachment conditions are met.  
    **Impact on User Experience:**  
    - Users must supply all necessary documentation; clear blocking behavior ensures no required attachments are omitted.

---

## 10. Agreement & Submit (End of Workflow)

### 10.1 Workflow Completion & TOC Behavior

44. **Rule ID:** BR-SUB-001  
    **Description:** MCO Consent must be presented in the enrollment terms and conditions (TOC) for this application.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Submit/`, the TOC must include **MCO Consent** for applicable enrollment types.  
    - Evidence must show that MCO Consent was presented.  
    **Impact on User Experience:**  
    - Users are explicitly informed of MCO‑related consent terms before agreeing and submitting.

45. **Rule ID:** BR-SUB-002  
    **Description:** At the end of the workflow, no Fees/Additional Information step should appear in the TOC when not applicable.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Submit/`, the TOC must reflect that the user is at the final Agreement/Submit step.  
    - No **Fees/Additional Information** step should appear if not configured for this enrollment type.  
    **Impact on User Experience:**  
    - Users have clarity that they are at the final step and are not expecting additional fee or information pages.

46. **Rule ID:** BR-SUB-003  
    **Description:** Current page must be Agreement/Submit after completing prior steps, including MCO Consent.  
    **Validation Logic / Conditions:**  
    - After completing all prior workflow steps (General, Specialties, Service Location, Addresses, Credential Information, Provider Type, EFT, Disclosures, Attachments, MCO Consent), the current page must be **Agreement/Submit**.  
    - Evidence must show that the user is on `/ProviderEnrollment/Submit/`.  
    **Impact on User Experience:**  
    - Users can confirm they have completed all required steps and are ready to submit the application.

### 10.2 Verification Code & Submission Blocking

47. **Rule ID:** BR-SUB-010  
    **Description:** Submission flow must be blocked when verification‑code generation fails.  
    **Validation Logic / Conditions:**  
    - During submission on `/ProviderEnrollment/Submit/`, a verification code must be generated (e.g., for identity or submission confirmation).  
    - If verification‑code generation fails, the system must:  
      - Prevent final submission.  
      - Display an actionable error message indicating the failure and possible next steps (e.g., retry or contact support).  
    **Impact on User Experience:**  
    - Users are prevented from submitting without a valid verification code, ensuring integrity of the submission process and clear guidance when issues occur.

### 10.3 Identity & Service Location Summary on Agreement/Submit

48. **Rule ID:** BR-SUB-020  
    **Description:** Identity block must be populated on the Agreement/Submit page.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Submit/`, the identity block must display key identity information for the provider (e.g., name, NPI, SSN as appropriate).  
    - Data must reflect the information entered earlier in the workflow.  
    **Impact on User Experience:**  
    - Users can review and confirm their identity information before agreeing and submitting, reducing errors.

49. **Rule ID:** BR-SUB-021  
    **Description:** Service location block must be populated on the Agreement/Submit page.  
    **Validation Logic / Conditions:**  
    - On `/ProviderEnrollment/Submit/`, the service location block must display the primary Service Location details.  
    - Data must match the validated/suggested address selected earlier.  
    **Impact on User Experience:**  
    - Users can verify that the correct service location is associated with the application before final submission.

---

## 11. Global Input Validation & Idempotency

50. **Rule ID:** BR-GLOB-001  
    **Description:** All user inputs across the enrollment workflow must be validated.  
    **Validation Logic / Conditions:**  
    - Each page must enforce field‑level validation for required fields, formats, ranges, and business constraints (e.g., email format, date validity, uniqueness of specialties).  
    - Validation must occur before data is persisted or the user is allowed to proceed to the next step.  
    **Impact on User Experience:**  
    - Users receive immediate feedback on invalid inputs, improving data quality and reducing downstream corrections.

51. **Rule ID:** BR-GLOB-002  
    **Description:** Invalid inputs must trigger actionable error messages.  
    **Validation Logic / Conditions:**  
    - When validation fails, error messages must:  
      - Clearly identify the field(s) in error.  
      - Explain the issue (e.g., “Effective date cannot be after the requested effective date”).  
      - Provide guidance on how to correct the input.  
    - Errors must be visible near the relevant fields or in a summary that is easy to understand.  
    **Impact on User Experience:**  
    - Users can quickly understand and correct issues, reducing frustration and time to complete the application.

52. **Rule ID:** BR-GLOB-003  
    **Description:** All critical actions in the enrollment workflow must be idempotent on retry.  
    **Validation Logic / Conditions:**  
    - Actions such as **Register**, **Save**, and **Save and Continue** must be safe to retry without creating duplicate records or inconsistent states.  
    - The system must detect repeated submissions of the same data and either:  
      - Return the existing result (e.g., same ATN), or  
      - Perform a harmless re‑save without duplication.  
    - Transient errors must be surfaced with actionable messages and allow safe retry.  
    **Impact on User Experience:**  
    - Users can safely retry actions when experiencing connectivity or system issues, without worrying about duplicate applications or corrupted data.

---
```