# Scenario: Online Provider Enrollment application creation and submission

## Overview

This scenario describes the end-to-end flow for creating and submitting an online provider enrollment application (Feature PS-01) starting from the Welcome page at `/ProviderEnrollment/EnrollmentCreate`. It covers credential registration, application tracking number (ATN) issuance, completion of required enrollment sections, enforcement of business rules, and final Agreement/Submit behavior.

The scope includes the user journey across General Information, Specialties, Service Location and Addresses, Credential Information, Provider Type Information, EFT, Disclosures, Attachments, and final submission, as evidenced by the configured UI elements, navigation, validations, and system responses.

---

## High-level Steps

1. **Access Welcome Page**
   - User navigates to `/ProviderEnrollment/EnrollmentCreate`.
   - Welcome page renders with instructional HTML block and actions:
     - Start Enrollment (Start)
     - Generate Pre-Checklist

2. **Start Enrollment and Register Credentials**
   - User clicks **Start**.
   - On EnrollmentCreate, user enters:
     - Email Address and confirmation
     - Password and confirmation
     - Provider Reference (e.g., “PS-01 Individual Enrollment L180240”).
   - User clicks **Register**.
   - System issues an Application Tracking Number (ATN).
   - General Information page opens.
   - Completion modal displays ATN; user clicks **OK**.
   - Registration confirmation notification is not sent successfully (captured as evidence).

3. **Complete General Information**
   - On General page, user selects **Individual** provider type and confirms via **OK**.
   - User selects **Physician** and confirms via **OK**.
   - User navigates to **AddressMCE** section.
   - User enters provider demographic and identifier data:
     - Provider name (First, Last)
     - Birth date
     - NPI
     - SSN
     - Preferred language (English).
   - User enters applicant contact information:
     - Contact name (First, Last)
     - Address (Line1, City, State = District of Columbia, Postal Code)
     - Phone (Work)
     - Email and confirmation
     - Preferred contact method (Email).
   - User clicks **Save and Continue** to advance to Specialties.

4. **Complete Specialties**
   - Specialties page at `/ProviderEnrollment/Specialities/` displays:
     - Left navigation labels for:
       - Page 1: General Information
       - Page 2: Specialties.
   - Provider Type is locked/disabled after saving General and moving to Specialties.
   - User enters and saves:
     - Primary specialty (mandatory before continuing).
     - Primary taxonomy for the primary specialty.
     - Additional specialty record and associated taxonomy.
   - System enforces:
     - Primary specialty required before continuing.
     - Specialty effective date must be on or before requested effective date (e.g., 11/12/2026).
     - Duplicate specialty cards and duplicate Additional Taxonomy rows are rejected.
   - After cleanup, only the remaining valid Additional Taxonomy row is retained.

5. **Create Service Location and Addresses**
   - On `/ProviderEnrollment/EnrollmentServiceLocation/`:
     - User creates a Service Location with validated/suggested address.
     - Service Location is set as Primary.
   - On `/ProviderEnrollment/Addresses/`:
     - User uses “Same as Service Location” copy for:
       - Pay To address (copied, populated, read-only).
       - Mail To address (copied, populated, read-only).
       - Remit To address.
       - Doing Business As address.
       - Medical Records Request address.

6. **Complete Credential Information**
   - On `/ProviderEnrollment/CredentialInformation/`:
     - Navigation shows conditional pages:
       - Capacity
       - Organization
       - Associations.
     - Flow advances past conditional pages to **Credentials** (next page after Associations).
     - Current page and ATN/tracking number are displayed.

7. **Complete Provider Type Information**
   - On `/ProviderEnrollment/ProviderTypeInformation/`:
     - User ensures a CLIA certification record is present before continuing.

8. **EFT and Print Preview**
   - On `/ProviderEnrollment/EFT/`:
     - EFT panel is present; current selection is **No**.
     - Current step/page for EFT is indicated.
     - Print Preview shows steps selected/available after Step 9 work:
       - Credentials
       - Provider Type
       - Other.

9. **Complete Disclosures**
   - On `/ProviderEnrollment/Disclosures/`:
     - Disclosure form set is presented for this enrollment type, with form names and current status.
     - Required forms include:
       - Provider Self Disclosure
       - Sub-Contractor Disclosure
       - Ownership and Control Interest
       - Managing Employees
       - Business Transaction.
     - Save and Continue is blocked until all required disclosure forms are completed.
     - Evidence is captured of blocking behavior and completion of each required disclosure.

10. **Attachments**
    - On `/ProviderEnrollment/EnrollmentAttachment/`:
      - Required attachment conditions are met (evidence captured across multiple checks).

11. **Agreement and Submit**
    - On `/ProviderEnrollment/Submit/`:
      - MCO Consent appears in the enrollment table of contents (TOC) for this application.
      - User completes MCO Consent.
      - Current page is Agreement/Submit; no Fees/Additional Information step appears in TOC.
      - Identity block is populated on Agree/Submit.
      - Service location block is populated on Agree/Submit.
      - Verification-code generation failure is captured as blocking submission flow.

---

## Key Details / Notes

- **Welcome Page Configuration**
  - Welcome page at `/ProviderEnrollment/EnrollmentCreate`:
    - Contains a Start action labeled **Start**.
    - Renders a configured instructional/pre-checklist HTML block.
    - Provides both **Start Enrollment** and **Generate Pre-Checklist** actions.

- **Registration and ATN**
  - Registration requires:
    - Email address and confirmation.
    - Password and confirmation.
    - Provider reference.
  - ATN is issued upon successful registration and displayed in a completion modal.
  - General page opens immediately after registration.
  - Registration confirmation notification is not successfully sent (captured as evidence, but no remediation described).

- **Navigation and Locking**
  - After General is saved and Specialties is opened:
    - Provider Type is locked/disabled.
  - Left navigation labels:
    - Page 1: General Information.
    - Page 2: Specialties.
  - Conditional pages (Capacity, Organization, Associations) are presented in Credential Information and the flow advances to Credentials.

- **Specialty and Taxonomy Rules**
  - Primary specialty is mandatory before continuing.
  - Specialty effective date must be on or before the requested effective date (e.g., 11/12/2026).
  - Duplicate specialty cards and duplicate Additional Taxonomy rows (row 0, row 1) are identified and rejected.
  - Evidence is captured for:
    - Saved primary specialty.
    - Primary taxonomy for primary specialty.
    - Additional specialty record and taxonomy.
    - Effective date alignment with requested effective date.
    - Remaining Additional Taxonomy row after cleanup.

- **Service Location and Address Copy**
  - Service Location:
    - Created with validated/suggested address.
    - Marked as Primary.
  - Address copy behavior:
    - Pay To address: copied from Service Location, populated, read-only/disabled.
    - Mail To address: copied from Service Location, populated, read-only/disabled.
    - Remit To, Doing Business As, Medical Records Request: captured using “Same as Service Location”.

- **Credential and Provider Type Information**
  - CredentialInformation:
    - Capacity, Organization, Associations appear as conditional pages.
    - Flow advances to Credentials after Associations.
    - Current page and ATN are visible.
  - ProviderTypeInformation:
    - CLIA certification record must be present before continuing.

- **EFT and Print Preview**
  - EFT panel:
    - Present with current selection **No**.
    - Current step/page is indicated.
  - Print Preview:
    - Shows Credentials, Provider Type, and Other steps as selected/available after completion of prior work.

- **Disclosures**
  - Save and Continue is blocked until all required disclosure forms are completed.
  - Disclosure set includes:
    - Provider Self Disclosure.
    - Sub-Contractor Disclosure.
    - Ownership and Control Interest.
    - Managing Employees.
    - Business Transaction.
  - Evidence confirms each required disclosure is completed before progression.

- **Attachments**
  - Required attachments are present and validated.
  - Multiple evidentiary checks confirm attachment requirements are met.

- **Agreement/Submit and MCO Consent**
  - MCO Consent is presented in the enrollment TOC and completed prior to Agreement/Submit.
  - Agreement/Submit page:
    - Confirms end of workflow; no Fees/Additional Information step appears.
    - Identity block and service location block are populated.
    - Verification-code generation failure blocks submission; evidence is captured for this failure.

---

## Relevant Excerpts

> “Welcome page renders with Start Enrollment and Generate Pre-Checklist actions and the configured HTML instructional block.”

> “Evidence that an Application Tracking Number was issued.”

> “Evidence that the General page opened after registration.”

> “Evidence of the ATN communicated in the completion modal.”

> “Evidence that Provider Type is locked/disabled after saving General and moving to Specialties.”

> “Primary specialty is mandatory before continuing; specialty effective date on or before the requested effective date is enforced; duplicate specialty and duplicate taxonomy are rejected…”

> “Evidence that a Service Location was created with the validated/suggested address selected and set as Primary.”

> “Evidence Pay To copied from Service Location (Same as Service Location checked).”

> “Evidence that Capacity is one of the presented conditional pages in the workflow navigation.”

> “Capture evidence that a CLIA certification record is present before continuing.”

> “Evidence of EFT panel presence and current selection (No).”

> “Evidence that Save and Continue is blocked when required disclosure forms are not completed.”

> “Evidence that required attachment is met.”

> “Evidence that MCO Consent was presented in the enrollment TOC for this application.”

> “Evidence we are at the end of the workflow with no Fees/Additional Information step appearing in the TOC.”

> “Evidence of verification-code generation failure blocking submission flow.”

> “Evidence that the identity block is populated on Agree/Submit.”

> “Evidence that the service location block is populated on Agree/Submit.”

---

## See Also

- **App Flow (PS-01):**  
  `../app_flows/app_flow_PS-01.md`

- **Business Rules (PS-01):**  
  `../business_rules/business_rules_PS-01.md`

- **Roles (PS-01):**  
  `../roles/roles_PS-01.md`