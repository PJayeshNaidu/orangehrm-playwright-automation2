# Online Provider Enrollment – Application Creation and Submission  
**Business Rules Document (Feature: PS-01)**  

---

## 1. Welcome / Start Enrollment Page (`/ProviderEnrollment/EnrollmentCreate`)

### 1. Welcome Page Rendering and Actions

1. **Rule ID:** BR-ENR-001  
   **Description:** Welcome page must render before any enrollment actions are available.  
   **Validation / Conditions:**  
   - When navigating to `/ProviderEnrollment/EnrollmentCreate`, the system must display the Welcome page.  
   - The page must load without blocking errors.  
   **Impact on User Experience:**  
   - Users always see a clear starting point for enrollment.  
   - Prevents users from attempting enrollment actions on a partially loaded or incorrect page.

2. **Rule ID:** BR-ENR-002  
   **Description:** Welcome page must display a Start Enrollment action labeled “Start”.  
   **Validation / Conditions:**  
   - A visible, enabled control labeled “Start” must be present.  
   - The control must be clearly identifiable as the primary action to begin enrollment.  
   **Impact on User Experience:**  
   - Users can easily initiate a new enrollment without confusion.  
   - Reduces risk of users abandoning the process due to unclear entry point.

3. **Rule ID:** BR-ENR-003  
   **Description:** Welcome page must display a “Generate Pre-Checklist” action when configured.  
   **Validation / Conditions:**  
   - If a pre-checklist feature is configured for the enrollment type, a visible, enabled “Generate Pre-Checklist” action must be present.  
   - If not configured, the action may be hidden but must not block Start Enrollment.  
   **Impact on User Experience:**  
   - Users can optionally generate a pre-checklist to prepare required information.  
   - Supports better first-time completion rates by setting expectations.

4. **Rule ID:** BR-ENR-004  
   **Description:** Welcome page must display the configured instructional/pre-checklist HTML block.  
   **Validation / Conditions:**  
   - A content block containing instructional HTML must be rendered on the Welcome page.  
   - Content must be readable and not obscured by other UI elements.  
   **Impact on User Experience:**  
   - Users receive guidance and pre-checklist information before starting.  
   - Reduces errors and incomplete submissions by clarifying requirements upfront.

---

## 2. Enrollment Account Creation (Credentials & Registration)

### 2.1 Credentials Entry

5. **Rule ID:** BR-ENR-010  
   **Description:** Email Address is required to create an enrollment account.  
   **Validation / Conditions:**  
   - Field: `EnrollmentCreateCredentials.EmailAddress`  
   - Must not be blank.  
   - Must be in valid email format (e.g., `local@domain.tld`).  
   - Must not contain spaces or invalid characters.  
   **Impact on User Experience:**  
   - Users are prompted to correct missing or invalid email with a clear, actionable error message.  
   - Ensures contactability and identity linkage for the enrollment.

6. **Rule ID:** BR-ENR-011  
   **Description:** Email Address Confirmation must match Email Address.  
   **Validation / Conditions:**  
   - Field: `EnrollmentCreateCredentials.EmailAddressConfirmation`  
   - Must not be blank.  
   - Must equal `EnrollmentCreateCredentials.EmailAddress`.  
   - If mismatch, registration is blocked.  
   **Impact on User Experience:**  
   - Users receive a specific error indicating that the email and confirmation do not match.  
   - Reduces risk of typos that would prevent receiving notifications.

7. **Rule ID:** BR-ENR-012  
   **Description:** Password is required and must meet configured complexity.  
   **Validation / Conditions:**  
   - Field: `EnrollmentCreateCredentials.Password`  
   - Must not be blank.  
   - Must meet configured password policy (e.g., minimum length, mix of character types) as implied by the example `LbiaceaA1`.  
   - Must not be identical to the email address.  
   **Impact on User Experience:**  
   - Users are blocked from proceeding with weak or missing passwords and see clear guidance on password requirements.  
   - Improves security of enrollment accounts.

8. **Rule ID:** BR-ENR-013  
   **Description:** Password Confirmation must match Password.  
   **Validation / Conditions:**  
   - Field: `EnrollmentCreateCredentials.PasswordConfirmation`  
   - Must not be blank.  
   - Must equal `EnrollmentCreateCredentials.Password`.  
   - If mismatch, registration is blocked.  
   **Impact on User Experience:**  
   - Users receive a targeted error indicating passwords do not match.  
   - Reduces lockouts and support calls due to unintended password values.

9. **Rule ID:** BR-ENR-014  
   **Description:** Provider Reference is required to associate the enrollment with the correct provider record or request.  
   **Validation / Conditions:**  
   - Field: `EnrollmentCreateCredentials.ProviderReference`  
   - Must not be blank.  
   - Must conform to the expected format for the enrollment type (e.g., “PS-01 Individual Enrollment L180240”).  
   - Must correspond to a valid, active reference for which enrollment is allowed.  
   **Impact on User Experience:**  
   - Users are prevented from creating an enrollment without a valid reference and see an error indicating the reference is missing or invalid.  
   - Ensures the application is correctly tied to the intended provider context.

### 2.2 Registration Submission and Idempotency

10. **Rule ID:** BR-ENR-015  
    **Description:** Register action must validate all credential fields before creating an enrollment.  
    **Validation / Conditions:**  
    - On clicking “Register”, the system must validate:  
      - Email, Email Confirmation (BR-ENR-010, BR-ENR-011)  
      - Password, Password Confirmation (BR-ENR-012, BR-ENR-013)  
      - Provider Reference (BR-ENR-014)  
    - If any validation fails, registration is not processed and errors are displayed.  
    **Impact on User Experience:**  
    - Users receive immediate, field-specific error messages and can correct inputs without losing entered data.  
    - Prevents creation of incomplete or invalid enrollment accounts.

11. **Rule ID:** BR-ENR-016  
    **Description:** Registration must be idempotent on retry.  
    **Validation / Conditions:**  
    - If the user resubmits the same registration data (e.g., due to network issues or page refresh), the system must not create duplicate enrollment records.  
    - The same Application Tracking Number (ATN) must be reused for the same registration attempt when appropriate.  
    - Any transient failures (e.g., notification sending) must not cause duplicate accounts on retry.  
    **Impact on User Experience:**  
    - Users can safely click “Register” again if they are unsure whether the first attempt succeeded, without creating duplicate applications.  
    - Reduces confusion and cleanup work caused by multiple ATNs for the same provider.

12. **Rule ID:** BR-ENR-017  
    **Description:** Successful registration must issue an Application Tracking Number (ATN).  
    **Validation / Conditions:**  
    - Upon successful validation and registration, the system must generate a unique ATN for the enrollment.  
    - ATN must be associated with the created enrollment record.  
    **Impact on User Experience:**  
    - Users receive a clear reference number for tracking and support.  
    - ATN is visible in subsequent pages and confirmation modals, reinforcing continuity.

13. **Rule ID:** BR-ENR-018  
    **Description:** ATN must be communicated to the user in a completion modal after registration.  
    **Validation / Conditions:**  
    - After successful registration, a completion modal must display:  
      - The ATN.  
      - Confirmation that registration is complete.  
    - The modal must include an “OK” action to proceed.  
    **Impact on User Experience:**  
    - Users can capture or note the ATN immediately.  
    - Provides clear confirmation that the registration step is complete.

14. **Rule ID:** BR-ENR-019  
    **Description:** Registration confirmation notification failures must not block enrollment creation.  
    **Validation / Conditions:**  
    - If the system fails to send a registration confirmation notification (e.g., email), the enrollment and ATN creation must still succeed.  
    - The system must record that the notification was not sent successfully.  
    **Impact on User Experience:**  
    - Users can continue with the enrollment even if notifications fail.  
    - Avoids user confusion by ensuring the on-screen confirmation is authoritative.

15. **Rule ID:** BR-ENR-020  
    **Description:** After acknowledging the registration completion modal, the user must be navigated to the General page.  
    **Validation / Conditions:**  
    - On clicking “OK” in the completion modal, the system must open the General page for the newly created enrollment.  
    - The ATN must be associated with the session and visible in subsequent navigation context.  
    **Impact on User Experience:**  
    - Users are guided seamlessly from registration into the main application workflow.  
    - Reduces risk of users being left on a dead-end confirmation screen.

---

## 3. General Information Page – Provider & Contact Details

### 3.1 Provider Type and Subtype Selection

16. **Rule ID:** BR-ENR-030  
    **Description:** Provider Type selection (e.g., “Individual”) is required and must be confirmed.  
    **Validation / Conditions:**  
    - User must select a provider type (e.g., clicking “Individual”).  
    - If a confirmation modal appears, the user must confirm (e.g., click “OK”) before proceeding.  
    - Provider Type must be stored as part of the enrollment.  
    **Impact on User Experience:**  
    - Users explicitly confirm the provider type, reducing misclassification.  
    - Clear confirmation step helps prevent accidental selection.

17. **Rule ID:** BR-ENR-031  
    **Description:** Provider Subtype selection (e.g., “Physician”) is required and must be confirmed.  
    **Validation / Conditions:**  
    - User must select a provider subtype (e.g., clicking “Physician”).  
    - If a confirmation modal appears, the user must confirm (e.g., click “OK”).  
    - Provider Subtype must be stored and used to drive conditional pages and validations.  
    **Impact on User Experience:**  
    - Users see a tailored workflow based on subtype.  
    - Reduces irrelevant questions and improves clarity.

18. **Rule ID:** BR-ENR-032  
    **Description:** Provider Type becomes locked after saving General and moving to Specialties.  
    **Validation / Conditions:**  
    - Once the user saves the General page and advances to the Specialties page, Provider Type must be disabled (read-only).  
    - Subsequent navigation back to General must show Provider Type as non-editable.  
    **Impact on User Experience:**  
    - Prevents inconsistent data caused by changing provider type mid-workflow.  
    - Users understand that foundational choices are final after progressing.

### 3.2 Provider Identity Fields

19. **Rule ID:** BR-ENR-033  
    **Description:** Provider last name is required for individual enrollments.  
    **Validation / Conditions:**  
    - Field: `Provider.ProviderName.PersonName.Last`  
    - Must not be blank for Individual provider type.  
    **Impact on User Experience:**  
    - Users are prompted to provide a last name with a clear error if omitted.  
    - Ensures accurate identification of the individual provider.

20. **Rule ID:** BR-ENR-034  
    **Description:** Provider first name is required for individual enrollments.  
    **Validation / Conditions:**  
    - Field: `Provider.ProviderName.PersonName.First`  
    - Must not be blank for Individual provider type.  
    **Impact on User Experience:**  
    - Users receive a specific error if first name is missing.  
    - Supports correct display and communication.

21. **Rule ID:** BR-ENR-035  
    **Description:** Provider birth date is required and must be a valid date.  
    **Validation / Conditions:**  
    - Field: `Provider.IndividualProvider.BirthDate`  
    - Must not be blank.  
    - Must be a valid calendar date in the accepted format (e.g., MM/DD/YYYY).  
    - Must represent a plausible age (e.g., not in the future, not below minimum age if applicable).  
    **Impact on User Experience:**  
    - Users are guided to correct invalid or missing dates with clear error messages.  
    - Supports identity verification and eligibility checks.

22. **Rule ID:** BR-ENR-036  
    **Description:** National Provider Identifier (NPI) is required and must be valid.  
    **Validation / Conditions:**  
    - Field: `Provider.NationalProviderIdentifier`  
    - Must not be blank.  
    - Must conform to NPI format (e.g., 10-digit numeric).  
    - Must pass any configured NPI validation (e.g., check digit) if enforced.  
    **Impact on User Experience:**  
    - Users are prevented from proceeding with missing or malformed NPI and see a specific error.  
    - Ensures accurate linkage to national provider records.

23. **Rule ID:** BR-ENR-037  
    **Description:** Tax Identification (SSN for individual) is required and must be valid.  
    **Validation / Conditions:**  
    - Field: `Provider.TaxIdentification.SSN`  
    - Must not be blank for individual providers.  
    - Must conform to SSN format (e.g., 9-digit numeric).  
    - Must not be an obviously invalid pattern (e.g., all zeros) if such checks are configured.  
    **Impact on User Experience:**  
    - Users receive clear errors for missing or invalid SSN.  
    - Supports tax reporting and identity verification.

24. **Rule ID:** BR-ENR-038  
    **Description:** Primary language selection is required (e.g., “English”).  
    **Validation / Conditions:**  
    - User must select a language option (e.g., clicking “English”).  
    - Selection must be stored as part of the provider profile.  
    **Impact on User Experience:**  
    - Ensures communication preferences are captured.  
    - May influence language of notifications and correspondence.

### 3.3 Applicant Contact Information

25. **Rule ID:** BR-ENR-039  
    **Description:** Applicant contact last name is required.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.ContactName.Last`  
    - Must not be blank.  
    **Impact on User Experience:**  
    - Users are prompted to provide a contact last name with a clear error if missing.  
    - Ensures there is a named contact for follow-up.

26. **Rule ID:** BR-ENR-040  
    **Description:** Applicant contact first name is required.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.ContactName.First`  
    - Must not be blank.  
    **Impact on User Experience:**  
    - Users receive a specific error if first name is missing.  
    - Supports personalized communication.

27. **Rule ID:** BR-ENR-041  
    **Description:** Applicant contact address line 1 is required.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.Address.Line1`  
    - Must not be blank.  
    **Impact on User Experience:**  
    - Users are prevented from continuing without a street address and see a clear error.  
    - Ensures physical address is available for correspondence if needed.

28. **Rule ID:** BR-ENR-042  
    **Description:** Applicant contact city is required.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.Address.City`  
    - Must not be blank.  
    **Impact on User Experience:**  
    - Users receive a targeted error if city is missing.  
    - Supports address validation and routing.

29. **Rule ID:** BR-ENR-043  
    **Description:** Applicant contact state/territory selection is required.  
    **Validation / Conditions:**  
    - Field: State selection (e.g., clicking “District of Columbia”).  
    - Must not be blank.  
    - Must be selected from the provided list of valid jurisdictions.  
    **Impact on User Experience:**  
    - Users are guided to select a valid state with clear error messaging if omitted.  
    - Ensures addresses are geographically valid for program rules.

30. **Rule ID:** BR-ENR-044  
    **Description:** Applicant contact postal code is required and must be valid.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.Address.PostalCode`  
    - Must not be blank.  
    - Must conform to the expected postal code format for the selected state (e.g., 5-digit US ZIP).  
    **Impact on User Experience:**  
    - Users are prompted to correct missing or invalid postal codes.  
    - Supports address validation and service area checks.

31. **Rule ID:** BR-ENR-045  
    **Description:** At least one applicant contact phone number is required when a phone type is selected.  
    **Validation / Conditions:**  
    - If a phone type (e.g., “Work”) is selected, `ApplicantContact.PhoneNumber.PhoneNumber` must not be blank.  
    - Phone number must conform to valid format (e.g., 10-digit numeric for US).  
    **Impact on User Experience:**  
    - Users see a clear error if they select a phone type but leave the number blank or invalid.  
    - Ensures there is a reliable phone contact for follow-up.

32. **Rule ID:** BR-ENR-046  
    **Description:** Applicant contact email is required and must be valid.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.EmailAddress`  
    - Must not be blank.  
    - Must be in valid email format.  
    **Impact on User Experience:**  
    - Users are prompted to correct missing or invalid email with a specific error.  
    - Enables electronic communication about the enrollment.

33. **Rule ID:** BR-ENR-047  
    **Description:** Applicant contact email confirmation must match email.  
    **Validation / Conditions:**  
    - Field: `ApplicantContact.EmailAddressConfirmation`  
    - Must not be blank.  
    - Must equal `ApplicantContact.EmailAddress`.  
    **Impact on User Experience:**  
    - Users receive a clear mismatch error if the confirmation does not match.  
    - Reduces risk of misdirected communications.

34. **Rule ID:** BR-ENR-048  
    **Description:** Preferred contact method selection (e.g., “Email”) is required.  
    **Validation / Conditions:**  
    - User must select a preferred contact method (e.g., clicking “Email”).  
    - Selection must be stored and used for communication preferences.  
    **Impact on User Experience:**  
    - Users understand how they will be contacted.  
    - Supports compliance with communication preferences.

### 3.4 General Page Save and Navigation

35. **Rule ID:** BR-ENR-049  
    **Description:** Save and Continue on General page must validate all required provider and contact fields.  
    **Validation / Conditions:**  
    - On clicking “Save and Continue”, the system must validate:  
      - Provider identity fields (BR-ENR-033 to BR-ENR-038).  
      - Applicant contact fields (BR-ENR-039 to BR-ENR-048).  
    - If any validation fails, the page is not advanced and errors are displayed near the affected fields and/or in a summary.  
    **Impact on User Experience:**  
    - Users receive immediate, actionable feedback and can correct errors without losing data.  
    - Prevents incomplete or inconsistent General information from being saved.

36. **Rule ID:** BR-ENR-050  
    **Description:** Save and Continue from General must navigate to the Specialties page for this enrollment.  
    **Validation / Conditions:**  
    - On successful validation and save, the system must open `/ProviderEnrollment/Specialities/` for the current ATN.  
    - Left navigation must reflect that the user is now on the Specialties step.  
    **Impact on User Experience:**  
    - Users experience a clear, linear progression from General to Specialties.  
    - Reduces confusion about the next required step.

37. **Rule ID:** BR-ENR-051  
    **Description:** Save and Continue on General must be idempotent on retry.  
    **Validation / Conditions:**  
    - If the user clicks “Save and Continue” multiple times (e.g., due to slow response), the system must not create duplicate records or duplicate navigation entries.  
    - The same General data must be saved once, and the user must be taken to the Specialties page without duplication.  
    **Impact on User Experience:**  
    - Users can safely retry the action without causing data anomalies.  
    - Reduces frustration from double-clicking or network delays.

---

## 4. Specialties Page (`/ProviderEnrollment/Specialities/`)

### 4.1 Page Presence and Navigation

38. **Rule ID:** BR-ENR-060  
    **Description:** Specialties page must display as the next step after General.  
    **Validation / Conditions:**  
    - After successful Save and Continue from General, the Specialties page must be rendered.  
    - Left navigation must show:  
      - Page 1: General Information.  
      - Page 2: Specialties.  
    **Impact on User Experience:**  
    - Users see a clear indication of their current step and prior step.  
    - Supports orientation within the multi-step workflow.

### 4.2 Primary Specialty and Taxonomy

39. **Rule ID:** BR-ENR-061  
    **Description:** Primary specialty is mandatory before continuing from Specialties.  
    **Validation / Conditions:**  
    - At least one specialty must be designated as “Primary Specialty”.  
    - If no primary specialty is selected, Save and Continue must be blocked.  
    - A clear error message must indicate that primary specialty is required.  
    **Impact on User Experience:**  
    - Users understand that they must choose a primary specialty to proceed.  
    - Prevents incomplete specialty information.

40. **Rule ID:** BR-ENR-062  
    **Description:** Primary specialty must have a primary taxonomy code.  
    **Validation / Conditions:**  
    - For the selected primary specialty, a primary taxonomy must be specified.  
    - If missing, Save and Continue must be blocked with a specific error.  
    **Impact on User Experience:**  
    - Users are prompted to complete taxonomy details for the primary specialty.  
    - Ensures accurate classification for billing and credentialing.

41. **Rule ID:** BR-ENR-063  
    **Description:** Specialty effective date must be on or before the requested effective date.  
    **Validation / Conditions:**  
    - For each specialty record, the specialty effective date must be less than or equal to the requested effective date (e.g., 11/12/2026 in the scenario).  
    - If the specialty effective date is after the requested effective date, an effective-date validation message must be displayed and Save and Continue blocked.  
    **Impact on User Experience:**  
    - Users receive a clear, date-specific error explaining the allowed range.  
    - Ensures specialty dates align with the requested enrollment effective date.

42. **Rule ID:** BR-ENR-064  
    **Description:** Duplicate specialty records are not allowed.  
    **Validation / Conditions:**  
    - If more than one Specialty card exists with the same specialty and taxonomy combination, the system must treat this as a duplicate.  
    - Duplicate specialty entries must be rejected or flagged, and the user must be prompted to remove or correct them.  
    **Impact on User Experience:**  
    - Users are prevented from accidentally entering the same specialty multiple times.  
    - Reduces confusion and downstream processing errors.

43. **Rule ID:** BR-ENR-065  
    **Description:** Duplicate additional taxonomy rows for the same specialty are not allowed.  
    **Validation / Conditions:**  
    - Within a specialty, additional taxonomy rows (e.g., row 0, row 1) must be unique.  
    - If duplicate additional taxonomy rows are detected, the system must display an error and require cleanup.  
    **Impact on User Experience:**  
    - Users are guided to maintain a clean, non-duplicative taxonomy list.  
    - Prevents conflicting classification data.

44. **Rule ID:** BR-ENR-066  
    **Description:** Saved specialties must reflect the requested effective date used for validation.  
    **Validation / Conditions:**  
    - After saving, the specialty records must show the effective date that was validated (e.g., 11/12/2026).  
    - The stored effective date must match what was accepted during validation.  
    **Impact on User Experience:**  
    - Users can verify that the effective date they entered and passed validation is the one stored.  
    - Builds trust in the system’s handling of date-sensitive information.

45. **Rule ID:** BR-ENR-067  
    **Description:** After cleanup, only valid additional taxonomy rows must remain.  
    **Validation / Conditions:**  
    - When duplicates are removed, the remaining additional taxonomy rows must be unique and valid.  
    - Save and Continue must only succeed when no duplicate taxonomy rows exist.  
    **Impact on User Experience:**  
    - Users see a clean, final list of taxonomy entries.  
    - Reduces rework and clarifies which taxonomies are in effect.

---

## 5. Service Location and Addresses

### 5.1 Service Location Creation (`/ProviderEnrollment/EnrollmentServiceLocation/`)

46. **Rule ID:** BR-ENR-070  
    **Description:** At least one service location must be created with a validated/suggested address and set as Primary.  
    **Validation / Conditions:**  
    - A service location record must exist before proceeding.  
    - Address must be validated or selected from suggested addresses when such validation is presented.  
    - One service location must be marked as Primary.  
    **Impact on User Experience:**  
    - Users are guided to confirm or select a valid address.  
    - Ensures the system has a primary location for service and correspondence.

### 5.2 Address Copy Rules (`/ProviderEnrollment/Addresses/`)

47. **Rule ID:** BR-ENR-071  
    **Description:** Pay To address can be copied from Service Location when “Same as Service Location” is selected.  
    **Validation / Conditions:**  
    - If “Same as Service Location” is checked for Pay To, the Pay To address fields must be auto-populated with the Primary Service Location address.  
    - Copied Pay To address fields must be read-only (disabled) while the same-as option is selected.  
    **Impact on User Experience:**  
    - Reduces data entry effort and errors.  
    - Users clearly see that Pay To is tied to Service Location and cannot be edited independently while same-as is selected.

48. **Rule ID:** BR-ENR-072  
    **Description:** Mail To address can be copied from Service Location when “Same as Service Location” is selected.  
    **Validation / Conditions:**  
    - If “Same as = Service Location” is selected for Mail To, the Mail To address must be auto-populated with the Service Location address.  
    - Copied Mail To fields must be read-only while same-as is selected.  
    **Impact on User Experience:**  
    - Simplifies address management and ensures consistency.  
    - Users understand that changes to Service Location will affect copied addresses.

49. **Rule ID:** BR-ENR-073  
    **Description:** Remit To address can be copied from Service Location when “Same as Service Location” is selected.  
    **Validation / Conditions:**  
    - If “Same as = Service Location” is selected for Remit To, the Remit To address must be auto-populated with the Service Location address.  
    - Copied Remit To fields must be read-only while same-as is selected.  
    **Impact on User Experience:**  
    - Reduces redundant data entry.  
    - Ensures payment-related addresses are consistent with service location when desired.

50. **Rule ID:** BR-ENR-074  
    **Description:** Doing Business As (DBA) address can be copied from Service Location when “Same as Service Location” is selected.  
    **Validation / Conditions:**  
    - If “Same as = Service Location” is selected for DBA, the DBA address must be auto-populated with the Service Location address.  
    - Copied DBA fields must be read-only while same-as is selected.  
    **Impact on User Experience:**  
    - Simplifies configuration for providers operating under the same location.  
    - Reduces risk of inconsistent DBA address entries.

51. **Rule ID:** BR-ENR-075  
    **Description:** Medical Records Request address can be copied from Service Location when “Same as Service Location” is selected.  
    **Validation / Conditions:**  
    - If “Same as = Service Location” is selected for Medical Records Request, the address must be auto-populated with the Service Location address.  
    - Copied fields must be read-only while same-as is selected.  
    **Impact on User Experience:**  
    - Ensures medical records requests are directed to a valid, known address.  
    - Minimizes data entry and potential misrouting.

---

## 6. Conditional Credentialing and Provider Type Information

### 6.1 Conditional Pages (`/ProviderEnrollment/CredentialInformation/`)

52. **Rule ID:** BR-ENR-080  
    **Description:** Capacity page must appear as a conditional step when applicable.  
    **Validation / Conditions:**  
    - For the given provider type/subtype, if Capacity is required, it must appear in the workflow navigation.  
    - The system must allow navigation to and from the Capacity page as part of the sequence.  
    **Impact on User Experience:**  
    - Users see only relevant conditional pages, reducing clutter.  
    - Ensures required capacity information is collected when applicable.

53. **Rule ID:** BR-ENR-081  
    **Description:** Organization page must appear as a conditional step when applicable.  
    **Validation / Conditions:**  
    - If Organization information is required for the enrollment type, the Organization page must appear in the navigation.  
    **Impact on User Experience:**  
    - Users are prompted for organization details only when relevant.  
    - Streamlines the workflow for individual providers.

54. **Rule ID:** BR-ENR-082  
    **Description:** Associations page must appear as a conditional step when applicable.  
    **Validation / Conditions:**  
    - If association information is required, the Associations page must be present in the navigation.  
    **Impact on User Experience:**  
    - Users can provide required association details in a dedicated step.  
    - Avoids overloading other pages with association-related fields.

55. **Rule ID:** BR-ENR-083  
    **Description:** Workflow must advance past conditional pages to Credentials.  
    **Validation / Conditions:**  
    - After completing Capacity, Organization, and Associations (as applicable), the next page must be Credentials.  
    - Navigation must clearly indicate the current page and ATN/tracking number.  
    **Impact on User Experience:**  
    - Users see a logical progression and always know where they are in the process.  
    - Reduces confusion about whether conditional steps are complete.

56. **Rule ID:** BR-ENR-084  
    **Description:** Current page and ATN must be visible in CredentialInformation context.  
    **Validation / Conditions:**  
    - The CredentialInformation pages must display:  
      - The current step/page in the sequence.  
      - The ATN/tracking number for the enrollment.  
    **Impact on User Experience:**  
    - Users can confirm they are working on the correct application.  
    - Facilitates support interactions by referencing the ATN.

### 6.2 Provider Type Information (`/ProviderEnrollment/ProviderTypeInformation/`)

57. **Rule ID:** BR-ENR-085  
    **Description:** At least one CLIA certification record must be present before continuing when required.  
    **Validation / Conditions:**  
    - If CLIA certification is required for the provider type/subtype, at least one CLIA record must be present before Save and Continue is allowed.  
    - If missing, Save and Continue must be blocked with a clear error.  
    **Impact on User Experience:**  
    - Users are explicitly informed that CLIA certification is required and must be entered.  
    - Ensures regulatory compliance for laboratory-related services.

---

## 7. EFT and Print Preview (`/ProviderEnrollment/EFT/`)

58. **Rule ID:** BR-ENR-090  
    **Description:** EFT panel must be present and show current selection (e.g., “No”).  
    **Validation / Conditions:**  
    - On the EFT step, an EFT panel must be displayed.  
    - The current EFT selection (e.g., “No”) must be visible.  
    **Impact on User Experience:**  
    - Users can confirm whether they are enrolling in EFT.  
    - Reduces ambiguity about payment method setup.

59. **Rule ID:** BR-ENR-091  
    **Description:** Current step/page must be clearly indicated on the EFT page.  
    **Validation / Conditions:**  
    - The EFT page must show that it is the current step in the workflow.  
    - Navigation must reflect the EFT step as selected.  
    **Impact on User Experience:**  
    - Users understand where they are in the overall process.  
    - Supports confidence in completing all required steps.

60. **Rule ID:** BR-ENR-092  
    **Description:** After completing prior steps, the “Credentials” step must be available in Print Preview.  
    **Validation / Conditions:**  
    - Once Step 9 work (including credentials) is completed, Print Preview must include a selectable “Credentials” section.  
    **Impact on User Experience:**  
    - Users can review credential information before submission.  
    - Supports verification and audit readiness.

61. **Rule ID:** BR-ENR-093  
    **Description:** After completing prior steps, the “Provider Type” step must be available in Print Preview.  
    **Validation / Conditions:**  
    - Print Preview must include a selectable “Provider Type” section.  
    **Impact on User Experience:**  
    - Users can confirm provider type and related details.  
    - Reduces errors due to misclassification.

62. **Rule ID:** BR-ENR-094  
    **Description:** After completing prior steps, the “Other” step must be available in Print Preview.  
    **Validation / Conditions:**  
    - Print Preview must include a selectable “Other” section representing additional information captured in the workflow.  
    **Impact on User Experience:**  
    - Users can review miscellaneous or supplemental information.  
    - Enhances transparency before final submission.

---

## 8. Disclosures (`/ProviderEnrollment/Disclosures/`)

### 8.1 Required Disclosure Forms

63. **Rule ID:** BR-ENR-100  
    **Description:** Save and Continue must be blocked when required disclosure forms are not completed.  
    **Validation / Conditions:**  
    - For the enrollment type, a set of required disclosure forms is defined.  
    - If any required disclosure form is not in a completed status, Save and Continue must be blocked.  
    - A clear error or blocking message must indicate that required disclosure forms are incomplete.  
    **Impact on User Experience:**  
    - Users are prevented from advancing until all required disclosures are completed.  
    - Reduces compliance risk by ensuring mandatory disclosures are captured.

64. **Rule ID:** BR-ENR-101  
    **Description:** Disclosure form set must be presented with form name and current status.  
    **Validation / Conditions:**  
    - The Disclosures page must list each required form with:  
      - Form name (e.g., Provider Self Disclosure, Sub-Contractor Disclosure).  
      - Current status (e.g., Not Started, In Progress, Completed).  
    **Impact on User Experience:**  
    - Users can easily see which forms remain to be completed.  
    - Supports efficient completion of all required disclosures.

### 8.2 Specific Disclosure Types

65. **Rule ID:** BR-ENR-102  
    **Description:** Provider Self Disclosure form must be completed.  
    **Validation / Conditions:**  
    - The Provider Self Disclosure form must reach a Completed status before Save and Continue is allowed.  
    **Impact on User Experience:**  
    - Users are clearly informed that this form is mandatory.  
    - Ensures provider-level disclosures are captured.

66. **Rule ID:** BR-ENR-103  
    **Description:** Sub-Contractor Disclosure form must be completed.  
    **Validation / Conditions:**  
    - The Sub-Contractor Disclosure form must reach a Completed status before Save and Continue is allowed.  
    **Impact on User Experience:**  
    - Users understand that subcontractor relationships must be disclosed.  
    - Supports transparency in provider networks.

67. **Rule ID:** BR-ENR-104  
    **Description:** Ownership and Control Interest form must be completed.  
    **Validation / Conditions:**  
    - The Ownership and Control Interest form must be Completed before proceeding.  
    **Impact on User Experience:**  
    - Users are required to provide ownership and control information.  
    - Supports regulatory and program integrity requirements.

68. **Rule ID:** BR-ENR-105  
    **Description:** Managing Employees disclosure form must be completed.  
    **Validation / Conditions:**  
    - The Managing Employees form must be Completed before Save and Continue is allowed.  
    **Impact on User Experience:**  
    - Users must disclose managing employees as part of the enrollment.  
    - Enhances transparency of operational control.

69. **Rule ID:** BR-ENR-106  
    **Description:** Business Transaction disclosure form must be completed.  
    **Validation / Conditions:**  
    - The Business Transaction form must be Completed before proceeding.  
    **Impact on User Experience:**  
    - Users are required to disclose relevant business transactions.  
    - Supports fraud, waste, and abuse prevention.

---

## 9. Attachments (`/ProviderEnrollment/EnrollmentAttachment/`)

70. **Rule ID:** BR-ENR-110  
    **Description:** All required attachments must be provided before proceeding.  
    **Validation / Conditions:**  
    - For the enrollment type, a set of required attachments is defined.  
    - Each required attachment must be present and meet any specified criteria (e.g., document type, presence).  
    - If any required attachment is missing, Save and Continue must be blocked with a clear message indicating which attachment(s) are required.  
    **Impact on User Experience:**  
    - Users know exactly which documents must be uploaded.  
    - Prevents incomplete submissions that would otherwise be returned or delayed.

---

## 10. Agreement and Submission (`/ProviderEnrollment/Submit/`)

### 10.1 Final Steps and MCO Consent

71. **Rule ID:** BR-ENR-120  
    **Description:** MCO Consent must be presented in the enrollment Terms and Conditions for this application.  
    **Validation / Conditions:**  
    - On the Submit page, the enrollment Terms and Conditions must include an MCO Consent section when applicable.  
    - Users must be able to review this consent before submission.  
    **Impact on User Experience:**  
    - Users are informed of MCO-related terms before agreeing.  
    - Supports informed consent and program compliance.

72. **Rule ID:** BR-ENR-121  
    **Description:** The workflow must end at Agreement/Submit with no Fees/Additional Information step when not applicable.  
    **Validation / Conditions:**  
    - For this scenario, the Table of Contents must not show a Fees/Additional Information step.  
    - The final step in the navigation must be Agreement/Submit.  
    **Impact on User Experience:**  
    - Users see a clear end to the workflow and are not confused by unused steps.  
    - Reduces perceived complexity of the enrollment process.

73. **Rule ID:** BR-ENR-122  
    **Description:** Current page must be Agreement/Submit after completing prior steps (including MCO Consent).  
    **Validation / Conditions:**  
    - After all prior steps are completed, the system must navigate to `/ProviderEnrollment/Submit/`.  
    - The navigation must indicate Agreement/Submit as the current page.  
    **Impact on User Experience:**  
    - Users understand they are at the final review and submission step.  
    - Encourages careful review before finalizing.

### 10.2 Identity, Service Location, and Verification Code

74. **Rule ID:** BR-ENR-123  
    **Description:** Identity block must be populated on Agree/Submit.  
    **Validation / Conditions:**  
    - The Submit page must display an identity block summarizing key provider identity information (e.g., provider name).  
    - Data must be consistent with previously entered information.  
    **Impact on User Experience:**  
    - Users can verify that the application reflects the correct provider.  
    - Reduces risk of submitting under the wrong identity.

75. **Rule ID:** BR-ENR-124  
    **Description:** Service location block must be populated on Agree/Submit.  
    **Validation / Conditions:**  
    - The Submit page must display a service location block summarizing the primary service location.  
    - Data must match the service location configured earlier.  
    **Impact on User Experience:**  
    - Users can confirm that the correct service location is associated with the application.  
    - Helps catch address or location errors before submission.

76. **Rule ID:** BR-ENR-125  
    **Description:** Verification-code generation failures must block submission.  
    **Validation / Conditions:**  
    - If the system fails to generate a required verification code (e.g., for identity or signature verification), the submission flow must be blocked.  
    - A clear error message must inform the user that submission cannot proceed due to verification-code generation failure.  
    - The user must be able to retry without creating duplicate submissions (idempotent behavior).  
    **Impact on User Experience:**  
    - Users are prevented from submitting an application without required verification.  
    - Users understand the reason for the block and can attempt again or seek support.

---

## 11. Global Input Validation and Idempotency Rules

77. **Rule ID:** BR-ENR-130  
    **Description:** All user inputs must be validated according to field type, format, and business rules.  
    **Validation / Conditions:**  
    - For every page in the Online Provider Enrollment workflow:  
      - Required fields must not be blank.  
      - Field formats (dates, emails, phone numbers, identifiers) must be validated.  
      - Cross-field dependencies (e.g., confirmations, effective dates) must be enforced.  
    - Validation must occur before saving or advancing to the next step.  
    **Impact on User Experience:**  
    - Users receive immediate, targeted feedback on invalid inputs.  
    - Reduces downstream rework and application rejections.

78. **Rule ID:** BR-ENR-131  
    **Description:** Invalid inputs must trigger actionable error messages.  
    **Validation / Conditions:**  
    - Error messages must:  
      - Clearly identify the field(s) in error.  
      - Explain what is wrong (e.g., “must match”, “invalid format”, “required”).  
      - Provide guidance on how to correct the issue when possible.  
    - Errors must be visible near the field and/or in a summary area.  
    **Impact on User Experience:**  
    - Users can quickly understand and correct issues.  
    - Reduces frustration and abandonment.

79. **Rule ID:** BR-ENR-132  
    **Description:** All critical actions must be idempotent on retry.  
    **Validation / Conditions:**  
    - For key actions such as:  
      - Registration (creating ATN).  
      - Save and Continue on each step.  
      - Final submission (when verification allows).  
    - Repeating the same action with the same data must not create duplicate records or inconsistent states.  
    - The system must safely handle browser refreshes, back/forward navigation, and repeated clicks.  
    **Impact on User Experience:**  
    - Users can safely retry actions without fear of duplicating applications or corrupting data.  
    - Improves reliability perception and reduces support incidents.

---

## 12. End of Document

This document defines the business rules governing Online Provider Enrollment application creation and submission for Feature PS-01, focusing on input validation, actionable error messaging, and idempotent behavior across the enrollment workflow.