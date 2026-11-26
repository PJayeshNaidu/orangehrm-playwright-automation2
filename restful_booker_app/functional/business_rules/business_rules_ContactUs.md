# Business Rules Document  
**Feature:** ContactUs – User navigates to the hotel website and scrolls to the contact section  

---

## 1. Authentication & Session Management Rules

### 1. User Authentication Requirement  
**Rule ID:** BR-AUTH-01  
**Description:** The user must be authenticated to access and use the ContactUs feature, including viewing and submitting the contact form.  

**Validation Logic / Conditions:**  
- Before displaying the contact section and form fields, the system must verify that:  
  - The user has an active authenticated session.  
  - Authentication status is valid for the current user context.  
- If the user is not authenticated:  
  - The contact section and form must not be usable for submission.  
  - The system must either:  
    - Redirect the user to an authentication flow, or  
    - Display a clear message indicating that login is required to submit an inquiry.  

**Impact on User Experience:**  
- Authenticated users can view and submit the contact form without interruption.  
- Unauthenticated users are prevented from submitting inquiries and are guided to authenticate first.  
- Reduces anonymous or spam submissions and ensures inquiries are associated with a known user account.

---

### 2. Session Validity Throughout Contact Flow  
**Rule ID:** BR-SESSION-01  
**Description:** The user’s session must remain valid for the entire ContactUs flow, from navigating to the contact section through inquiry submission and confirmation.  

**Validation Logic / Conditions:**  
- On navigation to the contact section:  
  - Verify that the session is active and not expired.  
- On form submission (Submit button click):  
  - Re-validate session status immediately before processing the inquiry.  
- If the session expires or becomes invalid at any point during the flow:  
  - The submission must be blocked.  
  - The user must be informed that the session has expired and prompted to re-authenticate.  
  - No partial or orphaned inquiry records should be created.  

**Impact on User Experience:**  
- Ensures that users do not unknowingly submit inquiries under an invalid session.  
- Users may need to log in again if they take too long before submitting the form.  
- Protects data integrity by ensuring all inquiries are tied to valid sessions and authenticated users.

---

### 3. Logging of Significant Actions  
**Rule ID:** BR-LOG-01  
**Description:** Significant actions in the ContactUs flow must be logged with the actor (user identity) and timestamp.  

**Validation Logic / Conditions:**  
- At minimum, the following actions must be logged:  
  1. Display of the contact section to an authenticated user.  
  2. Submission attempt of the contact form (including success or failure).  
  3. Successful inquiry submission and confirmation.  
- Each log entry must include:  
  - Authenticated user identifier (e.g., user ID or username).  
  - Timestamp in a consistent, auditable format.  
  - Action type (e.g., “CONTACT_FORM_VIEWED”, “CONTACT_FORM_SUBMITTED”, “CONTACT_FORM_SUBMISSION_FAILED”).  
  - Relevant metadata (e.g., submission outcome, validation errors).  

**Impact on User Experience:**  
- No direct visible impact; logging is transparent to the user.  
- Enables support and operations teams to trace inquiries and troubleshoot issues.  
- Supports compliance, auditability, and monitoring of ContactUs usage.

---

## 2. Contact Form Input & Validation Rules

### 4. Name Field Requirements  
**Rule ID:** BR-FORM-01  
**Description:** The Name field is required and must contain a valid textual name.  

**Validation Logic / Conditions:**  
- Field: Name (text)  
- Required: Yes  
- Validation conditions:  
  - Must not be empty or whitespace-only.  
  - Must meet minimum length (e.g., ≥ 2 characters).  
  - Should contain alphabetic characters; excessive special characters or numeric-only values should be rejected.  
- On validation failure:  
  - Prevent form submission.  
  - Display a clear error message indicating that Name is required and must be valid.  

**Impact on User Experience:**  
- Users must provide a recognizable name (e.g., “Jane Doe”) before submitting.  
- Immediate feedback if the Name field is missing or invalid, guiding correction.

---

### 5. Email Field Requirements  
**Rule ID:** BR-FORM-02  
**Description:** The Email field is required and must contain a valid email address format.  

**Validation Logic / Conditions:**  
- Field: Email (text)  
- Required: Yes  
- Validation conditions:  
  - Must not be empty.  
  - Must match standard email format (e.g., `local-part@domain.tld`).  
  - Reject clearly invalid formats (missing “@”, missing domain, invalid characters).  
- On validation failure:  
  - Prevent form submission.  
  - Display an error message indicating that a valid email address is required.  

**Impact on User Experience:**  
- Users must enter a valid email (e.g., `jane.doe@example.com`) to ensure they can receive responses.  
- Invalid emails result in immediate error feedback, reducing failed contact attempts.

---

### 6. Phone Field Requirements  
**Rule ID:** BR-FORM-03  
**Description:** The Phone field is required and must contain a valid phone number in an accepted format.  

**Validation Logic / Conditions:**  
- Field: Phone (text)  
- Required: Yes  
- Validation conditions:  
  - Must not be empty.  
  - Must contain only digits and permitted symbols (e.g., `+`, spaces, hyphens) according to hotel policy.  
  - Must meet minimum and maximum length constraints (e.g., 7–15 digits).  
  - Example valid input: `012345678901`.  
- On validation failure:  
  - Prevent form submission.  
  - Display an error message indicating that a valid phone number is required.  

**Impact on User Experience:**  
- Users must provide a reachable phone number for follow-up.  
- Incorrect or malformed phone entries trigger validation errors, prompting correction.

---

### 7. Subject Field Requirements  
**Rule ID:** BR-FORM-04  
**Description:** The Subject field is required and must succinctly describe the inquiry topic.  

**Validation Logic / Conditions:**  
- Field: Subject (text)  
- Required: Yes  
- Validation conditions:  
  - Must not be empty.  
  - Must meet minimum length (e.g., ≥ 5 characters) to avoid overly vague subjects.  
  - Should be free of prohibited content (e.g., offensive language) if content filters are applied.  
- On validation failure:  
  - Prevent form submission.  
  - Display an error message indicating that Subject is required and must be descriptive.  

**Impact on User Experience:**  
- Users must provide a meaningful subject (e.g., “Booking Inquiry for Suite”).  
- Helps staff quickly understand and route inquiries.

---

### 8. Description Field Requirements  
**Rule ID:** BR-FORM-05  
**Description:** The Description field is required and must contain a clear explanation of the inquiry.  

**Validation Logic / Conditions:**  
- Field: Description (text / textarea)  
- Required: Yes  
- Validation conditions:  
  - Must not be empty.  
  - Must meet minimum length (e.g., ≥ 20 characters) to ensure sufficient detail.  
  - May have a maximum length to prevent excessively long submissions.  
  - Should be checked for prohibited content if applicable.  
- On validation failure:  
  - Prevent form submission.  
  - Display an error message indicating that a detailed description is required.  

**Impact on User Experience:**  
- Users must provide enough information for staff to respond effectively (e.g., “Hello, I would like to inquire about suite availability and check-in policies.”).  
- Insufficient or empty descriptions result in validation errors, prompting more detail.

---

### 9. Submit Action & Form-Level Validation  
**Rule ID:** BR-FORM-06  
**Description:** The Submit button must trigger full form validation and only allow submission when all required fields are valid and the session is authenticated and active.  

**Validation Logic / Conditions:**  
- On clicking the Submit button:  
  - Verify user authentication (BR-AUTH-01).  
  - Verify session validity (BR-SESSION-01).  
  - Validate all required fields: Name, Email, Phone, Subject, Description (BR-FORM-01 to BR-FORM-05).  
- Submission is allowed only if:  
  - All field validations pass.  
  - Session is valid and user is authenticated.  
- On any validation failure:  
  - Do not send or record the inquiry.  
  - Display field-specific error messages and, if applicable, a general message summarizing issues.  

**Impact on User Experience:**  
- Users receive immediate feedback on any missing or invalid information.  
- Prevents incomplete or invalid inquiries from being submitted.  
- Ensures that successful submissions are reliable and actionable.

---

### 10. Inquiry Submission Confirmation  
**Rule ID:** BR-FORM-07  
**Description:** After a successful inquiry submission, the user must receive a clear confirmation that the inquiry has been submitted.  

**Validation Logic / Conditions:**  
- Conditions for success:  
  - All validations pass.  
  - Inquiry data is accepted and stored by the system.  
- On success:  
  - Display a confirmation message (e.g., “Your inquiry has been submitted successfully.”).  
  - Optionally, display a reference identifier or summary of the submitted details.  
- On failure (e.g., system error after validation):  
  - Display an error message indicating that the inquiry could not be submitted.  
  - Do not show a success confirmation.  

**Impact on User Experience:**  
- Users have clear assurance that their inquiry has been received.  
- In case of errors, users are informed and can retry or contact the hotel via alternative channels.

---

### 11. Logging of Inquiry Submission  
**Rule ID:** BR-LOG-02  
**Description:** Each successful inquiry submission must be logged with full context, including actor and timestamp.  

**Validation Logic / Conditions:**  
- On successful submission:  
  - Create a log entry containing:  
    - Authenticated user identifier.  
    - Timestamp of submission.  
    - Action type (e.g., “CONTACT_INQUIRY_SUBMITTED”).  
    - Key inquiry metadata (e.g., subject, non-sensitive summary).  
- On failed submission attempts (e.g., due to validation or system errors):  
  - Log the failure with reason codes and timestamp.  

**Impact on User Experience:**  
- No direct visible impact; logging is internal.  
- Enables support teams to trace inquiries and confirm whether a user’s submission was received.

---

## 3. Navigation to Admin Panel (Within ContactUs Context)

> Note: The following rules apply only as they relate to the user’s ability to navigate from the ContactUs context to the Admin panel via the footer link. Administrative functionality beyond this navigation is out of scope for the ContactUs feature.

### 12. Access to Admin Panel Link  
**Rule ID:** BR-NAV-01  
**Description:** The Admin panel link in the footer must be accessible only in accordance with authentication and session policies.  

**Validation Logic / Conditions:**  
- When the user is authenticated and has a valid session:  
  - The “Admin panel” footer link may be displayed according to role or permissions.  
- If the user is not authorized for admin access:  
  - Clicking the link must not grant administrative capabilities.  
  - The system may redirect to an appropriate page (e.g., admin login or access denied).  

**Impact on User Experience:**  
- Authenticated users with appropriate rights can navigate from the main page (including after using ContactUs) to the admin login page.  
- Non-admin users are prevented from accessing administrative functions, maintaining security.

---

### 13. Logging Navigation to Admin Panel  
**Rule ID:** BR-LOG-03  
**Description:** Navigation from the main page (including after ContactUs usage) to the Admin panel must be logged with actor and timestamp.  

**Validation Logic / Conditions:**  
- On clicking the “Admin panel” footer link:  
  - Log the navigation event with:  
    - Authenticated user identifier (if available).  
    - Timestamp.  
    - Action type (e.g., “ADMIN_PANEL_NAVIGATED_FROM_MAIN”).  

**Impact on User Experience:**  
- No visible change; logging is transparent.  
- Supports auditability of transitions from customer-facing features to administrative areas.

---

## 4. Administrative Session (Contextual to ContactUs Flow)

> Note: The following rules are included only to the extent they relate to session and logging behavior observed after the ContactUs flow. Detailed admin functionality (e.g., room management) is out of scope for the ContactUs feature.

### 14. Admin Authentication Requirement  
**Rule ID:** BR-ADMIN-01  
**Description:** Access to the admin rooms overview dashboard requires successful admin authentication.  

**Validation Logic / Conditions:**  
- On the admin login page:  
  - Require username and password fields.  
  - Validate credentials against authorized admin accounts.  
- Failed login attempts (e.g., incorrect password such as “passwrod”):  
  - Must not grant access to admin pages.  
  - Should display an error message indicating invalid credentials.  
  - Must be logged with actor (if identifiable) and timestamp.  
- Successful login (e.g., with username “admin” and correct password “password”):  
  - Grants access to the admin rooms overview dashboard.  

**Impact on User Experience:**  
- Admin users must enter correct credentials to access the dashboard.  
- Incorrect credentials result in clear error feedback and no access.  
- Protects administrative functions from unauthorized use.

---

### 15. Admin Session Validity & Logout  
**Rule ID:** BR-ADMIN-02  
**Description:** The admin session must remain valid while viewing the rooms overview dashboard and must be terminable via Logout.  

**Validation Logic / Conditions:**  
- After successful admin login:  
  - Maintain a valid admin session while the user is on admin pages (e.g., rooms overview).  
- On clicking the Logout button:  
  - Immediately terminate the admin session.  
  - Redirect the user back to the main page (e.g., `/`).  
  - Log the logout event with actor and timestamp.  

**Impact on User Experience:**  
- Admin users can securely end their session and return to the main site.  
- Prevents continued admin access after logout, enhancing security.  
- Ensures clear separation between administrative and customer-facing activities.

---

### 16. Logging of Admin Authentication and Dashboard Access  
**Rule ID:** BR-LOG-04  
**Description:** Admin login attempts and access to the rooms overview dashboard must be logged with actor and timestamp.  

**Validation Logic / Conditions:**  
- For each admin login attempt:  
  - Log username used, timestamp, and outcome (success/failure).  
- On successful login and navigation to the rooms overview dashboard:  
  - Log the event with admin identifier and timestamp.  
- On logout:  
  - Log the event with admin identifier and timestamp.  

**Impact on User Experience:**  
- No visible impact; logging is internal.  
- Provides traceability for administrative access following the ContactUs flow.  

---

## 5. Summary of Key Constraints

1. **Authentication Required:**  
   - Users must be authenticated to access and submit the ContactUs form (BR-AUTH-01).  

2. **Session Integrity:**  
   - Session must remain valid throughout the ContactUs flow and any subsequent navigation to admin areas (BR-SESSION-01, BR-ADMIN-02).  

3. **Mandatory Fields:**  
   - Name, Email, Phone, Subject, and Description are required and must pass validation before submission (BR-FORM-01 to BR-FORM-05).  

4. **Controlled Submission:**  
   - The Submit action is allowed only when all validations and session checks pass (BR-FORM-06).  

5. **User Feedback:**  
   - Clear confirmation on successful inquiry submission; clear error messages on validation or system failures (BR-FORM-07).  

6. **Comprehensive Logging:**  
   - Significant actions (viewing contact section, submitting inquiries, navigating to admin, admin login/logout) must be logged with actor and timestamp (BR-LOG-01 to BR-LOG-04).  

This set of business rules ensures that the ContactUs feature operates securely, reliably, and transparently for both hotel guests and administrative staff, while maintaining strong auditability and data integrity.