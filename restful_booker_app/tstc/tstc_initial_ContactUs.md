Hotel Website Contact Inquiry and Admin Rooms Overview Access

@scenario_end_to_end_authenticated_contact_inquiry_and_admin_rooms_access_rule_br_auth_01_br_session_01_br_form_06_br_admin_01
Test Scenario: End-to-end authenticated contact inquiry and admin rooms access (Rule: BR-AUTH-01, BR-SESSION-01, BR-FORM-06, BR-ADMIN-01)
   As a GUEST_USER I want to Submits a booking inquiry and then accesses the admin rooms overview after authenticating as admin so that Ensures the full flow from contact form usage through admin dashboard access works under authentication and session rules
   - Given the guest user navigates to the hotel website landing page at "/"
      - System loads homepage at path "/" (S1)
      - Guest user session is initialized and ready for authentication checks (BR-SESSION-01)
   - When the guest user scrolls down the page to reach the contact section
      - Contact section becomes visible in the viewport when scrolling (D1 Yes, S2)
      - System logs contact section view for authenticated user when applicable (BR-LOG-01)
   - Then the system verifies the user is authenticated before displaying the contact form fields
      - Contact form is only usable when an authenticated session is present (BR-AUTH-01)
      - If authenticated, contact form fields Name, Email, Phone, Subject, Description are rendered (S3)
   - When the guest user enters "Jane Doe" into the Name field in the contact form
      - Name field contains "Jane Doe" after input (BR-FORM-01)
      - Name value passes non-empty and minimum length validation (BR-FORM-01)
   - When the guest user enters "jane.doe@example.com" into the Email field in the contact form
      - Email field contains "jane.doe@example.com" after input (BR-FORM-02)
      - Email value matches valid email format and passes validation (BR-FORM-02)
   - When the guest user enters "012345678901" into the Phone field in the contact form
      - Phone field contains "012345678901" after input (BR-FORM-03)
      - Phone value meets digit and length constraints and passes validation (BR-FORM-03)
   - When the guest user enters "Booking Inquiry for Suite" into the Subject field in the contact form
      - Subject field contains "Booking Inquiry for Suite" after input (BR-FORM-04)
      - Subject value meets minimum length and required constraints (BR-FORM-04)
   - When the guest user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field in the contact form
      - Description field contains "Hello, I would like to inquire about suite availability and check-in policies." after input (BR-FORM-05)
      - Description value meets minimum length and required constraints (BR-FORM-05)
   - When the guest user clicks the "Submit" button to send the contact inquiry
      - Submit action triggers full form validation and session checks before processing (BR-FORM-06, BR-SESSION-01)
      - System logs submission attempt with actor and timestamp (BR-LOG-01, BR-LOG-02)
   - Then the system confirms successful inquiry submission and displays a confirmation message to the guest user
      - A confirmation message is displayed indicating the inquiry was submitted successfully (BR-FORM-07)
      - Successful submission is logged with action type "CONTACT_INQUIRY_SUBMITTED" and metadata (BR-LOG-02)
   - When the guest user clicks the "Admin panel" link in the footer to navigate to the admin login page
      - Clicking "Admin panel" navigates the user to "/admin" (BR-NAV-01)
      - Navigation event to admin panel is logged with actor and timestamp (BR-LOG-03)
   - Then the system loads the admin login page at "/admin" showing Username and Password fields
      - Admin login page at "/admin" displays Username and Password inputs and Login button (BR-ADMIN-01)
      - Guest user is not yet granted access to "/admin/rooms" before successful authentication (BR-ADMIN-01)
   - When the admin user enters "admin" into the Username field on the admin login form
      - Username field contains "admin" after input on "/admin"
      - Entered username is used in subsequent authentication and logging (BR-ADMIN-01, BR-LOG-04)
   - When the admin user enters "passwrod" as an incorrect password into the Password field and clicks the "Login" button
      - Submitting username "admin" with password "passwrod" does not navigate to "/admin/rooms" (BR-ADMIN-01)
      - Failed login attempt is logged with outcome failure and timestamp (BR-LOG-04)
   - When the admin user corrects the Password field to "password" and clicks the "Login" button again
      - Submitting username "admin" with password "password" results in successful authentication (BR-ADMIN-01)
      - Successful login is logged with outcome success and timestamp (BR-LOG-04)
   - Then the system navigates the authenticated admin user to the rooms overview dashboard at "/admin/rooms"
      - After successful login, the current page path is "/admin/rooms" and dashboard content begins loading (BR-ADMIN-01)
      - Admin session is active and valid while viewing the rooms overview (BR-ADMIN-02)
   - Then the admin user verifies that the rooms overview dashboard with fields roomname, type, accessible, roomprice, and featurecheck is displayed
      - Fields roomname, type, accessible, roomprice, and featurecheck are present on "/admin/rooms" after loading
      - Any transient "Loading..." state resolves to show the rooms overview data
   - When the admin user clicks the "Logout" button on the rooms overview dashboard
      - Clicking Logout terminates the admin session and triggers redirect (BR-ADMIN-02)
      - Logout event is logged with admin identifier and timestamp (BR-LOG-04)
   - Then the system redirects the user back to the landing page at "/" after logout
      - After logout, the current page path is "/" and admin session is no longer valid (BR-ADMIN-02)
      - Accessing "/admin/rooms" again would require re-authentication

@scenario_contact_section_visibility_and_loading_in_viewport_rule_br_session_01_br_log_01
Test Scenario: Contact section visibility and loading in viewport (Rule: BR-SESSION-01, BR-LOG-01)
   As a GUEST_USER I want to Scrolls the homepage until the contact section is visible and fully loaded so that Verifies that the contact section appears correctly in the viewport under a valid session and is logged
   - Given the guest user is on the homepage at "/" with an active session
      - Homepage at "/" is loaded and session is active (BR-SESSION-01)
      - System is ready to render the contact section when scrolled into view
   - When the guest user scrolls down the page towards the contact section
      - Contact section becomes visible when it enters the viewport (D1 Yes, S2)
      - System logs that the contact section was displayed to the authenticated user (BR-LOG-01)
   - Then the system ensures the contact section is fully loaded with all form fields visible
      - Contact section is fully rendered with Name, Email, Phone, Subject, and Description fields (D2 Yes, S3)
      - No partial loading state remains when the section is in viewport

@scenario_contact_form_valid_submission_with_all_required_fields_rule_br_form_01_to_br_form_06
Test Scenario: Contact form valid submission with all required fields (Rule: BR-FORM-01 to BR-FORM-06)
   As a GUEST_USER I want to Fills all required contact form fields with valid data and submits so that Ensures that a fully valid contact form passes field-level and form-level validation and submits successfully
   - Given the authenticated guest user views the contact form on "/" with all fields visible
      - Contact form fields Name, Email, Phone, Subject, Description are visible and enabled (BR-AUTH-01)
      - Session is valid at the time of viewing the contact form (BR-SESSION-01)
   - When the guest user enters "Jane Doe" into the Name field
      - Name field contains "Jane Doe" and is non-empty (BR-FORM-01)
      - Name passes minimum length and character validation (BR-FORM-01)
   - When the guest user enters "jane.doe@example.com" into the Email field
      - Email field contains "jane.doe@example.com" and is non-empty (BR-FORM-02)
      - Email matches standard email format and passes validation (BR-FORM-02)
   - When the guest user enters "012345678901" into the Phone field
      - Phone field contains "012345678901" and is non-empty (BR-FORM-03)
      - Phone meets numeric and length constraints and passes validation (BR-FORM-03)
   - When the guest user enters "Booking Inquiry for Suite" into the Subject field
      - Subject field contains "Booking Inquiry for Suite" and is non-empty (BR-FORM-04)
      - Subject meets minimum length and descriptive requirements (BR-FORM-04)
   - When the guest user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field
      - Description field contains "Hello, I would like to inquire about suite availability and check-in policies." and is non-empty (BR-FORM-05)
      - Description meets minimum length and detail requirements (BR-FORM-05)
   - When the guest user clicks the "Submit" button to validate and send the form
      - Form-level validation runs and all fields pass without errors (BR-FORM-06)
      - Submission is allowed because session is authenticated and active (BR-AUTH-01, BR-SESSION-01, BR-FORM-06)
   - Then the system displays a success confirmation message for the inquiry submission
      - A clear confirmation message is shown indicating successful inquiry submission (BR-FORM-07)
      - Successful submission is logged with action type "CONTACT_INQUIRY_SUBMITTED" and metadata (BR-LOG-02)

@scenario_contact_form_blocked_when_name_field_is_invalid_rule_br_form_01_br_form_06
Test Scenario: Contact form blocked when Name field is invalid (Rule: BR-FORM-01, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Name value so that Verifies that invalid Name input prevents submission and shows an error message
   - Given the authenticated guest user views the contact form on "/"
      - Contact form is visible and session is valid (BR-AUTH-01, BR-SESSION-01)
      - Name field is required for submission (BR-FORM-01)
   - When the guest user leaves the Name field empty and fills all other fields with valid values
      - Name field is empty or whitespace-only at the time of submission (BR-FORM-01)
      - Other fields Email, Phone, Subject, Description contain valid values
   - When the guest user clicks the "Submit" button with the Name field invalid
      - Form submission is blocked due to Name validation failure (BR-FORM-01, BR-FORM-06)
      - An error message is displayed indicating Name is required and must be valid (BR-FORM-01)

@scenario_contact_form_blocked_when_email_field_is_invalid_rule_br_form_02_br_form_06
Test Scenario: Contact form blocked when Email field is invalid (Rule: BR-FORM-02, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Email value so that Ensures invalid email format prevents submission and shows an appropriate error
   - Given the authenticated guest user views the contact form on "/"
      - Contact form is visible and session is valid (BR-AUTH-01, BR-SESSION-01)
      - Email field is required for submission (BR-FORM-02)
   - When the guest user enters an invalid email format into the Email field while other fields are valid
      - Email field contains a value that does not match standard email format (BR-FORM-02)
      - Other fields Name, Phone, Subject, Description contain valid values
   - When the guest user clicks the "Submit" button with the invalid Email value
      - Form submission is blocked due to Email validation failure (BR-FORM-02, BR-FORM-06)
      - An error message is displayed indicating a valid email address is required (BR-FORM-02)

@scenario_contact_form_blocked_when_phone_field_is_invalid_rule_br_form_03_br_form_06
Test Scenario: Contact form blocked when Phone field is invalid (Rule: BR-FORM-03, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Phone value so that Verifies that malformed phone numbers prevent submission and trigger an error message
   - Given the authenticated guest user views the contact form on "/"
      - Contact form is visible and session is valid (BR-AUTH-01, BR-SESSION-01)
      - Phone field is required for submission (BR-FORM-03)
   - When the guest user enters an invalid phone number into the Phone field while other fields are valid
      - Phone field contains a value that violates digit or length constraints (BR-FORM-03)
      - Other fields Name, Email, Subject, Description contain valid values
   - When the guest user clicks the "Submit" button with the invalid Phone value
      - Form submission is blocked due to Phone validation failure (BR-FORM-03, BR-FORM-06)
      - An error message is displayed indicating a valid phone number is required (BR-FORM-03)

@scenario_contact_form_blocked_when_subject_field_is_invalid_rule_br_form_04_br_form_06
Test Scenario: Contact form blocked when Subject field is invalid (Rule: BR-FORM-04, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Subject value so that Ensures that missing or too-short subject values prevent submission and show an error
   - Given the authenticated guest user views the contact form on "/"
      - Contact form is visible and session is valid (BR-AUTH-01, BR-SESSION-01)
      - Subject field is required for submission (BR-FORM-04)
   - When the guest user enters an insufficient subject into the Subject field while other fields are valid
      - Subject field contains a value below the minimum length requirement (BR-FORM-04)
      - Other fields Name, Email, Phone, Description contain valid values
   - When the guest user clicks the "Submit" button with the invalid Subject value
      - Form submission is blocked due to Subject validation failure (BR-FORM-04, BR-FORM-06)
      - An error message is displayed indicating Subject is required and must be descriptive (BR-FORM-04)

@scenario_contact_form_blocked_when_description_field_is_invalid_rule_br_form_05_br_form_06
Test Scenario: Contact form blocked when Description field is invalid (Rule: BR-FORM-05, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Description value so that Verifies that missing or too-short descriptions prevent submission and show an error
   - Given the authenticated guest user views the contact form on "/"
      - Contact form is visible and session is valid (BR-AUTH-01, BR-SESSION-01)
      - Description field is required for submission (BR-FORM-05)
   - When the guest user enters an insufficient description into the Description field while other fields are valid
      - Description field contains a value below the minimum length requirement (BR-FORM-05)
      - Other fields Name, Email, Phone, Subject contain valid values
   - When the guest user clicks the "Submit" button with the invalid Description value
      - Form submission is blocked due to Description validation failure (BR-FORM-05, BR-FORM-06)
      - An error message is displayed indicating a detailed description is required (BR-FORM-05)

@scenario_contact_form_submission_blocked_when_session_expires_before_submit_rule_br_session_01_br_form_06
Test Scenario: Contact form submission blocked when session expires before submit (Rule: BR-SESSION-01, BR-FORM-06)
   As a GUEST_USER I want to Fills the contact form but attempts submission after the session has expired so that Ensures that an expired session blocks inquiry submission and informs the user
   - Given the guest user initially has an active session and views the contact form on "/"
      - Contact form is visible under an active session (BR-SESSION-01)
      - User can fill fields while session is active
   - When the guest user fills all contact form fields with valid values but the session expires before clicking "Submit"
      - Session state transitions to expired before Submit is clicked (BR-SESSION-01)
      - Form fields retain the entered values at the time of expiry
   - When the guest user clicks the "Submit" button after the session has expired
      - Submission is blocked due to invalid session and no inquiry record is created (BR-SESSION-01, BR-FORM-06)
      - User is informed that the session has expired and prompted to re-authenticate (BR-SESSION-01)

@scenario_unauthenticated_user_blocked_from_using_contact_form_rule_br_auth_01
Test Scenario: Unauthenticated user blocked from using contact form (Rule: BR-AUTH-01)
   As a GUEST_USER I want to Accesses the homepage without authentication and attempts to use the contact form so that Verifies that unauthenticated users cannot submit inquiries and are guided to authenticate
   - Given the guest user navigates to the homepage at "/" without an authenticated session
      - System detects that the user is unauthenticated (BR-AUTH-01)
      - Homepage loads but contact form submission is restricted for unauthenticated users (BR-AUTH-01)
   - When the unauthenticated user scrolls to the contact section and attempts to interact with the contact form
      - Contact section indicates that login is required to submit an inquiry (BR-AUTH-01)
      - Submit action is disabled or redirects to an authentication flow for unauthenticated users (BR-AUTH-01)

@scenario_navigation_to_admin_panel_from_homepage_and_access_control_rule_br_nav_01_br_log_03
Test Scenario: Navigation to admin panel from homepage and access control (Rule: BR-NAV-01, BR-LOG-03)
   As a GUEST_USER I want to Uses the footer link to navigate to the admin panel from the homepage so that Ensures that the admin panel link navigates correctly and does not grant admin access without authentication
   - Given the guest user is on the homepage at "/" and can see the footer
      - Footer contains the "Admin panel" link when appropriate (BR-NAV-01)
      - User is not yet authenticated as admin
   - When the guest user clicks the "Admin panel" link in the footer
      - System navigates to the admin login page at "/admin" (BR-NAV-01)
      - Navigation event is logged with action type "ADMIN_PANEL_NAVIGATED_FROM_MAIN" (BR-LOG-03)
   - Then the admin login page at "/admin" is displayed instead of the rooms overview dashboard
      - Page "/admin" shows login form and does not show "/admin/rooms" content (BR-NAV-01, BR-ADMIN-01)
      - Guest user cannot access admin rooms overview without successful admin authentication (BR-ADMIN-01)

@scenario_admin_login_failure_with_incorrect_password_rule_br_admin_01_br_log_04
Test Scenario: Admin login failure with incorrect password (Rule: BR-ADMIN-01, BR-LOG-04)
   As a ADMIN_USER I want to Attempts to log in to the admin portal with an incorrect password so that Verifies that invalid admin credentials do not grant access and produce an error
   - Given the admin user is on the admin login page at "/admin"
      - Admin login form with Username and Password fields is visible on "/admin" (BR-ADMIN-01)
      - Admin rooms overview at "/admin/rooms" is not accessible before login (BR-ADMIN-01)
   - When the admin user enters "admin" into the Username field and "passwrod" into the Password field
      - Username field contains "admin" and Password field contains "passwrod" before submission
      - Credentials are prepared for authentication attempt (BR-ADMIN-01)
   - When the admin user clicks the "Login" button with the incorrect password
      - Login attempt fails and user remains on "/admin" without access to "/admin/rooms" (BR-ADMIN-01)
      - Failed login attempt is logged with outcome failure and timestamp (BR-LOG-04)

@scenario_admin_login_success_with_correct_credentials_and_rooms_overview_access_rule_br_admin_01_br_log_04
Test Scenario: Admin login success with correct credentials and rooms overview access (Rule: BR-ADMIN-01, BR-LOG-04)
   As a ADMIN_USER I want to Logs in to the admin portal with valid credentials and accesses the rooms overview dashboard so that Ensures that correct admin credentials grant access to the rooms overview dashboard
   - Given the admin user is on the admin login page at "/admin" after a failed attempt
      - Admin login form is still visible on "/admin" after previous failure (BR-ADMIN-01)
      - Admin rooms overview is still inaccessible before successful login (BR-ADMIN-01)
   - When the admin user enters "admin" into the Username field and "password" into the Password field
      - Username field contains "admin" and Password field contains "password" before submission
      - Credentials match an authorized admin account (BR-ADMIN-01)
   - When the admin user clicks the "Login" button with the correct credentials
      - Login attempt succeeds and user is navigated to "/admin/rooms" (BR-ADMIN-01)
      - Successful login is logged with outcome success and timestamp (BR-LOG-04)
   - Then the admin rooms overview dashboard at "/admin/rooms" is displayed
      - Page "/admin/rooms" loads and shows rooms overview content (BR-ADMIN-01)
      - Admin session is active while viewing the rooms overview (BR-ADMIN-02)

@scenario_rooms_overview_dashboard_fields_presence_and_loading_state
Test Scenario: Rooms overview dashboard fields presence and loading state
   As a ADMIN_USER I want to Views the rooms overview dashboard after login so that Verifies that the rooms overview dashboard fields and loading behavior are correct
   - Given the admin user is authenticated and on the rooms overview dashboard at "/admin/rooms"
      - Admin session is valid while on "/admin/rooms" (BR-ADMIN-02)
      - Initial "Loading..." text may be visible during data fetch
   - Then the admin user sees the fields roomname, type, accessible, roomprice, and featurecheck on the dashboard
      - Fields roomname, type, accessible, roomprice, and featurecheck are present and rendered
      - Any "Loading..." state is replaced by actual room data once loaded

@scenario_admin_logout_terminates_session_and_redirects_to_homepage_rule_br_admin_02_br_log_04
Test Scenario: Admin logout terminates session and redirects to homepage (Rule: BR-ADMIN-02, BR-LOG-04)
   As a ADMIN_USER I want to Clicks Logout from the rooms overview dashboard so that Ensures that logout ends the admin session and returns the user to the public homepage
   - Given the admin user is on the rooms overview dashboard at "/admin/rooms" with an active admin session
      - Admin session is active prior to logout (BR-ADMIN-02)
      - Logout control is visible on the dashboard
   - When the admin user clicks the "Logout" button
      - Admin session is terminated immediately upon logout (BR-ADMIN-02)
      - Logout event is logged with admin identifier and timestamp (BR-LOG-04)
   - Then the system redirects the user to the homepage at "/" after logout
      - Current page path is "/" after logout (BR-ADMIN-02)
      - Admin rooms overview cannot be accessed without re-authentication after logout
Roles (reused across scenarios):
- GUEST_USER: Unauthenticated or non-admin user who can view the public hotel website, use the contact section under authentication rules, and navigate to the admin login page but cannot access admin rooms overview without admin credentials.
- ADMIN_USER: Authenticated administrative user who can log into the admin portal, view the rooms overview dashboard, and terminate the admin session via logout, but cannot access admin pages without successful authentication.
