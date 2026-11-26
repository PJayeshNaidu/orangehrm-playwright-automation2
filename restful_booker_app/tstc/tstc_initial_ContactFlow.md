ContactFlow: Hotel Website Contact Inquiry and Admin Rooms Overview Access

@scenario_end_to_end_authenticated_contactflow_admin_login_logout_rule_cf_auth_001_cf_session_001
Test Scenario: End-to-end authenticated ContactFlow with admin login and logout (Rule: CF-AUTH-001, CF-SESSION-001)
   As a ADMIN_USER I want to Navigate to homepage, submit a contact inquiry, access admin panel, view rooms overview, and logout so that Validate the complete ContactFlow from contact section access through inquiry submission and admin rooms overview with proper session handling
   - Given the authenticated admin user navigates to the hotel homepage at "/"
      - User session is authenticated and valid per CF-AUTH-001 and CF-SESSION-001 on page "/"
      - Homepage content is rendered successfully on "/"
   - When the user scrolls down the homepage until the contact section is visible
      - Contact section enters the viewport after scrolling per CF-CONTACT-001
      - System continues to report a valid session per CF-SESSION-001 during scroll
   - Then the user verifies the contact section fields Name, Email, Phone, Subject, and Description are displayed
      - Fields "name", "email", "phone", "subject", and "description" are present and enabled on "/" per CF-CONTACT-001
      - Contact section is interactable only because the user is authenticated per CF-AUTH-001
   - When the user enters "Jane Doe" into the Name field
      - Name field contains "Jane Doe" before submission per CF-CONTACT-NAME-001
      - Name field is non-empty satisfying required validation per CF-CONTACT-NAME-001
   - When the user enters "jane.doe@example.com" into the Email field
      - Email field contains "jane.doe@example.com" before submission per CF-CONTACT-EMAIL-001
      - Email value passes format validation (contains '@' and domain) per CF-CONTACT-EMAIL-001
   - When the user enters "012345678901" into the Phone field
      - Phone field contains "012345678901" before submission per CF-CONTACT-PHONE-001
      - Phone value meets numeric and length constraints per CF-CONTACT-PHONE-001
   - When the user enters "Booking Inquiry for Suite" into the Subject field
      - Subject field contains "Booking Inquiry for Suite" before submission per CF-CONTACT-SUBJECT-001
      - Subject field is non-empty satisfying required validation per CF-CONTACT-SUBJECT-001
   - When the user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field
      - Description field contains "Hello, I would like to inquire about suite availability and check-in policies." before submission per CF-CONTACT-DESC-001
      - Description field is non-empty satisfying required validation per CF-CONTACT-DESC-001
   - When the user clicks the "Submit" button on the contact form
      - Form submission is allowed only when all required fields are valid per CF-CONTACT-SUBMIT-001
      - Session is validated as active at submit time per CF-SESSION-001
   - Then the user verifies a confirmation message indicating the inquiry has been submitted is displayed
      - A success confirmation message is visible after submission per CF-CONTACT-CONFIRM-001
      - No error message is shown for this submission attempt on "/"
   - When the user clicks the "Admin panel" link in the footer
      - Clicking "Admin panel" triggers navigation to "/admin" per CF-ADMIN-NAV-001
      - System confirms the user is authenticated before allowing navigation per CF-AUTH-001
   - Then the system navigates the user to the Admin login page at "/admin"
      - Browser URL is "/admin" and login form with "username" and "password" fields is displayed per CF-ADMIN-LOGIN-001
      - Session remains valid upon arrival at "/admin" per CF-SESSION-001
   - When the user enters "admin" into the Username field
      - Username field contains "admin" before login submission per CF-ADMIN-LOGIN-001
      - Username field is non-empty satisfying required validation per CF-ADMIN-LOGIN-001
   - When the user enters "password" into the Password field
      - Password field contains "password" before login submission per CF-ADMIN-LOGIN-001
      - Password field is non-empty satisfying required validation per CF-ADMIN-LOGIN-001
   - When the user clicks the "Login" button to submit admin credentials
      - Login form is submitted and credentials "admin"/"password" are validated per CF-ADMIN-LOGIN-001
      - Session validity is checked during login per CF-SESSION-001
   - Then the system navigates the user to the rooms overview dashboard at "/admin/rooms"
      - Browser URL is "/admin/rooms" and rooms overview controls (roomname, type, accessible, roomprice, featurecheck) are displayed per CF-ADMIN-ROOMS-001
      - Text "Loading..." appears during data load and then rooms data is visible per CF-ADMIN-ROOMS-001
   - When the user verifies that the rooms overview dashboard is displayed in view-only mode
      - Admin user can see roomname, type, accessible, roomprice, and featurecheck controls but cannot modify room data per CF-ADMIN-ROOMS-001
      - Session remains valid while viewing "/admin/rooms" per CF-SEC-SESSION-001
   - When the user clicks the "Logout" button on the rooms overview dashboard
      - Logout action invalidates the current admin session per CF-ADMIN-LOGOUT-001
      - Logout event is logged with actor and timestamp per CF-LOG-001
   - Then the system navigates the user back to the homepage at "/" after logout
      - Browser URL is "/" immediately after logout per CF-ADMIN-LOGOUT-001
      - Subsequent access to "/admin/rooms" requires re-authentication per CF-SEC-SESSION-001

@scenario_homepage_contact_section_visibility_via_scrolling_rule_cf_contact_001
Test Scenario: Homepage contact section visibility via scrolling (Rule: CF-CONTACT-001)
   As a GUEST_USER I want to Scroll the homepage until the contact section becomes visible so that Ensure the contact section is reachable by scrolling and rendered correctly when visible
   - Given the guest user navigates to the hotel homepage at "/"
      - Homepage loads successfully on "/" for a guest user
      - Guest session state is evaluated per CF-AUTH-001 and CF-SESSION-001
   - When the user scrolls down the homepage
      - Scrolling triggers viewport updates until the contact section is reached per CF-CONTACT-001
      - No errors occur during scroll rendering on "/"
   - Then the user verifies whether the contact section is visible in the viewport
      - Contact section becomes visible after sufficient scrolling per CF-CONTACT-001
      - Contact section contains fields name, email, phone, subject, and description

@scenario_contact_form_valid_submission_all_required_fields_rule_cf_contact_submit_001
Test Scenario: Contact form valid submission with all required fields (Rule: CF-CONTACT-SUBMIT-001)
   As a ADMIN_USER I want to Fill all contact form fields with valid data and submit so that Verify that a valid, complete contact form submission succeeds and shows confirmation
   - Given the authenticated admin user is on the homepage "/" and the contact section is visible
      - Contact section is visible and interactable per CF-CONTACT-001
      - Session is valid for interaction per CF-SESSION-001
   - When the user enters "Jane Doe" into the Name field
      - Name field contains "Jane Doe" per CF-CONTACT-NAME-001
      - Name field is non-empty before submission
   - When the user enters "jane.doe@example.com" into the Email field
      - Email field contains "jane.doe@example.com" per CF-CONTACT-EMAIL-001
      - Email passes format validation before submission
   - When the user enters "012345678901" into the Phone field
      - Phone field contains "012345678901" per CF-CONTACT-PHONE-001
      - Phone meets numeric and length constraints before submission
   - When the user enters "Booking Inquiry for Suite" into the Subject field
      - Subject field contains "Booking Inquiry for Suite" per CF-CONTACT-SUBJECT-001
      - Subject is non-empty before submission
   - When the user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field
      - Description field contains "Hello, I would like to inquire about suite availability and check-in policies." per CF-CONTACT-DESC-001
      - Description is non-empty before submission
   - When the user clicks the "Submit" button on the contact form
      - Submission is accepted because all required fields are valid per CF-CONTACT-SUBMIT-001
      - Submission attempt is logged with success outcome per CF-LOG-001
   - Then the user verifies a successful inquiry submission confirmation message is displayed
      - A clear success confirmation message is visible per CF-CONTACT-CONFIRM-001
      - No validation error messages are shown after this submission

@scenario_contact_form_blocked_required_name_blank_rule_cf_contact_name_001
Test Scenario: Contact form blocked when required Name field is blank (Rule: CF-CONTACT-NAME-001)
   As a GUEST_USER I want to Attempt to submit the contact form without entering a Name so that Ensure the form does not submit and shows an error when Name is missing
   - Given the guest user is on the homepage "/" and the contact section is visible
      - Contact section is visible on "/" per CF-CONTACT-001
      - Guest session is evaluated for access per CF-AUTH-001
   - When the user leaves the Name field blank
      - Name field value is empty at the time of submission
      - Name field violates required constraint per CF-CONTACT-NAME-001
   - When the user fills Email, Phone, Subject, and Description fields with valid values
      - Email, Phone, Subject, and Description fields contain non-empty valid values
      - Only the Name field remains invalid before submission
   - When the user clicks the "Submit" button on the contact form
      - Form submission is blocked due to blank Name per CF-CONTACT-SUBMIT-001 and CF-CONTACT-NAME-001
      - Submission attempt is logged as failure with reason "name required" per CF-LOG-001
   - Then the user verifies an error message is shown for the Name field and no success confirmation is displayed
      - An error message indicating Name is required is visible near the Name field
      - No inquiry submission confirmation message is shown per CF-CONTACT-CONFIRM-001

@scenario_contact_form_blocked_email_format_invalid_rule_cf_contact_email_001
Test Scenario: Contact form blocked when Email format is invalid (Rule: CF-CONTACT-EMAIL-001)
   As a GUEST_USER I want to Attempt to submit the contact form with an invalid email format so that Ensure the form rejects invalid email formats and displays an appropriate error
   - Given the guest user is on the homepage "/" and the contact section is visible
      - Contact section is visible on "/" per CF-CONTACT-001
      - Guest session is evaluated per CF-AUTH-001
   - When the user enters an invalid email value without '@' into the Email field
      - Email field contains a value that does not match valid email format per CF-CONTACT-EMAIL-001
      - Email field is non-empty but fails format validation
   - When the user fills Name, Phone, Subject, and Description fields with valid values
      - Name, Phone, Subject, and Description fields contain valid non-empty values
      - Only the Email field remains invalid before submission
   - When the user clicks the "Submit" button on the contact form
      - Form submission is blocked due to invalid email format per CF-CONTACT-EMAIL-001 and CF-CONTACT-SUBMIT-001
      - Submission attempt is logged as failure with reason "invalid email format" per CF-LOG-001
   - Then the user verifies an error message is shown for the Email field and no success confirmation is displayed
      - An error message indicating invalid email format is visible near the Email field
      - No inquiry submission confirmation message is shown per CF-CONTACT-CONFIRM-001

@scenario_contact_form_blocked_phone_length_constraints_rule_cf_contact_phone_001
Test Scenario: Contact form blocked when Phone does not meet length constraints (Rule: CF-CONTACT-PHONE-001)
   As a GUEST_USER I want to Attempt to submit the contact form with a phone number that is too short so that Ensure the form rejects phone numbers that do not meet minimum length requirements
   - Given the guest user is on the homepage "/" and the contact section is visible
      - Contact section is visible on "/" per CF-CONTACT-001
      - Guest session is evaluated per CF-AUTH-001
   - When the user enters a short phone value with fewer than 10 digits into the Phone field
      - Phone field contains a numeric value shorter than the minimum length per CF-CONTACT-PHONE-001
      - Phone field fails length validation before submission
   - When the user fills Name, Email, Subject, and Description fields with valid values
      - Name, Email, Subject, and Description fields contain valid non-empty values
      - Only the Phone field remains invalid before submission
   - When the user clicks the "Submit" button on the contact form
      - Form submission is blocked due to invalid phone length per CF-CONTACT-PHONE-001 and CF-CONTACT-SUBMIT-001
      - Submission attempt is logged as failure with reason "invalid phone length" per CF-LOG-001
   - Then the user verifies an error message is shown for the Phone field and no success confirmation is displayed
      - An error message indicating invalid phone number is visible near the Phone field
      - No inquiry submission confirmation message is shown per CF-CONTACT-CONFIRM-001

@scenario_unauthenticated_user_blocked_contact_form_rule_cf_auth_001
Test Scenario: Unauthenticated user blocked from interacting with contact form (Rule: CF-AUTH-001)
   As a GUEST_USER I want to Access homepage without authentication and attempt to use contact form so that Verify that unauthenticated users cannot submit the contact form and are redirected or shown an access restriction
   - Given the user navigates to the homepage "/" without an authenticated session
      - System detects the user is not authenticated per CF-AUTH-001
      - Homepage loads but contact form interaction is restricted
   - When the user scrolls down until the contact section is visible
      - Contact section becomes visible in the viewport per CF-CONTACT-001
      - Form fields are disabled or an access restriction message is shown for unauthenticated user
   - When the user attempts to click the "Submit" button on the contact form
      - Form submission is blocked because the user is not authenticated per CF-AUTH-001 and CF-CONTACT-SUBMIT-001
      - User is redirected to authentication flow or shown an access restriction message

@scenario_session_expiry_blocks_contact_form_submission_mid_flow_rule_cf_session_001
Test Scenario: Session expiry blocks contact form submission mid-flow (Rule: CF-SESSION-001)
   As a ADMIN_USER I want to Fill the contact form and attempt submission after session has expired so that Ensure that an expired session prevents contact form submission and prompts re-authentication
   - Given the authenticated admin user has navigated to the homepage "/" and the contact section is visible
      - Contact section is visible and interactable per CF-CONTACT-001
      - Session is initially valid per CF-SESSION-001
   - When the user fills all contact form fields with valid values
      - All required fields contain valid non-empty values per CF-CONTACT-SUBMIT-001
      - No field-level validation errors are present before submission
   - When the user waits until the session expires before clicking the "Submit" button
      - System marks the session as expired per CF-SESSION-001
      - Any subsequent action must revalidate session state
   - When the user clicks the "Submit" button on the contact form after session expiry
      - Form submission is blocked due to invalid session per CF-SESSION-001 and CF-CONTACT-SUBMIT-001
      - User is redirected to authentication or shown a session timeout message

@scenario_admin_panel_navigation_requires_authenticated_session_rule_cf_admin_nav_001
Test Scenario: Admin panel navigation requires authenticated session (Rule: CF-ADMIN-NAV-001)
   As a GUEST_USER I want to Click the Admin panel link in the footer without being authenticated so that Verify that unauthenticated users cannot directly access the admin login or rooms pages via the footer link
   - Given the user navigates to the homepage "/" without an authenticated session
      - System identifies the user as unauthenticated per CF-AUTH-001
      - Homepage content is visible
   - When the user clicks the "Admin panel" link in the footer
      - System checks authentication status before navigation per CF-ADMIN-NAV-001
      - Navigation to admin functionality is blocked or redirected to authentication
   - Then the user verifies they cannot access the admin rooms overview dashboard at "/admin/rooms"
      - User is not navigated directly to "/admin/rooms" without valid admin login per CF-ADMIN-ROOMS-001
      - An access restriction or login requirement is presented

@scenario_admin_login_success_valid_credentials_rule_cf_admin_login_001
Test Scenario: Admin login success with valid credentials (Rule: CF-ADMIN-LOGIN-001)
   As a ADMIN_USER I want to Log into the admin portal using valid username and password so that Confirm that valid admin credentials grant access to the rooms overview dashboard
   - Given the authenticated admin user navigates to the Admin login page at "/admin"
      - Admin login page with username and password fields is displayed per CF-ADMIN-LOGIN-001
      - Session is valid for login attempt per CF-SESSION-001
   - When the user enters "admin" into the Username field
      - Username field contains "admin" per CF-ADMIN-LOGIN-001
      - Username is non-empty before submission
   - When the user enters "password" into the Password field
      - Password field contains "password" per CF-ADMIN-LOGIN-001
      - Password is non-empty before submission
   - When the user clicks the "Login" button
      - Login request is processed and credentials are validated per CF-ADMIN-LOGIN-001
      - Login attempt is logged with success outcome per CF-LOG-001
   - Then the user verifies they are navigated to the rooms overview dashboard at "/admin/rooms"
      - Browser URL is "/admin/rooms" after successful login per CF-ADMIN-ROOMS-001
      - Rooms overview controls (roomname, type, accessible, roomprice, featurecheck) are visible

@scenario_admin_login_failure_invalid_credentials_rule_cf_admin_login_001
Test Scenario: Admin login failure with invalid credentials (Rule: CF-ADMIN-LOGIN-001)
   As a ADMIN_USER I want to Attempt to log into the admin portal using incorrect username or password so that Ensure invalid admin credentials are rejected and an error message is displayed
   - Given the user navigates to the Admin login page at "/admin"
      - Admin login page is displayed with username and password fields per CF-ADMIN-LOGIN-001
      - Session is valid for login attempt per CF-SESSION-001
   - When the user enters an incorrect value into the Username field
      - Username field contains a value different from "admin"
      - Username is non-empty but does not match an authorized account per CF-ADMIN-LOGIN-001
   - When the user enters an incorrect value into the Password field
      - Password field contains a value different from "password"
      - Password is non-empty but does not match an authorized account per CF-ADMIN-LOGIN-001
   - When the user clicks the "Login" button
      - Login is rejected due to invalid credentials per CF-ADMIN-LOGIN-001
      - Login attempt is logged as failure with reason "invalid credentials" per CF-LOG-001
   - Then the user verifies an error message indicating incorrect credentials is displayed and access to "/admin/rooms" is not granted
      - An error message about incorrect username or password is visible on "/admin"
      - Browser URL remains "/admin" and does not navigate to "/admin/rooms"

@scenario_admin_rooms_overview_dashboard_view_only_behavior_rule_cf_admin_rooms_001
Test Scenario: Admin rooms overview dashboard view-only behavior (Rule: CF-ADMIN-ROOMS-001)
   As a ADMIN_USER I want to Access the rooms overview dashboard and verify fields are view-only so that Confirm that the rooms overview dashboard is displayed and does not allow room data modification
   - Given the admin user has successfully logged in and is on "/admin/rooms"
      - Rooms overview dashboard is visible with roomname, type, accessible, roomprice, and featurecheck controls per CF-ADMIN-ROOMS-001
      - Session is valid while viewing "/admin/rooms" per CF-SEC-SESSION-001
   - When the user attempts to interact with roomname, type, accessible, roomprice, and featurecheck controls
      - Controls allow viewing but do not permit saving or modifying room data per CF-ADMIN-ROOMS-001
      - No update or save actions are available on the rooms overview dashboard

@scenario_admin_logout_invalidates_session_blocks_admin_access_rule_cf_admin_logout_001_cf_sec_session_001
Test Scenario: Admin logout invalidates session and blocks further admin access (Rule: CF-ADMIN-LOGOUT-001, CF-SEC-SESSION-001)
   As a ADMIN_USER I want to Logout from the rooms overview dashboard and attempt to access admin pages again so that Verify that logout terminates the admin session and prevents access to admin pages without re-authentication
   - Given the admin user is on the rooms overview dashboard at "/admin/rooms" with a valid session
      - Rooms overview dashboard is visible and session is valid per CF-ADMIN-ROOMS-001
      - Admin-specific features are accessible before logout
   - When the user clicks the "Logout" button
      - Logout action invalidates the admin session per CF-ADMIN-LOGOUT-001
      - Logout event is logged with actor and timestamp per CF-LOG-001
   - Then the user verifies they are redirected to the homepage at "/"
      - Browser URL is "/" immediately after logout per CF-ADMIN-LOGOUT-001
      - Admin-specific UI elements are no longer accessible on "/"
   - When the user attempts to navigate directly to "/admin/rooms" after logout
      - Access to "/admin/rooms" is blocked or redirected to login per CF-SEC-SESSION-001
      - No rooms overview dashboard is displayed without re-authentication

@scenario_logging_significant_contactflow_actions_rule_cf_log_001
Test Scenario: Logging of significant ContactFlow actions (Rule: CF-LOG-001)
   As a ADMIN_USER I want to Perform key ContactFlow actions and verify they are logged so that Ensure that authentication, contact submission, admin navigation, login, rooms access, and logout are logged with actor and timestamp
   - Given the admin user performs a successful contact form submission on "/"
      - A log entry exists for the successful contact submission with actor ID and timestamp per CF-LOG-001
      - Log entry includes action type such as "CONTACT_SUBMIT_SUCCESS"
   - When the user clicks the "Admin panel" link and logs into the admin portal
      - Log entries exist for navigation to admin panel and admin login success per CF-LOG-001
      - Admin login log includes outcome success and actor identifier
   - Then the user verifies that accessing "/admin/rooms" and clicking "Logout" are also logged
      - Log entries exist for rooms overview access and admin logout per CF-LOG-001
      - Each log entry includes timestamp and appropriate action type (e.g., "ADMIN_ROOMS_ACCESS", "ADMIN_LOGOUT")
Roles (reused across scenarios):
- GUEST_USER: Unauthenticated or non-admin user who can navigate the homepage, view and attempt to use the contact section, and see the Admin panel link but cannot access admin rooms overview or perform admin operations.
- ADMIN_USER: Authenticated admin user who can use the public contact section, navigate to the admin panel, log in with admin credentials, view the rooms overview dashboard in a view-only mode, and log out to terminate the administrative session.
