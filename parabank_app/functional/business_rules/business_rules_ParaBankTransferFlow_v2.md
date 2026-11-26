# ParaBank Customer Transfer and Logout Journey  
**Business Rules Document**

---

## 1. Overview

**Scenario Name:** ParaBank Customer Transfer and Logout Journey  
**URL:** `https://parabank.parasoft.com/parabank/index.htm`  
**Feature:** ParaBankTransferFlow v2  

**Scope:**  
This document defines the business rules governing the end-to-end customer journey for:

- Customer authentication (login)
- Navigation to accounts overview
- Navigation to the Transfer Funds feature
- Funds transfer execution and confirmation
- Secure logout and session termination

All rules apply only to this specific journey and its associated pages:

- `index.htm` (Customer Login / Home)
- `overview.htm` (Accounts Overview)
- `transfer.htm` (Transfer Funds)
- `logout.htm` (Logout / Session termination)

---

## 2. Business Rules – Summary List

1. **Customer Authentication Requirement**  
2. **Valid Credentials Enforcement**  
3. **Login Form Input Validation**  
4. **Login Error Messaging**  
5. **Post-Login Navigation to Accounts Overview**  
6. **Session Validity Across the Journey**  
7. **Access Control for Transfer Funds Page**  
8. **Transfer Amount Input Validation**  
9. **Transfer Amount Value Constraints**  
10. **Transfer Form Submission Validation**  
11. **Transfer Confirmation Display**  
12. **Transfer Completion Messaging Content**  
13. **Logout Availability and Visibility**  
14. **Logout Execution and Session Termination**  
15. **Post-Logout Access Restriction**  
16. **Significant Action Logging – Login**  
17. **Significant Action Logging – Funds Transfer**  
18. **Significant Action Logging – Logout**  

Each rule below includes:  
- Rule ID  
- Description  
- Validation Logic / Conditions  
- Impact on User Experience  

---

## 3. Authentication & Login Rules

### 1. Customer Authentication Requirement

**Rule ID:** BR-AUTH-001  

**Description:**  
The user must be authenticated to access the customer-specific parts of the ParaBank application, including Accounts Overview and Transfer Funds.

**Validation Logic / Conditions:**

- Condition:  
  - User attempts to access `overview.htm`, `transfer.htm`, or any authenticated area.  
- Rule:  
  - If user is not authenticated (no valid session), the system must:
    - Deny access to the requested authenticated page.
    - Redirect the user to `index.htm` (login page) or present the login panel.
- Applies to:
  - Navigation from `index.htm` to `overview.htm` (post-login).
  - Direct navigation attempts to `overview.htm` or `transfer.htm` without prior login.

**Impact on User Experience:**

- Ensures only authenticated users can view account information or initiate transfers.
- Users who are not logged in are always presented with the login interface before proceeding.

---

### 2. Valid Credentials Enforcement

**Rule ID:** BR-AUTH-002  

**Description:**  
Only valid username/password combinations are accepted for login. In the scenario, the credentials used are `john` (username) and `demo` (password).

**Validation Logic / Conditions:**

- Inputs:
  - Username field (e.g., “john”).
  - Password field (e.g., “demo”).
- Rule:
  - On login form submission:
    - If username and password match a valid customer record:
      - Authentication succeeds.
      - User is redirected to `overview.htm`.
    - If credentials are invalid:
      - Authentication fails.
      - User remains on or returns to `index.htm`.
      - An error message is displayed (see BR-AUTH-004).

**Impact on User Experience:**

- Users with correct credentials are seamlessly taken to the Accounts Overview page.
- Users with incorrect credentials receive clear feedback and remain on the login page.

---

### 3. Login Form Input Validation

**Rule ID:** BR-AUTH-003  

**Description:**  
The login form requires both username and password fields to be provided and properly formatted before submission is accepted.

**Validation Logic / Conditions:**

- Fields:
  - Username: required, non-empty string.
  - Password: required, non-empty string.
- Rule:
  - If username is empty:
    - Login is rejected.
    - Error message is displayed indicating username is required.
  - If password is empty:
    - Login is rejected.
    - Error message is displayed indicating password is required.
  - If both are empty:
    - Login is rejected.
    - Error message indicates that credentials are required.
- Validation occurs on form submission (`login` form).

**Impact on User Experience:**

- Prevents submission of incomplete login forms.
- Users receive immediate, actionable feedback when required fields are missing.

---

### 4. Login Error Messaging

**Rule ID:** BR-AUTH-004  

**Description:**  
Invalid login attempts must result in clear, actionable error messages.

**Validation Logic / Conditions:**

- Condition:
  - Login form submitted with:
    - Missing username and/or password, or
    - Incorrect username/password combination.
- Rule:
  - System displays an error message that:
    - Indicates login failed.
    - Guides the user to re-enter correct credentials.
  - Error message must not expose internal system details or security-sensitive information.

**Impact on User Experience:**

- Users understand why login failed and how to correct it.
- Reduces confusion and repeated failed attempts.

---

## 4. Session Management & Navigation Rules

### 5. Post-Login Navigation to Accounts Overview

**Rule ID:** BR-NAV-001  

**Description:**  
Upon successful authentication, the user is directed to the Accounts Overview page.

**Validation Logic / Conditions:**

- Condition:
  - Login form (`login`) submitted with valid credentials.
- Rule:
  - System must:
    - Establish an authenticated session.
    - Navigate the user to `overview.htm`.
    - Display account balances and related account information.

**Impact on User Experience:**

- Provides immediate confirmation of successful login.
- Gives users direct access to their account overview without additional steps.

---

### 6. Session Validity Across the Journey

**Rule ID:** BR-SESSION-001  

**Description:**  
The user’s session must remain valid and consistent from login through transfer completion and logout.

**Validation Logic / Conditions:**

- Condition:
  - User logs in successfully and then:
    - Navigates to `overview.htm`.
    - Navigates to `transfer.htm`.
    - Executes a transfer.
    - Logs out.
- Rule:
  - Session must:
    - Remain active and valid between `index.htm`, `overview.htm`, and `transfer.htm`.
    - Be associated with the authenticated user for all actions.
  - If session becomes invalid (e.g., timeout or manual invalidation):
    - Access to `overview.htm` or `transfer.htm` must be denied.
    - User must be redirected to `index.htm` to log in again.

**Impact on User Experience:**

- Ensures continuity of the journey without unexpected logouts.
- Protects against unauthorized access if the session is no longer valid.

---

### 7. Access Control for Transfer Funds Page

**Rule ID:** BR-NAV-002  

**Description:**  
Only authenticated users can access the Transfer Funds page via the navigation link from Accounts Overview.

**Validation Logic / Conditions:**

- Condition:
  - User clicks “Transfer Funds” link on `overview.htm`.
- Rule:
  - If session is valid and user is authenticated:
    - Navigate to `transfer.htm`.
  - If session is invalid or user is not authenticated:
    - Deny access to `transfer.htm`.
    - Redirect to `index.htm` (login page).

**Impact on User Experience:**

- Authenticated users can easily access the transfer feature.
- Unauthenticated users are prevented from initiating transfers and are guided to log in.

---

## 5. Transfer Funds Rules

### 8. Transfer Amount Input Validation

**Rule ID:** BR-TRF-001  

**Description:**  
The transfer amount field on the Transfer Funds page must be provided and must be a valid numeric value.

**Validation Logic / Conditions:**

- Page: `transfer.htm`
- Field:
  - Amount: required.
- Rule:
  - On transfer form (`transferForm`) submission:
    - If Amount field is empty:
      - Transfer is rejected.
      - Error message indicates that amount is required.
    - If Amount field contains non-numeric characters:
      - Transfer is rejected.
      - Error message indicates that a numeric amount is required.
    - If Amount field contains a numeric value (e.g., “250” or “50” as observed):
      - Proceed to further validation (see BR-TRF-002 and BR-TRF-003).

**Impact on User Experience:**

- Prevents submission of incomplete or malformed transfer requests.
- Users receive clear guidance to enter a valid numeric amount.

---

### 9. Transfer Amount Value Constraints

**Rule ID:** BR-TRF-002  

**Description:**  
The transfer amount must be a positive value and must comply with any applicable account or system constraints.

**Validation Logic / Conditions:**

- Condition:
  - Amount field contains a numeric value.
- Rule:
  - If amount ≤ 0:
    - Transfer is rejected.
    - Error message indicates that amount must be greater than zero.
  - If amount exceeds available balance or allowed limit (if applicable in the system):
    - Transfer is rejected.
    - Error message indicates insufficient funds or limit exceeded.
  - If amount is a valid positive value within allowed limits:
    - Transfer is allowed to proceed.

**Impact on User Experience:**

- Prevents invalid or nonsensical transfers (e.g., zero or negative amounts).
- Protects users from overdrafts or exceeding limits, with clear explanations.

---

### 10. Transfer Form Submission Validation

**Rule ID:** BR-TRF-003  

**Description:**  
The transfer form must be fully validated before executing the transfer.

**Validation Logic / Conditions:**

- Form: `transferForm` on `transfer.htm`.
- Rule:
  - On submission:
    - Validate:
      - Session is valid and user is authenticated (BR-SESSION-001).
      - Amount field is present and numeric (BR-TRF-001).
      - Amount value is positive and within constraints (BR-TRF-002).
      - Source and destination accounts (if applicable) are valid and belong to the authenticated user.
    - If any validation fails:
      - Do not execute the transfer.
      - Display specific, actionable error messages.
    - If all validations pass:
      - Execute the transfer.
      - Proceed to confirmation (BR-TRF-004).

**Impact on User Experience:**

- Ensures only valid, authorized transfers are executed.
- Users receive precise feedback when any part of the transfer request is invalid.

---

### 11. Transfer Confirmation Display

**Rule ID:** BR-TRF-004  

**Description:**  
After a successful transfer, the system must display a confirmation message indicating completion.

**Validation Logic / Conditions:**

- Condition:
  - Transfer request passes all validations and is successfully executed.
- Rule:
  - System must display a confirmation message on `transfer.htm` or a related confirmation view.
  - The message must clearly indicate that the transfer has completed successfully.
  - In the scenario, the confirmation text is “Transfer Complete!”.

**Impact on User Experience:**

- Provides clear confirmation that the transfer has been processed.
- Reduces uncertainty and the need for users to re-check or re-submit transfers.

---

### 12. Transfer Completion Messaging Content

**Rule ID:** BR-TRF-005  

**Description:**  
The transfer completion message must be explicit and recognizable.

**Validation Logic / Conditions:**

- Condition:
  - Transfer is successfully executed.
- Rule:
  - The confirmation message must:
    - Contain the phrase “Transfer Complete!” or equivalent clear wording.
    - Be prominently displayed so the user can easily see it.
  - The message must not include sensitive internal details (e.g., internal IDs not relevant to the user).

**Impact on User Experience:**

- Users can quickly confirm that their action succeeded.
- Reduces the risk of duplicate transfers due to uncertainty.

---

## 6. Logout & Session Termination Rules

### 13. Logout Availability and Visibility

**Rule ID:** BR-LOGOUT-001  

**Description:**  
A logout option must be available and visible to authenticated users throughout the journey.

**Validation Logic / Conditions:**

- Condition:
  - User is authenticated and viewing `overview.htm` or `transfer.htm`.
- Rule:
  - A “Log Out” link must be present in the navigation (e.g., left navigation panel).
  - The link must be clearly labeled and accessible.

**Impact on User Experience:**

- Users can easily terminate their session at any point.
- Supports secure usage, especially on shared or public devices.

---

### 14. Logout Execution and Session Termination

**Rule ID:** BR-LOGOUT-002  

**Description:**  
Clicking the “Log Out” link must terminate the user’s session and return them to the login page.

**Validation Logic / Conditions:**

- Condition:
  - User clicks “Log Out” link (e.g., from `transfer.htm` or `overview.htm`).
- Rule:
  - System must:
    - Invalidate the current session.
    - Remove or invalidate any session identifiers associated with the user.
    - Navigate the user to `index.htm` (login page).
  - After logout, the user must no longer be treated as authenticated.

**Impact on User Experience:**

- Provides a clear end to the session, reinforcing security.
- Users see the login page, confirming they are logged out.

---

### 15. Post-Logout Access Restriction

**Rule ID:** BR-LOGOUT-003  

**Description:**  
After logout, the user must not be able to access authenticated pages without logging in again.

**Validation Logic / Conditions:**

- Condition:
  - User has logged out and then:
    - Attempts to navigate back to `overview.htm` or `transfer.htm` (e.g., via browser back button or direct URL).
- Rule:
  - System must:
    - Detect that there is no valid authenticated session.
    - Redirect the user to `index.htm` (login page).
    - Require re-authentication before granting access to any authenticated page.

**Impact on User Experience:**

- Prevents unauthorized access after logout.
- Ensures that using browser navigation does not inadvertently restore access to sensitive pages.

---

## 7. Logging & Audit Rules

### 16. Significant Action Logging – Login

**Rule ID:** BR-LOG-001  

**Description:**  
Successful and failed login attempts must be logged with actor and timestamp.

**Validation Logic / Conditions:**

- Condition:
  - User submits the login form (`login`).
- Rule:
  - For each login attempt:
    - Log:
      - Actor identifier (e.g., username “john”).
      - Timestamp of the attempt.
      - Outcome (success or failure).
  - Logs must not store plaintext passwords.

**Impact on User Experience:**

- No direct visible impact; behavior is transparent to users.
- Supports security monitoring and audit trails for authentication events.

---

### 17. Significant Action Logging – Funds Transfer

**Rule ID:** BR-LOG-002  

**Description:**  
Each executed funds transfer must be logged with actor and timestamp.

**Validation Logic / Conditions:**

- Condition:
  - Transfer form (`transferForm`) is successfully submitted and processed.
- Rule:
  - For each successful transfer:
    - Log:
      - Actor identifier (authenticated user).
      - Timestamp of the transfer.
      - Key transaction details (e.g., amount, involved accounts, subject to security policies).
  - Failed transfer attempts due to validation errors may also be logged as needed for audit and fraud detection.

**Impact on User Experience:**

- No direct visible impact; users may indirectly benefit from improved security and traceability.
- Enables post-event analysis in case of disputes or suspected fraud.

---

### 18. Significant Action Logging – Logout

**Rule ID:** BR-LOG-003  

**Description:**  
Logout actions must be logged with actor and timestamp.

**Validation Logic / Conditions:**

- Condition:
  - User clicks “Log Out” and logout is processed.
- Rule:
  - For each logout:
    - Log:
      - Actor identifier (authenticated user at the time of logout).
      - Timestamp of logout.
      - Session identifier or equivalent reference (if applicable).

**Impact on User Experience:**

- No direct visible impact.
- Supports complete session lifecycle tracking for security and compliance.

---

## 8. User Experience & Error Handling Principles

While the rules above are specific, the following principles apply across the journey:

- **Actionable Error Messages:**  
  - All validation failures (login, transfer amount, session issues) must present clear, non-technical messages that explain:
    - What went wrong.
    - What the user should do next.

- **Consistency Across Pages:**  
  - The look and behavior of login, overview, transfer, and logout flows should be consistent so users can predict outcomes.

- **Security-First Behavior:**  
  - Authentication and session rules prioritize protection of customer data and funds.
  - Logging supports traceability without exposing sensitive information to end users.

---

## 9. Rule Grouping Summary

- **Authentication & Login:** BR-AUTH-001 to BR-AUTH-004  
- **Session & Navigation:** BR-NAV-001, BR-NAV-002, BR-SESSION-001  
- **Transfer Funds:** BR-TRF-001 to BR-TRF-005  
- **Logout & Session Termination:** BR-LOGOUT-001 to BR-LOGOUT-003  
- **Logging & Audit:** BR-LOG-001 to BR-LOG-003  

These rules collectively define the expected behavior of the ParaBank Customer Transfer and Logout Journey from initial login (`index.htm`) through transfer execution (`transfer.htm`) and secure logout (`logout.htm`).