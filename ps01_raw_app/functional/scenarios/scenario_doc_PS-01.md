# Scenario: Online Provider Enrollment application creation and submission

## Overview

This scenario describes the end-to-end flow for creating and submitting an online provider enrollment application (Feature: PS-01) starting from the Welcome page at `/ProviderEnrollment/EnrollmentCreate`. It covers initial registration, issuance of an Application Tracking Number (ATN), completion of required enrollment sections, enforcement of business rules, and final agreement/submit behavior.

The scope includes the user journey for an individual physician provider, the key page transitions, and the validations and constraints observed across General Information, Specialties, Service Location and Addresses, Credential Information, Provider Type, EFT, Disclosures, Attachments, and Submit steps.

---

## High-level Steps

1. **Welcome / Start Enrollment**
   - User navigates to `/ProviderEnrollment/EnrollmentCreate`.
   - Welcome page renders with instructional HTML/pre-checklist content.
   - User selects **Start** (Start Enrollment) to begin registration.

2. **Registration / Account Creation**
   - User enters:
     - Email Address and Email Address Confirmation.
     - Password and Password Confirmation.
     - Provider Reference (e.g., “PS-01 Individual Enrollment L180240”).
   - User clicks **Register**.
   - System issues an Application Tracking Number (ATN).
   - Completion modal displays ATN; registration confirmation notification is not sent successfully.
   - User clicks **OK**; General page opens.

3. **General Information – Provider & Contact**
   - On the General page, user selects:
     - Provider Type: **Individual**.
     - Specialty Role: **Physician**.
     - Address section (**AddressMCE**).
   - User enters provider details:
     - Last Name, First Name.
     - Birth Date.
     - National Provider Identifier (NPI).
     - Tax Identification (SSN).
   - User enters applicant contact details:
     - Contact Last Name, First Name.
     - Address Line1, City, State (e.g., District of Columbia), Postal Code.
     - Phone type (Work) and Phone Number.
     - Email Address and Email Address Confirmation.
     - Preferred contact method (Email).
   - User clicks **Save and Continue** to move forward.

4. **Specialties**
   - Specialties page (`/ProviderEnrollment/Specialities/`) displays with left navigation labels:
     - Page 1: General Information.
     - Page 2: Specialties.
   - Provider Type is locked/disabled after saving General and moving to Specialties.
   - User selects and saves:
     - Primary Specialty (mandatory before continuing).
     - Primary taxonomy for the Primary Specialty.
     - Additional specialty record(s) and associated taxonomy.
   - System enforces:
     - Primary specialty required.
     - Specialty effective date on or before requested effective date (e.g., 11/12/2026).
     - Duplicate specialty cards and duplicate additional taxonomy rows are rejected.
   - After cleanup, only valid Additional Taxonomy rows remain.
   - User clicks **Save and Continue** to proceed.

5. **Service Location & Addresses**
   - On `/ProviderEnrollment/EnrollmentServiceLocation/`:
     - User creates a Service Location using validated/suggested address.
     - Service Location is set as Primary.
   - On `/ProviderEnrollment/Addresses/`:
     - User uses “Same as Service Location” copy for:
       - Pay To address (copied, read-only).
       - Mail To address (copied, read-only).
       - Remit To address.
       - Doing Business As address.
       - Medical Records Request address.

6. **Credential Information & Conditional Pages**
   - On `/ProviderEnrollment/CredentialInformation/`:
     - Conditional pages presented in navigation include:
       - Capacity.
       - Organization.
       - Associations.
     - Flow advances past conditional pages to **Credentials** (next page after Associations).
     - Current page and ATN/tracking number are displayed.

7. **Provider Type Information**
   - On `/ProviderEnrollment/ProviderTypeInformation/`:
     - User ensures a CLIA certification record is present before continuing.

8. **EFT & Print Preview**
   - On `/ProviderEnrollment/EFT/`:
     - EFT panel is present; current selection is **No**.
     - Current step/page for EFT is indicated.
     - Print Preview shows steps selected/available after Step 9 work:
       - Credentials.
       - Provider Type.
       - Other.

9. **Disclosures**
   - On `/ProviderEnrollment/Disclosures/`:
     - Disclosure form set is presented for this enrollment type (form names and current status).
     - Required forms include:
       - Provider Self Disclosure.
       - Sub-Contractor Disclosure.
       - Ownership and Control Interest.
       - Managing Employees.
       - Business Transaction.
     - **Save and Continue** is blocked until all required disclosure forms are completed.
     - Once all required disclosures are completed, user can proceed.

10. **Attachments**
    - On `/ProviderEnrollment/EnrollmentAttachment/`:
      - Required attachment(s) are uploaded/associated.
      - System confirms required attachment conditions are met.

11. **Agreement / Submit**
    - On `/ProviderEnrollment/Submit/`:
      - MCO Consent is presented in the enrollment TOC for this application.
      - Workflow is at the end; no Fees/Additional Information step appears in TOC.
      - Current page is Agreement/Submit after completing prior steps (including MCO Consent).
      - Identity block and service location block are populated on Agree/Submit.
      - Verification-code generation failure is observed, blocking submission flow.

---

## Key Details / Notes

- **Welcome Page**
  - Must render with:
    - Start Enrollment action (button labeled “Start”).
    - Generate Pre-Checklist action.
    - Configured instructional/pre-checklist HTML block.
  - Instructional content is present and verified.

- **Registration & ATN**
  - ATN is issued upon successful registration.
  - ATN is communicated via completion modal.
  - General page opens immediately after registration.
  - Registration confirmation notification is attempted but not sent successfully (failure is captured as evidence).

- **General Information**
  - Provider Type selection (Individual) and Specialty Role (Physician) are made prior to entering detailed provider information.
  - Address and contact information are fully captured, including phone and email confirmation.
  - After saving General, Provider Type is locked/disabled on subsequent pages.

- **Specialties & Taxonomy**
  - Primary Specialty is mandatory; user cannot continue without it.
  - Specialty effective date must be on or before the requested effective date (e.g., 11/12/2026).
  - Duplicate specialty cards and duplicate Additional Taxonomy rows are identified and rejected.
  - Evidence is captured for:
    - Saved Primary Specialty.
    - Primary taxonomy for Primary Specialty.
    - Additional specialty record and its taxonomy.
    - Effective date alignment with requested effective date.
    - Remaining valid Additional Taxonomy row after cleanup.

- **Service Location & Address Copy**
  - Service Location is created using validated/suggested address and set as Primary.
  - “Same as Service Location” copy is used for:
    - Pay To address (read-only, disabled fields).
    - Mail To address (read-only, disabled fields).
    - Remit To, Doing Business As, and Medical Records Request addresses.

- **Conditional Navigation**
  - Capacity, Organization, and Associations appear as conditional pages in the workflow navigation.
  - Flow correctly advances to Credentials after Associations.
  - Current page and ATN are visible on Credential Information pages.

- **CLIA & Provider Type**
  - CLIA certification record must be present on Provider Type Information before continuing.

- **EFT**
  - EFT panel is present with current selection “No”.
  - EFT step is clearly indicated in the workflow.
  - Print Preview includes Credentials, Provider Type, and Other steps after completion of prior work.

- **Disclosures**
  - Save and Continue is blocked until all required disclosure forms are completed.
  - Multiple evidences confirm blocking behavior.
  - Required disclosures (Provider Self, Sub-Contractor, Ownership and Control Interest, Managing Employees, Business Transaction) must all be completed.

- **Attachments**
  - Required attachments must be present; multiple evidences confirm compliance.

- **Submit / Agreement**
  - MCO Consent appears in the enrollment TOC for this application.
  - No Fees/Additional Information step appears at the end of the workflow.
  - Agreement/Submit page shows:
    - Identity block populated.
    - Service location block populated.
  - Verification-code generation failure blocks final submission; this is captured as evidence.

---

## Relevant Excerpts

> “Welcome page renders with Start Enrollment and Generate Pre-Checklist actions and the configured HTML instructional block.”

> “Evidence that an Application Tracking Number was issued.”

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

> “Evidence MCO Consent was presented in the enrollment TOC for this application.”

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