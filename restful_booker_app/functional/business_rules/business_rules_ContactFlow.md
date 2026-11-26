# ContactFlow Business Rules Document  
Feature: **ContactFlow**  
Scenario: **User navigates to the hotel website and scrolls to the contact section, submits a contact inquiry, and an admin later accesses the admin panel and logs out.**

---

## 1. Access & Authentication Rules

### 1. User Authentication Requirement

**Rule 1**  
**Rule ID:** CF-AUTH-001  
**Description:** The user must be authenticated to access and use the ContactFlow feature, including viewing and submitting the contact form and navigating to the admin panel.  

**Validation Logic / Conditions:**
- When the user navigates to the hotel website and scrolls to the contact section:
  - System checks if the user session is authenticated.
  - If authenticated: contact section and form are fully accessible.
  - If not authenticated:  
    - User must be redirected to an authentication flow (e.g., login page) or shown an access restriction message.  
    - Contact form submission must be disabled until authentication is completed.
- When the user clicks the **Admin panel** link in the footer:
  - System checks if the user is authenticated.
  - If authenticated: allow navigation to the admin login page.
  - If not authenticated: redirect to authentication flow or show access restriction.

**Impact on User Experience:**
- Authenticated users experience a seamless flow: they can scroll to the contact section, fill in the form, submit inquiries, and access the admin panel link without interruption.
- Unauthenticated users are prevented from submitting inquiries or accessing admin-related functionality until they authenticate, which protects the system from unauthorized use and potential misuse of the contact feature.


### 2. Session Validity Throughout the Flow

**Rule 2**  
**Rule ID:** CF-SESSION-001  
**Description:** The user’s session must remain valid for the entire ContactFlow, from accessing the contact section through inquiry submission and any subsequent navigation to the admin panel and logout.  

**Validation Logic / Conditions:**
- On each significant step in the flow:
  - Scroll to contact section.
  - Click **Submit** on the contact form.
  - Click **Admin panel** footer link.
  - Submit admin login credentials.
  - Access admin rooms overview.
  - Click **Logout**.
- System validates that:
  - The session has not expired.
  - The session has not been invalidated (e.g., due to logout or security event).
- If session is invalid at any step:
  - Prevent the action from completing (e.g., block form submission, block admin access).
  - Redirect user to authentication or show a session timeout message.
  - Do not process contact inquiries or admin actions under an invalid session.

**Impact on User Experience:**
- Users with valid sessions can complete the entire flow without unexpected interruptions.
- If the session expires mid-flow, users receive clear feedback and must re-authenticate, which may require re-entering form data if it was not preserved.
- Ensures that all actions (contact submission and admin operations) are tied to a valid, secure session.


---

## 2. Contact Section & Form Rules

### 3. Contact Section Visibility and Access

**Rule 3**  
**Rule ID:** CF-CONTACT-001  
**Description:** The contact section must be accessible on the main hotel website page (/) once the user is authenticated and scrolls to the appropriate area.  

**Validation Logic / Conditions:**
- When the authenticated user navigates to `/`:
  - Contact section is present and can be reached by scrolling.
- If the user is not authenticated:
  - Contact section must not allow interaction (e.g., form fields disabled or section hidden) until authentication is completed.

**Impact on User Experience:**
- Authenticated users can easily locate and interact with the contact section by scrolling.
- Unauthenticated users are prevented from interacting with the contact form, reinforcing security and access control.


### 4. Name Field Rule

**Rule 4**  
**Rule ID:** CF-CONTACT-NAME-001  
**Description:** The **Name** field is required and must accept text input representing the user’s name.  

**Validation Logic / Conditions:**
- Field type: text.
- Required: user must enter a non-empty value before submission.
- Validation:
  - Must not be blank.
  - May allow standard alphabetic characters, spaces, and common name punctuation (e.g., hyphen, apostrophe).
- Example valid input: `"Jane Doe"`.

**Impact on User Experience:**
- Users must provide their name to submit an inquiry, enabling personalized communication.
- If left blank, the user should see a clear error message and the form must not submit until corrected.


### 5. Email Field Rule

**Rule 5**  
**Rule ID:** CF-CONTACT-EMAIL-001  
**Description:** The **Email** field is required and must contain a valid email address format.  

**Validation Logic / Conditions:**
- Field type: email.
- Required: user must enter a non-empty value before submission.
- Format validation:
  - Must contain `@` and a valid domain structure (e.g., `local-part@domain.tld`).
  - Example valid input: `"jane.doe@example.com"`.
- If invalid format:
  - Form submission must be blocked.
  - User must be prompted to correct the email.

**Impact on User Experience:**
- Ensures that the hotel can respond to inquiries via a valid email address.
- Users receive immediate feedback if they mistype their email, reducing failed communications.


### 6. Phone Field Rule

**Rule 6**  
**Rule ID:** CF-CONTACT-PHONE-001  
**Description:** The **Phone** field is required and must contain a valid telephone number format appropriate for the system’s constraints.  

**Validation Logic / Conditions:**
- Field type: tel.
- Required: user must enter a non-empty value before submission.
- Observed behavior:
  - Initial phone `"1234567890"` was entered and later updated to `"12345678901"`, indicating the system allows at least 11 digits.
- Suggested validation (based on observed flow):
  - Accepts numeric characters only (0–9).
  - Minimum length: 10 digits.
  - Maximum length: at least 11 digits (as `"12345678901"` was accepted).
- Example valid input: `"012345678901"`.

**Impact on User Experience:**
- Users must provide a phone number, enabling alternative contact methods.
- If the phone number does not meet length or format requirements, the user should receive an error and be required to correct it before submission.


### 7. Subject Field Rule

**Rule 7**  
**Rule ID:** CF-CONTACT-SUBJECT-001  
**Description:** The **Subject** field is required and must capture a concise summary of the inquiry.  

**Validation Logic / Conditions:**
- Field type: text.
- Required: user must enter a non-empty value before submission.
- Content:
  - Free-form text describing the inquiry topic.
  - Example valid input: `"Booking Inquiry for Suite"`.

**Impact on User Experience:**
- Users must provide a subject to help the hotel categorize and prioritize inquiries.
- If left blank, the form must not submit and the user should be prompted to enter a subject.


### 8. Description Field Rule

**Rule 8**  
**Rule ID:** CF-CONTACT-DESC-001  
**Description:** The **Description** field is required and must capture detailed information about the user’s inquiry.  

**Validation Logic / Conditions:**
- Field type: textarea.
- Required: user must enter a non-empty value before submission.
- Content:
  - Free-form text, allowing multiple sentences and line breaks.
  - Example valid input:  
    `"Hello, I would like to inquire about suite availability and check-in policies."`

**Impact on User Experience:**
- Users can provide sufficient detail for the hotel to respond accurately.
- If left blank, the form must not submit and the user should be prompted to provide a description.


### 9. Contact Form Submission Rule

**Rule 9**  
**Rule ID:** CF-CONTACT-SUBMIT-001  
**Description:** The contact form can only be submitted when all required fields (Name, Email, Phone, Subject, Description) are valid and the user session is authenticated and valid.  

**Validation Logic / Conditions:**
- Pre-submission checks:
  - User is authenticated (per CF-AUTH-001).
  - Session is valid (per CF-SESSION-001).
  - All required fields are non-empty:
    - Name
    - Email
    - Phone
    - Subject
    - Description
  - Email format is valid (CF-CONTACT-EMAIL-001).
  - Phone format meets defined constraints (CF-CONTACT-PHONE-001).
- If any validation fails:
  - Prevent submission.
  - Display appropriate error messages near the affected fields or as a summary.
- On successful validation:
  - Process the inquiry.
  - Generate a confirmation response.

**Impact on User Experience:**
- Users receive immediate feedback if any field is missing or invalid.
- Ensures that only complete and usable inquiries are submitted, improving response quality and reducing back-and-forth clarification.


### 10. Inquiry Submission Confirmation Rule

**Rule 10**  
**Rule ID:** CF-CONTACT-CONFIRM-001  
**Description:** After a successful contact form submission, the user must receive a clear confirmation that the inquiry has been submitted.  

**Validation Logic / Conditions:**
- After the system successfully processes the form:
  - Display a confirmation message (e.g., “Your inquiry has been submitted”).
  - Optionally include a reference or indication that the hotel will respond via the provided email or phone.
- If processing fails (e.g., server error):
  - Display an error message indicating the submission was not successful.
  - Do not show a success confirmation.

**Impact on User Experience:**
- Users gain confidence that their inquiry has been received.
- Clear distinction between success and failure states reduces confusion and duplicate submissions.


---

## 3. Admin Panel Access & Authentication Rules

### 11. Admin Panel Navigation Rule

**Rule 11**  
**Rule ID:** CF-ADMIN-NAV-001  
**Description:** Authenticated users can navigate to the admin panel via the footer link from the main page.  

**Validation Logic / Conditions:**
- On click of the **Admin panel** footer link:
  - System checks that the user is authenticated (CF-AUTH-001).
  - If authenticated:
    - Navigate to `/admin`.
  - If not authenticated:
    - Redirect to authentication or show an access restriction message.
- Navigation must preserve session validity (CF-SESSION-001).

**Impact on User Experience:**
- Authenticated users can access the admin login page directly from the main site.
- Unauthenticated users are prevented from accessing admin functionality, maintaining security.


### 12. Admin Login Credentials Rule

**Rule 12**  
**Rule ID:** CF-ADMIN-LOGIN-001  
**Description:** Access to the admin portal requires valid admin credentials (username and password).  

**Validation Logic / Conditions:**
- Admin login page `/admin` fields:
  - **Username** (text)
  - **Password** (password)
- Required:
  - Both fields must be non-empty before login submission.
- Credential validation:
  - Submitted username and password must match an authorized admin account (e.g., `"admin"` / `"password"` in the observed scenario).
- If credentials are invalid:
  - Login must be rejected.
  - Display an error message indicating incorrect credentials.
- If credentials are valid:
  - Grant access and navigate to the admin rooms overview page (`/admin/rooms`).

**Impact on User Experience:**
- Admin users must provide correct credentials to access administrative features.
- Incorrect credentials result in clear feedback and no access, protecting the admin area from unauthorized use.


### 13. Admin Rooms Overview Access Rule

**Rule 13**  
**Rule ID:** CF-ADMIN-ROOMS-001  
**Description:** After successful admin login, the admin rooms overview dashboard must be displayed, subject to a valid session.  

**Validation Logic / Conditions:**
- On successful login:
  - System navigates to `/admin/rooms`.
  - Session validity is checked (CF-SESSION-001).
- If session is valid:
  - Display rooms overview dashboard (e.g., with “Loading…” text while data is retrieved).
- If session is invalid:
  - Do not display the dashboard.
  - Redirect to login or show a session timeout message.

**Impact on User Experience:**
- Admin users see the rooms overview dashboard after logging in, enabling them to review room information.
- If the session is invalid, admins are prompted to log in again, ensuring secure access to room data.


### 14. Admin Logout Rule

**Rule 14**  
**Rule ID:** CF-ADMIN-LOGOUT-001  
**Description:** Admin users must be able to terminate their administrative session via the Logout action, which invalidates the session and returns them to the main page.  

**Validation Logic / Conditions:**
- On click of the **Logout** button from `/admin/rooms`:
  - System invalidates the current admin session.
  - User is navigated back to the main page `/`.
- After logout:
  - Admin-specific features must no longer be accessible without re-authentication.
  - Any subsequent attempt to access `/admin` or `/admin/rooms` must require login again.

**Impact on User Experience:**
- Admin users can securely end their session, reducing risk of unauthorized access if the device is shared.
- Returning to the main page provides a clear end to the admin workflow and a consistent starting point for any new actions.


---

## 4. Logging & Audit Rules

### 15. Logging of Significant User Actions

**Rule 15**  
**Rule ID:** CF-LOG-001  
**Description:** Significant actions within the ContactFlow must be logged with the actor (user identity) and timestamp for audit and traceability.  

**Validation Logic / Conditions:**
- Actions to be logged include, at minimum:
  - User authentication events relevant to ContactFlow (login, logout).
  - Access to the contact section (first time per session).
  - Contact form submission attempts:
    - Successful submissions.
    - Failed submissions due to validation errors or session issues.
  - Navigation to the admin panel via the footer link.
  - Admin login attempts:
    - Successful logins.
    - Failed logins due to invalid credentials.
  - Access to the admin rooms overview dashboard.
  - Admin logout action.
- Each log entry must include:
  - Actor identifier (e.g., user ID or admin ID).
  - Timestamp (date and time in a consistent format).
  - Action type (e.g., “CONTACT_SUBMIT_SUCCESS”, “ADMIN_LOGIN_FAILED”).
  - Outcome (success/failure) and, where appropriate, a brief reason (e.g., “invalid email format”, “session expired”).

**Impact on User Experience:**
- Logging is transparent to users and does not directly affect the visible interface.
- Indirectly improves reliability and security by enabling monitoring, troubleshooting, and compliance audits.
- In case of issues (e.g., missing inquiries or unauthorized admin access), logs provide traceability to reconstruct events.


---

## 5. Session & Security Behavior Across the Flow

### 16. Consistent Session Handling Across User and Admin Flows

**Rule 16**  
**Rule ID:** CF-SEC-SESSION-001  
**Description:** The same underlying session validity principles must apply consistently across the user-facing contact section and the admin panel, ensuring secure continuity and separation of privileges.  

**Validation Logic / Conditions:**
- For the main page `/` and contact section:
  - Session must be valid for contact form interaction and submission (CF-SESSION-001).
- For admin pages `/admin` and `/admin/rooms`:
  - Session must be valid and associated with an authenticated admin user for admin operations.
- On logout from admin:
  - Admin session is invalidated.
  - Any subsequent admin access requires re-authentication.
- If session is invalid at any point:
  - Block the relevant action (contact submission or admin access).
  - Provide clear feedback (e.g., session timeout message).

**Impact on User Experience:**
- Users and admins experience predictable behavior regarding session timeouts and logout.
- Reduces risk of unauthorized actions being performed under stale or invalid sessions.
- Ensures that both contact inquiries and admin operations are securely tied to authenticated, valid sessions.


---

## 6. Summary of Rule Groupings

- **Access & Authentication:**  
  - CF-AUTH-001, CF-SESSION-001, CF-ADMIN-NAV-001, CF-ADMIN-LOGIN-001, CF-ADMIN-ROOMS-001, CF-ADMIN-LOGOUT-001, CF-SEC-SESSION-001
- **Contact Form & User Experience:**  
  - CF-CONTACT-001, CF-CONTACT-NAME-001, CF-CONTACT-EMAIL-001, CF-CONTACT-PHONE-001, CF-CONTACT-SUBJECT-001, CF-CONTACT-DESC-001, CF-CONTACT-SUBMIT-001, CF-CONTACT-CONFIRM-001
- **Logging & Audit:**  
  - CF-LOG-001

These rules collectively define the business behavior for the **ContactFlow** feature, covering user access to the contact section, inquiry submission, admin access and logout, and the logging of significant actions with actor and timestamp.