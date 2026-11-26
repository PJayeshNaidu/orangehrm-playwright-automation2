ContactFlow: Hotel Website Contact Inquiry and Admin Rooms Overview Access
@scenario_end_to_end_authenticated_contactflow_with_admin_login_and_logout_rule_cf_auth_001_cf_session_001
Test Scenario: End-to-end authenticated ContactFlow with admin login and logout (Rule: CF-AUTH-001, CF-SESSION-001)
   As a ADMIN_USER I want to Navigate to homepage, submit a contact inquiry, access admin panel, view rooms overview, and logout so that Validate the complete ContactFlow from contact section access through inquiry submission and admin rooms overview with proper session handling … having permissions Authenticated admin access to contact form and admin rooms overview with session management
   - User session is authenticated and valid on the homepage "/" and homepage content is rendered— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User session is authenticated and valid on the homepage "/" and homepage content is rendered">>
      - HomePage_ctrl_auto is visible and rendered without errors at URL "/"
      - Session state indicates an authenticated admin user per CF-AUTH-001 and CF-SESSION-001
   - User scrolls down the homepage until the contact section is visible— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User scrolls down the homepage until the contact section is visible">>
      - Scrolling the HomePage causes the contact section containing HomePage_txt_Name to enter the viewport per CF-CONTACT-001
      - No rendering or script errors occur during scrolling and session remains valid per CF-SESSION-001
   - User verifies the contact section fields Name, Email, Phone, Subject, and Description are displayed and enabled— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, and HomePage_txt_Description are visible within the contact section per CF-CONTACT-001
      - All listed controls are enabled and focusable for the authenticated admin user per CF-AUTH-001
   - User enters "Jane Doe" into the Name field— [HomePage | fill | HomePage_txt_Name | data: name]
      - HomePage_txt_Name value equals the test data bound to key "name" (e.g., "John Doe" or "Jane Doe") before submission per CF-CONTACT-NAME-001
      - HomePage_txt_Name is non-empty and does not show a required-field error state
   - User enters "jane.doe@example.com" into the Email field— [HomePage | fill | HomePage_txt_Email | data: email]
      - HomePage_txt_Email value equals the test data bound to key "email" before submission per CF-CONTACT-EMAIL-001
      - HomePage_txt_Email passes client-side email format validation (contains '@' and domain) and no email-format error indicator is shown
   - User enters "012345678901" into the Phone field— [HomePage | fill | HomePage_txt_Phone | data: phone_2]
      - HomePage_txt_Phone value equals the test data bound to key "phone_2" before submission per CF-CONTACT-PHONE-001
      - HomePage_txt_Phone accepts only numeric characters and meets configured length constraints without showing a validation error
   - User enters "Booking Inquiry for Suite" into the Subject field— [HomePage | fill | HomePage_txt_Subject | data: subject]
      - HomePage_txt_Subject value equals the test data bound to key "subject" before submission per CF-CONTACT-SUBJECT-001
      - HomePage_txt_Subject is non-empty and no required-field error is displayed
   - User enters the inquiry text into the Description field— [HomePage | fill | HomePage_txt_Description | data: description]
      - HomePage_txt_Description value equals the test data bound to key "description" before submission per CF-CONTACT-DESC-001
      - HomePage_txt_Description is non-empty and supports multiline input without truncation
   - User clicks the "Submit" button on the contact form— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is visible and enabled when clicked and triggers a single form submission request per CF-CONTACT-SUBMIT-001
      - Submission proceeds only if all required fields pass validation and session is active per CF-SESSION-001
   - User verifies a confirmation message indicating the inquiry has been submitted is displayed— [HomePage | expect_visible]
      - A success confirmation message control (e.g., msg_ContactSubmitSuccess) becomes visible after form submission per CF-CONTACT-CONFIRM-001
      - No error or validation message controls (e.g., err_*) are visible for this submission attempt on HomePage
   - User clicks the "Admin panel" link in the footer— [HomePage | click | HomePage_lnk_AdminPanel]
      - HomePage_lnk_AdminPanel is visible in the footer and clickable for the authenticated admin user per CF-ADMIN-NAV-001
      - Clicking HomePage_lnk_AdminPanel initiates navigation away from "/" and triggers an authentication check per CF-AUTH-001
   - System navigates the user to the Admin login page at "/admin"— [AdminPage | expect_visible | AdminPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System navigates the user to the Admin login page at "/admin"">>
      - Browser URL updates to "/admin" and AdminPage_ctrl_auto is visible indicating the admin login page has loaded per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Username and AdminPage_txt_Password controls are visible and enabled, and session remains valid per CF-SESSION-001
   - User enters "admin" into the Username field— [AdminPage | fill | AdminPage_txt_Username | data: username]
      - AdminPage_txt_Username value equals the test data bound to key "username" before login submission per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Username is non-empty and no username-required error is displayed
   - User enters "password" into the Password field— [AdminPage | fill | AdminPage_txt_Password | data: password]
      - AdminPage_txt_Password value equals the test data bound to key "password" before login submission per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Password is non-empty and masked input is displayed without exposing plain text
   - User clicks the "Login" button to submit admin credentials— [AdminPage | click | AdminPage_btn_Login]
      - AdminPage_btn_Login is visible and enabled when clicked and triggers a single login request per CF-ADMIN-LOGIN-001
      - Credentials bound from "username" and "password" are sent for validation and session validity is checked per CF-SESSION-001
   - System navigates the user to the rooms overview dashboard at "/admin/rooms"— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System navigates the user to the rooms overview dashboard at "/admin/rooms"">>
      - Browser URL updates to "/admin/rooms" and AdminRoomsPage_ctrl_auto is visible indicating the rooms overview dashboard has loaded per CF-ADMIN-ROOMS-001
      - Any transient loading indicator (e.g., msg_RoomsLoading) appears and then room data grid becomes visible per CF-ADMIN-ROOMS-001
   - User verifies that the rooms overview dashboard is displayed in view-only mode— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies that the rooms overview dashboard is displayed in view-only mode">>
      - Room listing controls (e.g., columns for roomname, type, accessible, roomprice, featurecheck) are visible within AdminRoomsPage_ctrl_auto per CF-ADMIN-ROOMS-001
      - No editable inputs, save buttons, or inline edit controls are present for room data, confirming view-only behavior
   - User clicks the "Logout" button on the rooms overview dashboard— [AdminRoomsPage | click | AdminRoomsPage_btn_Logout]
      - AdminRoomsPage_btn_Logout is visible and enabled when clicked and triggers a logout request per CF-ADMIN-LOGOUT-001
      - After click, session state for the admin user is marked invalid and a logout event is recorded per CF-LOG-001
   - System navigates the user back to the homepage at "/" after logout— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "System navigates the user back to the homepage at "/" after logout">>
      - Browser URL becomes "/" immediately after logout and HomePage_ctrl_auto is visible per CF-ADMIN-LOGOUT-001
      - Direct navigation attempt to "/admin/rooms" after this point requires re-authentication and does not show AdminRoomsPage_ctrl_auto per CF-SEC-SESSION-001
@scenario_homepage_contact_section_visibility_via_scrolling_rule_cf_contact_001
Test Scenario: Homepage contact section visibility via scrolling (Rule: CF-CONTACT-001)
   As a GUEST_USER I want to Scroll the homepage until the contact section becomes visible so that Ensure the contact section is reachable by scrolling and rendered correctly when visible … having permissions Guest access to homepage with read-only contact section visibility
   - Guest user navigates to the hotel homepage at "/"— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "Guest user navigates to the hotel homepage at "/"">>
      - HomePage_ctrl_auto is visible and fully rendered at URL "/" for a guest user
      - Guest session state is initialized and evaluated per CF-AUTH-001 and CF-SESSION-001
   - User scrolls down the homepage— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User scrolls down the homepage">>
      - Scrolling HomePage causes additional content including the contact section to move into view per CF-CONTACT-001
      - No layout shifts or JavaScript errors occur during scrolling
   - User verifies whether the contact section is visible in the viewport— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, and HomePage_txt_Description are visible within the viewport after scrolling per CF-CONTACT-001
      - All contact section controls are rendered with correct labels and alignment
@scenario_contact_form_valid_submission_with_all_required_fields_rule_cf_contact_submit_001
Test Scenario: Contact form valid submission with all required fields (Rule: CF-CONTACT-SUBMIT-001)
   As a ADMIN_USER I want to Fill all contact form fields with valid data and submit so that Verify that a valid, complete contact form submission succeeds and shows confirmation … having permissions Authenticated admin access to submit contact form
   - Authenticated admin user is on the homepage "/" and the contact section is visible— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_ctrl_auto is visible at URL "/" and contact section controls including HomePage_txt_Name are in the viewport per CF-CONTACT-001
      - Session state indicates an authenticated admin user per CF-SESSION-001
   - User enters a valid value into the Name field— [HomePage | fill | HomePage_txt_Name | data: name]
      - HomePage_txt_Name value equals the test data bound to key "name" before submission per CF-CONTACT-NAME-001
      - HomePage_txt_Name is non-empty and no required-field error indicator is shown
   - User enters a valid value into the Email field— [HomePage | fill | HomePage_txt_Email | data: email]
      - HomePage_txt_Email value equals the test data bound to key "email" before submission per CF-CONTACT-EMAIL-001
      - Client-side email format validation passes and no email-format error message is displayed
   - User enters a valid value into the Phone field— [HomePage | fill | HomePage_txt_Phone | data: phone_2]
      - HomePage_txt_Phone value equals the test data bound to key "phone_2" before submission per CF-CONTACT-PHONE-001
      - Phone input accepts only numeric characters and meets minimum and maximum length constraints
   - User enters a valid value into the Subject field— [HomePage | fill | HomePage_txt_Subject | data: subject]
      - HomePage_txt_Subject value equals the test data bound to key "subject" before submission per CF-CONTACT-SUBJECT-001
      - HomePage_txt_Subject is non-empty and no subject-required error is displayed
   - User enters a valid value into the Description field— [HomePage | fill | HomePage_txt_Description | data: description]
      - HomePage_txt_Description value equals the test data bound to key "description" before submission per CF-CONTACT-DESC-001
      - Description field supports multiline text and remains non-empty without truncation
   - User clicks the "Submit" button on the contact form— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is visible and enabled when clicked and triggers a single form submission per CF-CONTACT-SUBMIT-001
      - All required fields are valid at click time and a submission event is logged with success outcome per CF-LOG-001
   - User verifies a successful inquiry submission confirmation message is displayed— [HomePage | expect_visible]
      - A success confirmation message control (e.g., msg_ContactSubmitSuccess) is visible after submission per CF-CONTACT-CONFIRM-001
      - No validation error message controls (err_*) are visible after this submission
@scenario_contact_form_blocked_when_required_name_field_is_blank_rule_cf_contact_name_001
Test Scenario: Contact form blocked when required Name field is blank (Rule: CF-CONTACT-NAME-001)
   As a GUEST_USER I want to Attempt to submit the contact form without entering a Name so that Ensure the form does not submit and shows an error when Name is missing … having permissions Guest access to homepage with restricted contact form submission when required fields are missing
   - Guest user is on the homepage "/" and the contact section is visible— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_ctrl_auto is visible at URL "/" and contact section controls including HomePage_txt_Name are in the viewport per CF-CONTACT-001
      - Guest session is evaluated for access per CF-AUTH-001 and contact fields are rendered
   - User leaves the Name field blank— [HomePage | fill | HomePage_txt_Name]
      - HomePage_txt_Name value is empty at the time of submission per CF-CONTACT-NAME-001
      - A required-field validation state is prepared for Name when submission is attempted
   - User fills Email, Phone, Subject, and Description fields with valid values— [HomePage | fill | HomePage_txt_Email | data: email]
      - HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, and HomePage_txt_Description contain non-empty values that meet their respective validation rules
      - Only HomePage_txt_Name remains invalid before submission per CF-CONTACT-NAME-001
   - User clicks the "Submit" button on the contact form with blank Name— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is clickable but the form submission is blocked due to empty HomePage_txt_Name per CF-CONTACT-SUBMIT-001
      - A failure log entry is recorded with reason "name required" per CF-LOG-001 and no server-side submission is completed
   - User verifies an error message is shown for the Name field and no success confirmation is displayed— [HomePage | expect_visible]
      - An error message control associated with Name (e.g., err_ContactNameRequired) is visible near HomePage_txt_Name per CF-CONTACT-NAME-001
      - No success confirmation message control (msg_ContactSubmitSuccess) is visible per CF-CONTACT-CONFIRM-001
@scenario_contact_form_blocked_when_email_format_is_invalid_rule_cf_contact_email_001
Test Scenario: Contact form blocked when Email format is invalid (Rule: CF-CONTACT-EMAIL-001)
   As a GUEST_USER I want to Attempt to submit the contact form with an invalid email format so that Ensure the form rejects invalid email formats and displays an appropriate error … having permissions Guest access to homepage with email format validation enforced on contact form
   - Guest user is on the homepage "/" and the contact section is visible— [HomePage | expect_visible | HomePage_txt_Email]
      - HomePage_ctrl_auto is visible at URL "/" and contact section controls including HomePage_txt_Email are in the viewport per CF-CONTACT-001
      - Guest session is evaluated per CF-AUTH-001 and contact fields are interactable
   - User enters an invalid email value without '@' into the Email field— [HomePage | fill | HomePage_txt_Email]
      - HomePage_txt_Email contains a non-empty value that does not match valid email format (missing '@' or domain) per CF-CONTACT-EMAIL-001
      - Client-side email validation marks the field as invalid prior to submission
   - User fills Name, Phone, Subject, and Description fields with valid values— [HomePage | fill | HomePage_txt_Name | data: name]
      - HomePage_txt_Name, HomePage_txt_Phone, HomePage_txt_Subject, and HomePage_txt_Description contain valid non-empty values
      - Only HomePage_txt_Email remains invalid before submission per CF-CONTACT-EMAIL-001
   - User clicks the "Submit" button on the contact form with invalid Email— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is clickable but form submission is blocked due to invalid email format per CF-CONTACT-EMAIL-001 and CF-CONTACT-SUBMIT-001
      - A failure log entry is recorded with reason "invalid email format" per CF-LOG-001 and no success submission is processed
   - User verifies an error message is shown for the Email field and no success confirmation is displayed— [HomePage | expect_visible]
      - An error message control associated with Email (e.g., err_ContactEmailInvalid) is visible near HomePage_txt_Email per CF-CONTACT-EMAIL-001
      - No success confirmation message control (msg_ContactSubmitSuccess) is visible per CF-CONTACT-CONFIRM-001
@scenario_contact_form_blocked_when_phone_does_not_meet_length_constraints_rule_cf_contact_phone_001
Test Scenario: Contact form blocked when Phone does not meet length constraints (Rule: CF-CONTACT-PHONE-001)
   As a GUEST_USER I want to Attempt to submit the contact form with a phone number that is too short so that Ensure the form rejects phone numbers that do not meet minimum length requirements … having permissions Guest access to homepage with phone length validation enforced on contact form
   - Guest user is on the homepage "/" and the contact section is visible— [HomePage | expect_visible | HomePage_txt_Phone]
      - HomePage_ctrl_auto is visible at URL "/" and contact section controls including HomePage_txt_Phone are in the viewport per CF-CONTACT-001
      - Guest session is evaluated per CF-AUTH-001 and contact fields are interactable
   - User enters a short phone value with fewer than 10 digits into the Phone field— [HomePage | fill | HomePage_txt_Phone | data: phone]
      - HomePage_txt_Phone contains a numeric value bound from test data key "phone" that is shorter than the minimum length per CF-CONTACT-PHONE-001
      - Client-side phone validation marks the field as invalid prior to submission
   - User fills Name, Email, Subject, and Description fields with valid values— [HomePage | fill | HomePage_txt_Name | data: name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Subject, and HomePage_txt_Description contain valid non-empty values
      - Only HomePage_txt_Phone remains invalid before submission per CF-CONTACT-PHONE-001
   - User clicks the "Submit" button on the contact form with invalid Phone length— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is clickable but form submission is blocked due to invalid phone length per CF-CONTACT-PHONE-001 and CF-CONTACT-SUBMIT-001
      - A failure log entry is recorded with reason "invalid phone length" per CF-LOG-001 and no success submission is processed
   - User verifies an error message is shown for the Phone field and no success confirmation is displayed— [HomePage | expect_visible]
      - An error message control associated with Phone (e.g., err_ContactPhoneInvalid) is visible near HomePage_txt_Phone per CF-CONTACT-PHONE-001
      - No success confirmation message control (msg_ContactSubmitSuccess) is visible per CF-CONTACT-CONFIRM-001
@scenario_unauthenticated_user_blocked_from_interacting_with_contact_form_rule_cf_auth_001
Test Scenario: Unauthenticated user blocked from interacting with contact form (Rule: CF-AUTH-001)
   As a GUEST_USER I want to Access homepage without authentication and attempt to use contact form so that Verify that unauthenticated users cannot submit the contact form and are redirected or shown an access restriction … having permissions Unauthenticated guest access with restricted contact form submission
   - User navigates to the homepage "/" without an authenticated session— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User navigates to the homepage "/" without an authenticated session">>
      - HomePage_ctrl_auto is visible at URL "/" for an unauthenticated user
      - System flags the session as unauthenticated per CF-AUTH-001 while still rendering homepage content
   - User scrolls down until the contact section is visible— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User scrolls down until the contact section is visible">>
      - Scrolling HomePage brings the contact section into the viewport per CF-CONTACT-001
      - Contact form fields appear but are disabled or accompanied by an access restriction message for unauthenticated users
   - User attempts to click the "Submit" button on the contact form while unauthenticated— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is either disabled or, if clickable, does not perform a successful submission when the user is unauthenticated per CF-AUTH-001
      - User is redirected to an authentication flow or an access restriction message control (e.g., msg_ContactAuthRequired) is displayed per CF-CONTACT-SUBMIT-001
@scenario_session_expiry_blocks_contact_form_submission_mid_flow_rule_cf_session_001
Test Scenario: Session expiry blocks contact form submission mid-flow (Rule: CF-SESSION-001)
   As a ADMIN_USER I want to Fill the contact form and attempt submission after session has expired so that Ensure that an expired session prevents contact form submission and prompts re-authentication … having permissions Admin session with enforced expiry preventing contact form submission
   - Authenticated admin user has navigated to the homepage "/" and the contact section is visible— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_ctrl_auto is visible at URL "/" and contact section controls including HomePage_txt_Name are in the viewport per CF-CONTACT-001
      - Session is initially valid for the admin user per CF-SESSION-001
   - User fills all contact form fields with valid values— [HomePage | fill | HomePage_txt_Name | data: name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, and HomePage_txt_Description are populated with valid non-empty values (using test data keys name, email, phone_2, subject, description) per CF-CONTACT-SUBMIT-001
      - No field-level validation errors are visible before session expiry
   - User waits until the session expires before clicking the "Submit" button— [HomePage | expect_visible]
      - System updates session state to expired per CF-SESSION-001 (e.g., via timeout or explicit expiry event)
      - Any subsequent protected action requires revalidation of session and may show a session timeout message control (msg_SessionExpired)
   - User clicks the "Submit" button on the contact form after session expiry— [HomePage | click | HomePage_btn_Submit]
      - HomePage_btn_Submit is clickable but form submission is blocked due to expired session per CF-SESSION-001 and CF-CONTACT-SUBMIT-001
      - User is redirected to authentication or a session timeout message control (msg_SessionExpired) is displayed and no success confirmation appears
@scenario_admin_panel_navigation_requires_authenticated_session_rule_cf_admin_nav_001
Test Scenario: Admin panel navigation requires authenticated session (Rule: CF-ADMIN-NAV-001)
   As a GUEST_USER I want to Click the Admin panel link in the footer without being authenticated so that Verify that unauthenticated users cannot directly access the admin login or rooms pages via the footer link … having permissions Unauthenticated guest access with restricted admin navigation
   - User navigates to the homepage "/" without an authenticated session— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User navigates to the homepage "/" without an authenticated session">>
      - HomePage_ctrl_auto is visible at URL "/" for an unauthenticated user
      - System identifies the user as unauthenticated per CF-AUTH-001 while rendering homepage content
   - User clicks the "Admin panel" link in the footer while unauthenticated— [HomePage | click | HomePage_lnk_AdminPanel]
      - HomePage_lnk_AdminPanel is visible and clickable for the guest user per CF-ADMIN-NAV-001
      - On click, system checks authentication status and does not grant direct access to admin functionality without valid credentials
   - User verifies they cannot access the admin rooms overview dashboard at "/admin/rooms"— [AdminRoomsPage | expect_visible]
      - Browser URL does not become "/admin/rooms" without successful admin login per CF-ADMIN-ROOMS-001
      - An access restriction or login requirement message control (e.g., msg_AdminAccessDenied) is presented instead of AdminRoomsPage_ctrl_auto
@scenario_admin_login_success_with_valid_credentials_rule_cf_admin_login_001
Test Scenario: Admin login success with valid credentials (Rule: CF-ADMIN-LOGIN-001)
   As a ADMIN_USER I want to Log into the admin portal using valid username and password so that Confirm that valid admin credentials grant access to the rooms overview dashboard … having permissions Admin authentication with access to rooms overview on successful login
   - Authenticated admin user navigates to the Admin login page at "/admin"— [AdminPage | expect_visible | AdminPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Authenticated admin user navigates to the Admin login page at "/admin"">>
      - Browser URL is "/admin" and AdminPage_ctrl_auto is visible indicating the admin login page has loaded per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Username and AdminPage_txt_Password controls are visible and enabled, and session is valid for login attempt per CF-SESSION-001
   - User enters valid "admin" into the Username field— [AdminPage | fill | AdminPage_txt_Username | data: username]
      - AdminPage_txt_Username value equals the test data bound to key "username" before submission per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Username is non-empty and no username-required error is displayed
   - User enters valid "password" into the Password field— [AdminPage | fill | AdminPage_txt_Password | data: password]
      - AdminPage_txt_Password value equals the test data bound to key "password" before submission per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Password is non-empty and masked input is displayed without exposing plain text
   - User clicks the "Login" button— [AdminPage | click | AdminPage_btn_Login]
      - AdminPage_btn_Login is visible and enabled when clicked and triggers a single login request per CF-ADMIN-LOGIN-001
      - Login attempt is logged with success outcome and actor identifier per CF-LOG-001
   - User verifies they are navigated to the rooms overview dashboard at "/admin/rooms"— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies they are navigated to the rooms overview dashboard at "/admin/rooms"">>
      - Browser URL becomes "/admin/rooms" after successful login per CF-ADMIN-ROOMS-001
      - Rooms overview content within AdminRoomsPage_ctrl_auto is visible, including room listing controls such as roomname, type, accessible, roomprice, and featurecheck
@scenario_admin_login_failure_with_invalid_credentials_rule_cf_admin_login_001
Test Scenario: Admin login failure with invalid credentials (Rule: CF-ADMIN-LOGIN-001)
   As a ADMIN_USER I want to Attempt to log into the admin portal using incorrect username or password so that Ensure invalid admin credentials are rejected and an error message is displayed … having permissions Admin authentication with rejection of invalid credentials
   - User navigates to the Admin login page at "/admin"— [AdminPage | expect_visible | AdminPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User navigates to the Admin login page at "/admin"">>
      - Browser URL is "/admin" and AdminPage_ctrl_auto is visible indicating the admin login page has loaded per CF-ADMIN-LOGIN-001
      - AdminPage_txt_Username and AdminPage_txt_Password controls are visible and enabled, and session is valid for login attempt per CF-SESSION-001
   - User enters an incorrect value into the Username field— [AdminPage | fill | AdminPage_txt_Username]
      - AdminPage_txt_Username contains a non-empty value different from the authorized username (e.g., not equal to test data key "username") per CF-ADMIN-LOGIN-001
      - No client-side error is shown before submission, but credentials will fail server-side validation
   - User enters an incorrect value into the Password field— [AdminPage | fill | AdminPage_txt_Password]
      - AdminPage_txt_Password contains a non-empty value different from the authorized password (e.g., not equal to test data key "password") per CF-ADMIN-LOGIN-001
      - Password input remains masked and ready for submission
   - User clicks the "Login" button with invalid credentials— [AdminPage | click | AdminPage_btn_Login]
      - AdminPage_btn_Login is clickable and sends the entered invalid credentials for validation per CF-ADMIN-LOGIN-001
      - Login attempt is logged as failure with reason "invalid credentials" per CF-LOG-001
   - User verifies an error message indicating incorrect credentials is displayed and access to "/admin/rooms" is not granted— [AdminPage | expect_visible]
      - An error message control (e.g., err_AdminLoginInvalidCredentials) is visible on AdminPage indicating incorrect username or password per CF-ADMIN-LOGIN-001
      - Browser URL remains "/admin" and AdminRoomsPage_ctrl_auto is not visible, confirming no navigation to "/admin/rooms"
@scenario_admin_rooms_overview_dashboard_view_only_behavior_rule_cf_admin_rooms_001
Test Scenario: Admin rooms overview dashboard view-only behavior (Rule: CF-ADMIN-ROOMS-001)
   As a ADMIN_USER I want to Access the rooms overview dashboard and verify fields are view-only so that Confirm that the rooms overview dashboard is displayed and does not allow room data modification … having permissions Authenticated admin access to view-only rooms overview
   - Admin user has successfully logged in and is on "/admin/rooms"— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Admin user has successfully logged in and is on "/admin/rooms"">>
      - Browser URL is "/admin/rooms" and AdminRoomsPage_ctrl_auto is visible per CF-ADMIN-ROOMS-001
      - Session is valid while viewing "/admin/rooms" per CF-SEC-SESSION-001
   - User attempts to interact with roomname, type, accessible, roomprice, and featurecheck controls— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User attempts to interact with roomname, type, accessible, roomprice, and featurecheck controls">>
      - Room listing controls for roomname, type, accessible, roomprice, and featurecheck are visible within AdminRoomsPage_ctrl_auto per CF-ADMIN-ROOMS-001
      - Interactions such as clicks or key presses do not reveal editable inputs or save/update actions, confirming view-only behavior
@scenario_admin_logout_invalidates_session_and_blocks_further_admin_access_rule_cf_admin_logout_001_cf_sec_session_001
Test Scenario: Admin logout invalidates session and blocks further admin access (Rule: CF-ADMIN-LOGOUT-001, CF-SEC-SESSION-001)
   As a ADMIN_USER I want to Logout from the rooms overview dashboard and attempt to access admin pages again so that Verify that logout terminates the admin session and prevents access to admin pages without re-authentication … having permissions Authenticated admin session with enforced logout and session invalidation
   - Admin user is on the rooms overview dashboard at "/admin/rooms" with a valid session— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Admin user is on the rooms overview dashboard at "/admin/rooms" with a valid session">>
      - Browser URL is "/admin/rooms" and AdminRoomsPage_ctrl_auto is visible per CF-ADMIN-ROOMS-001
      - Session state indicates a valid admin session and admin-specific features are accessible before logout
   - User clicks the "Logout" button on the rooms overview dashboard— [AdminRoomsPage | click | AdminRoomsPage_btn_Logout]
      - AdminRoomsPage_btn_Logout is visible and enabled when clicked and triggers a logout request per CF-ADMIN-LOGOUT-001
      - Logout event is logged with actor and timestamp per CF-LOG-001 and session state becomes invalid
   - User verifies they are redirected to the homepage at "/"— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies they are redirected to the homepage at "/"">>
      - Browser URL becomes "/" immediately after logout per CF-ADMIN-LOGOUT-001
      - Admin-specific UI elements (e.g., direct admin links or dashboards) are not visible on HomePage for the logged-out user
   - User attempts to navigate directly to "/admin/rooms" after logout— [AdminRoomsPage | expect_visible]
      - Direct navigation attempt to "/admin/rooms" after logout does not show AdminRoomsPage_ctrl_auto and is blocked or redirected to login per CF-SEC-SESSION-001
      - A login requirement or session expired message control (e.g., msg_AdminLoginRequired) is displayed instead of the rooms overview dashboard
@scenario_logging_of_significant_contactflow_actions_rule_cf_log_001
Test Scenario: Logging of significant ContactFlow actions (Rule: CF-LOG-001)
   As a ADMIN_USER I want to Perform key ContactFlow actions and verify they are logged so that Ensure that authentication, contact submission, admin navigation, login, rooms access, and logout are logged with actor and timestamp … having permissions Admin access with audit logging enabled for ContactFlow actions
   - Admin user performs a successful contact form submission on "/"— [HomePage | expect_visible | HomePage_btn_Submit]
      - A prior successful click on HomePage_btn_Submit with valid contact form data has occurred per CF-CONTACT-SUBMIT-001
      - A corresponding log entry exists for the successful contact submission with actor ID, timestamp, and action type such as "CONTACT_SUBMIT_SUCCESS" per CF-LOG-001
   - User clicks the "Admin panel" link and logs into the admin portal— [HomePage | click | HomePage_lnk_AdminPanel]
      - HomePage_lnk_AdminPanel click is recorded in logs as navigation to admin panel with actor identifier per CF-LOG-001
      - Subsequent successful login on AdminPage_btn_Login with valid credentials produces a log entry with outcome success and actor identifier per CF-LOG-001
   - User verifies that accessing "/admin/rooms" and clicking "Logout" are also logged— [AdminRoomsPage | click | AdminRoomsPage_btn_Logout]
      - Access to "/admin/rooms" (visibility of AdminRoomsPage_ctrl_auto) is recorded in logs with action type such as "ADMIN_ROOMS_ACCESS" and timestamp per CF-LOG-001
      - Click on AdminRoomsPage_btn_Logout produces a log entry with action type such as "ADMIN_LOGOUT", actor identifier, and timestamp per CF-LOG-001
Roles (reused across scenarios):
- ADMIN_USER: Authenticated admin user who can use the public contact section, navigate to the admin panel, log in with admin credentials, view the rooms overview dashboard in a view-only mode, and log out to terminate the administrative session.
- GUEST_USER: Unauthenticated or non-admin user who can navigate the homepage, view and attempt to use the contact section, and see the Admin panel link but cannot access admin rooms overview or perform admin operations.