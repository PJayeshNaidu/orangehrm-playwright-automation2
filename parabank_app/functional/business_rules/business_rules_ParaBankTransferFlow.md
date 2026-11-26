# ParaBank Customer Transfer and Logout Journey  
**Business Rules Document**

## 1. Overview

This document defines the business rules governing the **ParaBank Customer Transfer and Logout Journey**, covering:

- Customer authentication via the Customer Login panel  
- Navigation to account information and the Transfer Funds feature  
- Execution and confirmation of a funds transfer (example: amount “250”)  
- Secure session termination via Logout  

The rules apply only to this end-to-end journey and are intended for both business and technical stakeholders.

---

## 2. Authentication & Session Management Rules

### 1. User Must Be Authenticated Before Accessing Authenticated Features

**Rule ID:** BR-AUTH-001  
**Description:**  
Only authenticated customers may access account-related features, including the Accounts Overview and Transfer Funds pages.

**Validation Logic / Conditions:**

- Condition:  
  - If a user attempts to access any authenticated page (e.g., `/parabank/overview.htm`, `/parabank/transfer.htm`) without a valid authenticated session.
- Logic:  
  - The system checks for a valid authenticated session token or equivalent session indicator.
  - If absent or invalid, the system:
    - Redirects the user to the ParaBank home page (`/parabank/index.htm`).
    - Displays the Customer Login panel.
- Inputs:  
  - Username (e.g., “john”)  
  - Password (e.g., “demo”)

**Impact on User Experience:**

- Users must log in before viewing account balances or initiating transfers.
- Unauthorized users cannot see any account overview or transfer content.
- Users are clearly guided to the login page when authentication is required.

---

### 2. Customer Login Credentials Must Be Valid

**Rule ID:** BR-AUTH-002  
**Description:**  
Login attempts must use valid credentials; invalid credentials are rejected with clear feedback.

**Validation Logic / Conditions:**

- Condition:  
  - User submits the login form from the Customer Login panel with a username and password.
- Logic:  
  - Validate that:
    - Username is provided (non-empty).
    - Password is provided (non-empty).
  - Authenticate against customer records:
    - If username/password pair matches a valid customer (e.g., “john” / “demo”), authentication succeeds.
    - If not, authentication fails.
- On Failure:  
  - The system remains on or returns to the login page (`/parabank/index.htm`).
  - An actionable error message is displayed (e.g., “Invalid username or password. Please try again.”).

**Impact on User Experience:**

- Users receive immediate feedback when credentials are incorrect or missing.
- Prevents unauthorized access to accounts.
- Reduces confusion by clearly indicating that the login attempt failed and what to do next.

---

### 3. Session Must Remain Valid Throughout the Journey

**Rule ID:** BR-SESSION-001  
**Description:**  
The user’s authenticated session must remain valid from login through transfer completion and logout.

**Validation Logic / Conditions:**

- Condition:  
  - User navigates from:
    - Login → Accounts Overview (`/parabank/overview.htm`)  
    - Accounts Overview → Transfer Funds (`/parabank/transfer.htm`)  
    - Transfer Funds → Logout
- Logic:  
  - On each page request within this journey:
    - Verify that the session is active and associated with the authenticated user.
    - If the session is expired, invalid, or terminated:
      - Invalidate any partial operations.
      - Redirect the user to the login page (`/parabank/index.htm`).
      - Require re-authentication before continuing.
- Session Timeout (if applicable):  
  - If a timeout occurs between steps (e.g., before clicking “Transfer” or “Log Out”), the system must treat the session as invalid and enforce re-login.

**Impact on User Experience:**

- Users experience a consistent authenticated journey as long as their session is valid.
- If the session expires, users are safely redirected to login, protecting account data.
- Prevents partial or unintended transfers due to stale sessions.

---

### 4. Post-Logout Access to Authenticated Content Is Prohibited

**Rule ID:** BR-SESSION-002  
**Description:**  
After logout, the user must not be able to access authenticated content (e.g., Accounts Overview, Transfer Funds) without re-authenticating.

**Validation Logic / Conditions:**

- Condition:  
  - User clicks “Log Out” from any authenticated page (e.g., Transfer Funds page).
- Logic:  
  - Terminate the session:
    - Clear or invalidate session identifiers.
  - Redirect the user to the ParaBank home page (`/parabank/index.htm`).
  - If the user attempts to navigate back to authenticated pages (e.g., via browser back button or direct URL):
    - The system checks session validity.
    - If no valid session exists, redirect to login and show the Customer Login panel.
- Post-Logout State:  
  - No account overview or transfer content is displayed.
  - Only public/home page content is visible.

**Impact on User Experience:**

- Users are assured that logging out fully protects their account.
- Attempting to revisit secure pages after logout consistently prompts for login.
- Reduces risk of unauthorized access from shared or public devices.

---

## 3. Customer Login Panel & Home Page Rules

### 5. Customer Login Panel Must Be Visible on Home Page

**Rule ID:** BR-UI-LOGIN-001  
**Description:**  
The Customer Login panel must be clearly visible on the ParaBank home page for unauthenticated users and after logout.

**Validation Logic / Conditions:**

- Condition:  
  - User navigates to `/parabank/index.htm` without a valid authenticated session, or after logout.
- Logic:  
  - Display:
    - Username field.
    - Password field.
    - “Log In” button.
  - Ensure fields are enabled and ready for input.

**Impact on User Experience:**

- Users can immediately identify where to log in.
- After logout, users can easily log back in if needed.

---

### 6. Login Form Inputs Must Be Validated

**Rule ID:** BR-INPUT-LOGIN-001  
**Description:**  
The login form must validate that required fields are provided and properly formatted before processing authentication.

**Validation Logic / Conditions:**

- Required Fields:
  - Username (e.g., “john”).
  - Password (e.g., “demo”).
- Logic:
  - If Username is empty:
    - Reject submission.
    - Display an actionable error message (e.g., “Username is required.”).
  - If Password is empty:
    - Reject submission.
    - Display an actionable error message (e.g., “Password is required.”).
  - Only when both fields are non-empty should authentication be attempted.

**Impact on User Experience:**

- Users receive clear guidance when required login fields are missing.
- Reduces failed login attempts due to incomplete input.
- Ensures a smoother authentication process.

---

## 4. Accounts Overview & Navigation Rules

### 7. Accounts Overview Page Must Be Displayed After Successful Login

**Rule ID:** BR-NAV-OVERVIEW-001  
**Description:**  
Upon successful authentication, the user is directed to the Accounts Overview page to review account balances.

**Validation Logic / Conditions:**

- Condition:  
  - Login form submission is successful.
- Logic:  
  - Redirect the user to `/parabank/overview.htm`.
  - Display:
    - Accounts Overview page content.
    - List of accounts and their balances.
  - Ensure that this page is only accessible with a valid authenticated session (see BR-AUTH-001).

**Impact on User Experience:**

- Users immediately see their account balances after logging in.
- Confirms that login was successful and that they are in a secure, authenticated area.

---

### 8. Transfer Funds Navigation Link Must Be Available from Accounts Overview

**Rule ID:** BR-NAV-TRANSFER-001  
**Description:**  
The Accounts Overview page must provide a navigation link to the Transfer Funds page.

**Validation Logic / Conditions:**

- Condition:  
  - User is on `/parabank/overview.htm` with a valid session.
- Logic:  
  - Display a “Transfer Funds” navigation link.
  - When the user clicks “Transfer Funds”:
    - Navigate to `/parabank/transfer.htm`.
    - Ensure session validity before rendering the Transfer Funds page.

**Impact on User Experience:**

- Users can easily initiate a funds transfer from their account overview.
- Navigation is intuitive and consistent with typical online banking workflows.

---

## 5. Transfer Funds Page & Input Validation Rules

### 9. Transfer Funds Page Requires Authenticated Access

**Rule ID:** BR-TRANSFER-ACCESS-001  
**Description:**  
The Transfer Funds page is accessible only to authenticated users with a valid session.

**Validation Logic / Conditions:**

- Condition:  
  - User navigates to `/parabank/transfer.htm`.
- Logic:  
  - Verify session validity:
    - If valid:
      - Display the Transfer Funds page.
      - Show the Amount input field and “Transfer” button.
    - If invalid:
      - Redirect to `/parabank/index.htm`.
      - Require login.

**Impact on User Experience:**

- Users can only initiate transfers when properly logged in.
- Protects against unauthorized transfer attempts.

---

### 10. Amount Field Is Required for Transfer

**Rule ID:** BR-INPUT-TRANSFER-001  
**Description:**  
The Amount field on the Transfer Funds page is mandatory for executing a transfer.

**Validation Logic / Conditions:**

- Condition:  
  - User submits the transfer form (e.g., clicks “Transfer”) on `/parabank/transfer.htm`.
- Logic:  
  - Validate that:
    - Amount field is present and not empty.
  - If Amount is empty:
    - Reject the transfer request.
    - Display an actionable error message (e.g., “Transfer amount is required.”).
  - If Amount is provided (e.g., “250”):
    - Proceed to further validation (see BR-INPUT-TRANSFER-002).

**Impact on User Experience:**

- Users are prevented from submitting incomplete transfer requests.
- Clear error messages guide users to enter the required amount.

---

### 11. Amount Field Must Be Numeric and Positive

**Rule ID:** BR-INPUT-TRANSFER-002  
**Description:**  
The Amount field must contain a valid numeric value representing a positive transfer amount.

**Validation Logic / Conditions:**

- Condition:  
  - User enters a value in the Amount field and submits the transfer form.
- Logic:  
  - Validate that:
    - The input is numeric (e.g., “250”).
    - The value is greater than zero.
  - If the input is non-numeric (e.g., letters or symbols):
    - Reject the transfer.
    - Display an actionable error message (e.g., “Amount must be a valid number.”).
  - If the value is zero or negative:
    - Reject the transfer.
    - Display an actionable error message (e.g., “Amount must be greater than zero.”).

**Impact on User Experience:**

- Users are prevented from entering invalid or nonsensical transfer amounts.
- Error messages clearly indicate how to correct the input.
- Ensures that transfers are meaningful and consistent with banking expectations.

---

### 12. Transfer Form Submission Must Be Validated Before Processing

**Rule ID:** BR-TRANSFER-VALIDATION-001  
**Description:**  
The transfer form must validate all required inputs and conditions before processing the transfer.

**Validation Logic / Conditions:**

- Condition:  
  - User clicks the “Transfer” button on the Transfer Funds page.
- Logic:  
  - Validate:
    - Session is valid (BR-SESSION-001).
    - Amount field is present and non-empty (BR-INPUT-TRANSFER-001).
    - Amount is numeric and positive (BR-INPUT-TRANSFER-002).
  - If any validation fails:
    - Do not process the transfer.
    - Display specific, actionable error messages corresponding to the failed validation.
  - Only when all validations pass:
    - Submit the transfer form (e.g., `transferForm`).
    - Process the transfer request.

**Impact on User Experience:**

- Users receive immediate, precise feedback when inputs are invalid.
- Reduces errors and prevents unintended transfers.
- Provides confidence that the system checks all necessary conditions before moving funds.

---

## 6. Transfer Execution & Confirmation Rules

### 13. Successful Transfer Must Display “Transfer Complete!” Confirmation

**Rule ID:** BR-TRANSFER-CONFIRM-001  
**Description:**  
Upon successful processing of a transfer, the system must display a clear confirmation message indicating completion.

**Validation Logic / Conditions:**

- Condition:  
  - Transfer form submission passes all validations and the transfer is successfully processed.
- Logic:  
  - Display a confirmation message on the Transfer Funds page with the text:
    - “Transfer Complete!”
  - Ensure the message is clearly visible and associated with the completed transfer action.

**Impact on User Experience:**

- Users receive clear confirmation that their transfer has been completed.
- Reduces uncertainty about whether the transfer was successful.
- Provides a natural end point for the transfer step before logout.

---

### 14. Transfer Confirmation Must Reflect Successful Processing Only

**Rule ID:** BR-TRANSFER-CONFIRM-002  
**Description:**  
The “Transfer Complete!” message must only appear when the transfer has actually been processed successfully.

**Validation Logic / Conditions:**

- Condition:  
  - System determines the outcome of the transfer request.
- Logic:  
  - If transfer processing is successful:
    - Display “Transfer Complete!”.
  - If transfer processing fails (e.g., due to validation, session, or other business constraints):
    - Do not display “Transfer Complete!”.
    - Display an appropriate error or status message indicating failure or required corrective action.

**Impact on User Experience:**

- Users are not misled by false confirmations.
- Clear distinction between successful and failed transfers.
- Encourages trust in the system’s feedback.

---

## 7. Logout & Secure Session Termination Rules

### 15. Logout Control Must Be Available from Authenticated Pages

**Rule ID:** BR-LOGOUT-001  
**Description:**  
Authenticated pages (e.g., Transfer Funds page) must provide a visible “Log Out” link in the left navigation panel.

**Validation Logic / Conditions:**

- Condition:  
  - User is authenticated and viewing an authenticated page (e.g., `/parabank/transfer.htm`).
- Logic:  
  - Display a “Log Out” link in the left navigation panel.
  - Ensure the link is clearly labeled and accessible.

**Impact on User Experience:**

- Users can easily terminate their session at any point in the journey.
- Encourages secure behavior, especially on shared devices.

---

### 16. Logout Must Terminate Session and Redirect to Home Page

**Rule ID:** BR-LOGOUT-002  
**Description:**  
Clicking “Log Out” must terminate the user’s session and return them to the ParaBank home page.

**Validation Logic / Conditions:**

- Condition:  
  - User clicks the “Log Out” link from an authenticated page.
- Logic:  
  - Terminate the current session:
    - Invalidate session identifiers.
  - Navigate to `/parabank/index.htm`.
  - Display:
    - ParaBank home page.
    - Customer Login panel.
  - Ensure that no authenticated content (e.g., Accounts Overview, Transfer Funds) is visible.

**Impact on User Experience:**

- Users see a clear transition from authenticated to unauthenticated state.
- Confirms that logout was successful.
- Protects account information from subsequent access on the same browser session.

---

### 17. Post-Logout Navigation Must Enforce Re-Authentication

**Rule ID:** BR-LOGOUT-003  
**Description:**  
After logout, any attempt to access authenticated pages must require re-authentication.

**Validation Logic / Conditions:**

- Condition:  
  - User attempts to navigate to `/parabank/overview.htm` or `/parabank/transfer.htm` after logging out (e.g., via bookmarks, direct URL, or browser back).
- Logic:  
  - Detect absence of a valid session.
  - Redirect to `/parabank/index.htm`.
  - Display the Customer Login panel.
  - Require valid credentials before granting access.

**Impact on User Experience:**

- Users cannot accidentally or intentionally access secure content after logout.
- Reinforces security expectations and behavior.

---

## 8. Logging & Audit Rules

### 18. Significant Actions Must Be Logged with Actor and Timestamp

**Rule ID:** BR-LOGGING-001  
**Description:**  
Key actions in the transfer and logout journey must be logged, including the actor (user) and timestamp.

**Validation Logic / Conditions:**

- Actions to Log (at minimum):
  - Successful login.
  - Failed login attempts (with reason, excluding sensitive details like raw passwords).
  - Transfer initiation and completion.
  - Logout events.
- Logic:  
  - For each significant action:
    - Record:
      - Actor identifier (e.g., username “john”).
      - Timestamp of the action.
      - Action type (e.g., LOGIN_SUCCESS, LOGIN_FAILURE, TRANSFER_SUBMIT, TRANSFER_SUCCESS, LOGOUT).
      - Relevant contextual details (e.g., transfer amount “250”), excluding sensitive data that should not be stored.
- Logging must not expose sensitive information (e.g., passwords).

**Impact on User Experience:**

- Users indirectly benefit from improved security and traceability.
- In case of disputes or issues, support teams can review logs to understand what occurred.
- Enhances trust in the system’s integrity and auditability.

---

## 9. Error Handling & User Feedback Rules

### 19. Error Messages Must Be Actionable and Clear

**Rule ID:** BR-ERROR-001  
**Description:**  
All error messages presented during the journey must clearly explain the issue and how to resolve it.

**Validation Logic / Conditions:**

- Condition:  
  - Any validation failure or business rule violation occurs (e.g., missing login fields, invalid amount, session expiration).
- Logic:  
  - Display messages that:
    - Identify the specific problem (e.g., “Amount is required.”).
    - Provide guidance on corrective action (e.g., “Please enter a positive numeric amount.”).
  - Avoid generic or ambiguous messages that do not help the user.

**Impact on User Experience:**

- Users can quickly understand and correct errors.
- Reduces frustration and repeated failures.
- Supports a smooth and intuitive journey.

---

### 20. Session Expiration or Invalid Session Must Be Communicated Clearly

**Rule ID:** BR-ERROR-SESSION-001  
**Description:**  
If the session becomes invalid during the journey, the user must be informed and guided to log in again.

**Validation Logic / Conditions:**

- Condition:  
  - Session expires or becomes invalid while the user is:
    - On Accounts Overview.
    - On Transfer Funds.
    - Attempting to submit a transfer.
- Logic:  
  - Redirect to `/parabank/index.htm`.
  - Optionally display a message such as:
    - “Your session has expired. Please log in again.”
  - Require re-authentication before resuming any account-related actions.

**Impact on User Experience:**

- Users understand why they were redirected to login.
- Prevents confusion when actions suddenly fail due to session issues.
- Maintains security while providing clear guidance.

---

## 10. Summary of Rule Groupings

- **Authentication & Session Management:** BR-AUTH-001, BR-AUTH-002, BR-SESSION-001, BR-SESSION-002  
- **Login Panel & Inputs:** BR-UI-LOGIN-001, BR-INPUT-LOGIN-001  
- **Accounts Overview & Navigation:** BR-NAV-OVERVIEW-001, BR-NAV-TRANSFER-001  
- **Transfer Funds Access & Validation:** BR-TRANSFER-ACCESS-001, BR-INPUT-TRANSFER-001, BR-INPUT-TRANSFER-002, BR-TRANSFER-VALIDATION-001  
- **Transfer Execution & Confirmation:** BR-TRANSFER-CONFIRM-001, BR-TRANSFER-CONFIRM-002  
- **Logout & Secure Termination:** BR-LOGOUT-001, BR-LOGOUT-002, BR-LOGOUT-003  
- **Logging & Audit:** BR-LOGGING-001  
- **Error Handling & Feedback:** BR-ERROR-001, BR-ERROR-SESSION-001  

These rules collectively ensure that the **ParaBank Customer Transfer and Logout Journey** is secure, auditable, and user-friendly, from login through transfer completion and secure logout.