Hotel Website Contact Inquiry and Admin Rooms Overview Access
@scenario_end_to_end_authenticated_contact_inquiry_and_admin_rooms_access_rule_br_auth_01_br_session_01_br_form_06_br_admin_01
Test Scenario: End-to-end authenticated contact inquiry and admin rooms access (Rule: BR-AUTH-01, BR-SESSION-01, BR-FORM-06, BR-ADMIN-01)
   As a GUEST_USER I want to Submits a booking inquiry and then accesses the admin rooms overview after authenticating as admin so that Ensures the full flow from contact form usage through admin dashboard access works under authentication and session rules … having permissions Guest access to homepage and contact form under authentication rules; admin access to /admin and /admin/rooms after successful authentication
   - Guest user navigates to the hotel website landing page at "/"— [HomePage | navigate | data: /]
      - HomePage_ctrl_auto is visible and indicates the homepage has loaded at path "/"
      - No admin-only content (e.g., rooms overview) is visible before authentication
   - Guest user scrolls down the page to reach the contact section— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "Guest user scrolls down the page to reach the contact section">>
      - Contact form controls HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description become visible in the viewport after scrolling
      - No script errors occur while rendering the contact section and the page remains responsive
   - System verifies the user is authenticated before displaying the contact form fields— [HomePage | expect_visible | HomePage_txt_Name]
      - Contact form text boxes and HomePage_btn_Submit are only enabled when an authenticated session is present
      - If the session is not authenticated, contact form controls are either hidden or disabled and cannot be interacted with
   - Guest user enters "Jane Doe" into the Name field in the contact form— [HomePage | fill | HomePage_txt_Name | data: Jane Doe]
      - HomePage_txt_Name accepts the input and displays the value "Jane Doe" without truncation
      - No validation error is shown for the Name field after entry and the field remains marked as valid
   - Guest user enters "jane.doe@example.com" into the Email field in the contact form— [HomePage | fill | HomePage_txt_Email | data: jane.doe@example.com]
      - HomePage_txt_Email displays the entered value "jane.doe@example.com"
      - Email field passes client-side validation (valid format) and no email error indicator is shown
   - Guest user enters "012345678901" into the Phone field in the contact form— [HomePage | fill | HomePage_txt_Phone | data: phone]
      - HomePage_txt_Phone displays the full numeric string "012345678901"
      - Phone field accepts only allowed characters (digits and permitted symbols) and no phone validation error is shown
   - Guest user enters "Booking Inquiry for Suite" into the Subject field in the contact form— [HomePage | fill | HomePage_txt_Subject | data: Booking Inquiry for Suite]
      - HomePage_txt_Subject displays the full text "Booking Inquiry for Suite"
      - Subject field is marked as valid and no minimum-length or required-field error is displayed
   - Guest user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field in the contact form— [HomePage | fill | HomePage_txt_Description | data: Hello, I would like to inquire about suite availability and check-in policies.]
      - HomePage_txt_Description displays the full description text without truncation
      - Description field passes validation for required and minimum length and no description error indicator is shown
   - Guest user clicks the "Submit" button to send the contact inquiry— [HomePage | click | HomePage_btn_Submit]
      - Clicking HomePage_btn_Submit triggers form submission and all required fields are validated
      - If all fields are valid and session is active, no field-level error messages are displayed and the request is processed
   - System confirms successful inquiry submission and displays a confirmation message to the guest user— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "System confirms successful inquiry submission and displays a confirmation message to the guest user">>
      - A success confirmation UI element is visible on HomePage_ctrl_auto indicating the inquiry was submitted successfully
      - Form fields are either cleared or disabled after successful submission and no error messages are present
   - Guest user clicks the "Admin panel" link in the footer to navigate to the admin login page— [HomePage | click | HomePage_lnk_AdminPanel]
      - HomePage_lnk_AdminPanel is visible and enabled before click
      - Clicking HomePage_lnk_AdminPanel initiates navigation away from HomePage towards the admin login route
   - System loads the admin login page at "/admin" showing Username and Password fields— [AdminPage | expect_visible | AdminPage_txt_Username]
      - AdminPage_txt_Username, AdminPage_txt_Password, and AdminPage_btn_Login are visible and enabled on AdminPage
      - URL or route reflects the admin login path (e.g., "/admin") and no rooms overview content is displayed yet
   - Admin user enters "admin" into the Username field on the admin login form— [AdminPage | fill | AdminPage_txt_Username | data: admin]
      - AdminPage_txt_Username displays the value "admin" after input
      - No username-specific validation error is shown and the field remains editable
   - Admin user enters "passwrod" as an incorrect password into the Password field and clicks the "Login" button— [AdminPage | fill | AdminPage_txt_Password | data: passwrod]
      - AdminPage_txt_Password accepts the value "passwrod" and masks the characters appropriately
      - Password field remains enabled and ready for submission
   - Admin user clicks the "Login" button with incorrect password— [AdminPage | click | AdminPage_btn_Login]
      - Clicking AdminPage_btn_Login with incorrect credentials does not navigate to AdminRoomsPage
      - An authentication failure indication (e.g., error banner or inline message) is shown and AdminPage_txt_Username and AdminPage_txt_Password remain visible
   - Admin user corrects the Password field to "password" and clicks the "Login" button again— [AdminPage | fill | AdminPage_txt_Password | data: password]
      - AdminPage_txt_Password updates to the new value "password" and previous incorrect value is replaced
      - No client-side validation error is shown for the corrected password before submission
   - Admin user clicks the "Login" button with correct password— [AdminPage | click | AdminPage_btn_Login]
      - Clicking AdminPage_btn_Login with valid credentials initiates navigation to AdminRoomsPage
      - AdminPage is replaced by AdminRoomsPage and no authentication error message is displayed
   - System navigates the authenticated admin user to the rooms overview dashboard at "/admin/rooms"— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System navigates the authenticated admin user to the rooms overview dashboard at "/admin/rooms"">>
      - AdminRoomsPage_ctrl_auto is visible indicating the rooms overview dashboard has loaded
      - Route reflects "/admin/rooms" and the user is no longer on the AdminPage login form
   - Admin user verifies that the rooms overview dashboard with fields roomname, type, accessible, roomprice, and featurecheck is displayed— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Admin user verifies that the rooms overview dashboard with fields roomname, type, accessible, roomprice, and featurecheck is displayed">>
      - Rooms overview content area on AdminRoomsPage_ctrl_auto shows columns or labels for roomname, type, accessible, roomprice, and featurecheck
      - Any initial loading indicator is no longer visible and at least one room record is rendered
   - Admin user clicks the "Logout" button on the rooms overview dashboard— [AdminRoomsPage | click | AdminRoomsPage_btn_Logout]
      - AdminRoomsPage_btn_Logout is visible and enabled before click
      - Clicking AdminRoomsPage_btn_Logout triggers session termination and initiates navigation away from AdminRoomsPage
   - System redirects the user back to the landing page at "/" after logout— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "System redirects the user back to the landing page at "/" after logout">>
      - HomePage_ctrl_auto is visible again and the route reflects "/" after logout
      - Attempting to access AdminRoomsPage requires re-authentication and does not show rooms overview without login
@scenario_contact_section_visibility_and_loading_in_viewport_rule_br_session_01_br_log_01
Test Scenario: Contact section visibility and loading in viewport (Rule: BR-SESSION-01, BR-LOG-01)
   As a GUEST_USER I want to Scrolls the homepage until the contact section is visible and fully loaded so that Verifies that the contact section appears correctly in the viewport under a valid session and is logged … having permissions Guest access to homepage with a valid session; contact section visibility under session rules
   - Guest user is on the homepage at "/" with an active session— [HomePage | navigate | data: /]
      - HomePage_ctrl_auto is visible indicating the homepage has loaded
      - Session indicator or internal state reflects an active session for the guest user
   - Guest user scrolls down the page towards the contact section— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "Guest user scrolls down the page towards the contact section">>
      - Contact form controls HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description become visible when scrolled into view
      - No layout issues occur while scrolling and the page remains responsive
   - System ensures the contact section is fully loaded with all form fields visible— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description, and HomePage_btn_Submit are all visible and enabled
      - No loading placeholders remain in the contact section once it is in the viewport
@scenario_contact_form_valid_submission_with_all_required_fields_rule_br_form_01_to_br_form_06
Test Scenario: Contact form valid submission with all required fields (Rule: BR-FORM-01 to BR-FORM-06)
   As a GUEST_USER I want to Fills all required contact form fields with valid data and submits so that Ensures that a fully valid contact form passes field-level and form-level validation and submits successfully … having permissions Authenticated guest session required to use and submit the contact form
   - Authenticated guest user views the contact form on "/" with all fields visible— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description, and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to submit the contact form
   - Guest user enters "Jane Doe" into the Name field— [HomePage | fill | HomePage_txt_Name | data: Jane Doe]
      - HomePage_txt_Name displays "Jane Doe" and does not allow an empty value
      - No Name field validation error is shown after entry
   - Guest user enters "jane.doe@example.com" into the Email field— [HomePage | fill | HomePage_txt_Email | data: jane.doe@example.com]
      - HomePage_txt_Email displays "jane.doe@example.com"
      - Email field passes format validation and no error indicator is shown
   - Guest user enters "012345678901" into the Phone field— [HomePage | fill | HomePage_txt_Phone | data: phone]
      - HomePage_txt_Phone displays the full numeric string "012345678901"
      - Phone field passes numeric and length validation and no error indicator is shown
   - Guest user enters "Booking Inquiry for Suite" into the Subject field— [HomePage | fill | HomePage_txt_Subject | data: Booking Inquiry for Suite]
      - HomePage_txt_Subject displays "Booking Inquiry for Suite"
      - Subject field passes required and minimum-length validation and no error indicator is shown
   - Guest user enters "Hello, I would like to inquire about suite availability and check-in policies." into the Description field— [HomePage | fill | HomePage_txt_Description | data: Hello, I would like to inquire about suite availability and check-in policies.]
      - HomePage_txt_Description displays the full description text
      - Description field passes required and minimum-length validation and no error indicator is shown
   - Guest user clicks the "Submit" button to validate and send the form— [HomePage | click | HomePage_btn_Submit]
      - Clicking HomePage_btn_Submit triggers validation for all required fields and no validation errors are displayed
      - Form submission proceeds and the page does not remain stuck in a loading state
   - System displays a success confirmation message for the inquiry submission— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "System displays a success confirmation message for the inquiry submission">>
      - A success confirmation UI element is visible on HomePage_ctrl_auto indicating the inquiry was submitted
      - Form fields are cleared or disabled after success and no error messages are present
@scenario_contact_form_blocked_when_name_field_is_invalid_rule_br_form_01_br_form_06
Test Scenario: Contact form blocked when Name field is invalid (Rule: BR-FORM-01, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Name value so that Verifies that invalid Name input prevents submission and shows an error message … having permissions Authenticated guest session required to access the contact form; form validation must enforce Name requirements
   - Authenticated guest user views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to interact with the form
   - Guest user leaves the Name field empty and fills all other fields with valid values— [HomePage | fill | HomePage_txt_Name]
      - HomePage_txt_Name remains empty or whitespace-only before submission
      - Other fields HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description contain valid values and show no validation errors
   - Guest user clicks the "Submit" button with the Name field invalid— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked and the page does not show a success confirmation
      - A Name-related error indication is shown near HomePage_txt_Name and HomePage_btn_Submit remains on the same page
@scenario_contact_form_blocked_when_email_field_is_invalid_rule_br_form_02_br_form_06
Test Scenario: Contact form blocked when Email field is invalid (Rule: BR-FORM-02, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Email value so that Ensures invalid email format prevents submission and shows an appropriate error … having permissions Authenticated guest session required to access the contact form; form validation must enforce Email requirements
   - Authenticated guest user views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Email]
      - HomePage_txt_Email and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to interact with the form
   - Guest user enters an invalid email format into the Email field while other fields are valid— [HomePage | fill | HomePage_txt_Email | data: invalid-email-format]
      - HomePage_txt_Email displays the invalid email string
      - Other fields HomePage_txt_Name, HomePage_txt_Phone, HomePage_txt_Subject, HomePage_txt_Description contain valid values and show no validation errors
   - Guest user clicks the "Submit" button with the invalid Email value— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked and no success confirmation is displayed
      - An Email-related error indication is shown near HomePage_txt_Email and the user remains on HomePage
@scenario_contact_form_blocked_when_phone_field_is_invalid_rule_br_form_03_br_form_06
Test Scenario: Contact form blocked when Phone field is invalid (Rule: BR-FORM-03, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Phone value so that Verifies that malformed phone numbers prevent submission and trigger an error message … having permissions Authenticated guest session required to access the contact form; form validation must enforce Phone requirements
   - Authenticated guest user views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Phone]
      - HomePage_txt_Phone and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to interact with the form
   - Guest user enters an invalid phone number into the Phone field while other fields are valid— [HomePage | fill | HomePage_txt_Phone | data: invalid-phone]
      - HomePage_txt_Phone displays the invalid phone string
      - Other fields HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Subject, HomePage_txt_Description contain valid values and show no validation errors
   - Guest user clicks the "Submit" button with the invalid Phone value— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked and no success confirmation is displayed
      - A Phone-related error indication is shown near HomePage_txt_Phone and the user remains on HomePage
@scenario_contact_form_blocked_when_subject_field_is_invalid_rule_br_form_04_br_form_06
Test Scenario: Contact form blocked when Subject field is invalid (Rule: BR-FORM-04, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Subject value so that Ensures that missing or too-short subject values prevent submission and show an error … having permissions Authenticated guest session required to access the contact form; form validation must enforce Subject requirements
   - Authenticated guest user views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Subject]
      - HomePage_txt_Subject and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to interact with the form
   - Guest user enters an insufficient subject into the Subject field while other fields are valid— [HomePage | fill | HomePage_txt_Subject | data: Hi]
      - HomePage_txt_Subject displays the short subject value
      - Other fields HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Description contain valid values and show no validation errors
   - Guest user clicks the "Submit" button with the invalid Subject value— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked and no success confirmation is displayed
      - A Subject-related error indication is shown near HomePage_txt_Subject and the user remains on HomePage
@scenario_contact_form_blocked_when_description_field_is_invalid_rule_br_form_05_br_form_06
Test Scenario: Contact form blocked when Description field is invalid (Rule: BR-FORM-05, BR-FORM-06)
   As a GUEST_USER I want to Attempts to submit the contact form with an invalid Description value so that Verifies that missing or too-short descriptions prevent submission and show an error … having permissions Authenticated guest session required to access the contact form; form validation must enforce Description requirements
   - Authenticated guest user views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Description]
      - HomePage_txt_Description and HomePage_btn_Submit are visible and enabled
      - Session state indicates the user is authenticated and allowed to interact with the form
   - Guest user enters an insufficient description into the Description field while other fields are valid— [HomePage | fill | HomePage_txt_Description | data: Short]
      - HomePage_txt_Description displays the short description value
      - Other fields HomePage_txt_Name, HomePage_txt_Email, HomePage_txt_Phone, HomePage_txt_Subject contain valid values and show no validation errors
   - Guest user clicks the "Submit" button with the invalid Description value— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked and no success confirmation is displayed
      - A Description-related error indication is shown near HomePage_txt_Description and the user remains on HomePage
@scenario_contact_form_submission_blocked_when_session_expires_before_submit_rule_br_session_01_br_form_06
Test Scenario: Contact form submission blocked when session expires before submit (Rule: BR-SESSION-01, BR-FORM-06)
   As a GUEST_USER I want to Fills the contact form but attempts submission after the session has expired so that Ensures that an expired session blocks inquiry submission and informs the user … having permissions Guest session initially active then expired; submission must be blocked when session is invalid
   - Guest user initially has an active session and views the contact form on "/"— [HomePage | expect_visible | HomePage_txt_Name]
      - HomePage_txt_Name and other contact form fields are visible and enabled under an active session
      - Session state indicates the user is authenticated at the time of viewing the form
   - Guest user fills all contact form fields with valid values but the session expires before clicking "Submit"— [HomePage | fill | HomePage_txt_Description | data: Valid description before session expiry]
      - All contact form fields contain valid values and show no validation errors while the session is active
      - Session state transitions to expired before HomePage_btn_Submit is clicked, while field values remain visible
   - Guest user clicks the "Submit" button after the session has expired— [HomePage | click | HomePage_btn_Submit]
      - Form submission is blocked due to expired session and no success confirmation is displayed
      - An indication of session expiry is shown (e.g., message or redirect to authentication) and the inquiry is not recorded
@scenario_unauthenticated_user_blocked_from_using_contact_form_rule_br_auth_01
Test Scenario: Unauthenticated user blocked from using contact form (Rule: BR-AUTH-01)
   As a GUEST_USER I want to Accesses the homepage without authentication and attempts to use the contact form so that Verifies that unauthenticated users cannot submit inquiries and are guided to authenticate … having permissions Unauthenticated guest access to homepage; contact form usage restricted without authentication
   - Guest user navigates to the homepage at "/" without an authenticated session— [HomePage | navigate | data: /]
      - HomePage_ctrl_auto is visible indicating the homepage has loaded
      - Session state indicates the user is unauthenticated and no authenticated-only UI elements are shown
   - Unauthenticated user scrolls to the contact section and attempts to interact with the contact form— [HomePage | hover | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "Unauthenticated user scrolls to the contact section and attempts to interact with the contact form">>
      - Contact form area becomes visible but HomePage_btn_Submit is disabled or interaction with form fields is restricted
      - A UI indication is present that login or authentication is required to submit an inquiry
@scenario_navigation_to_admin_panel_from_homepage_and_access_control_rule_br_nav_01_br_log_03
Test Scenario: Navigation to admin panel from homepage and access control (Rule: BR-NAV-01, BR-LOG-03)
   As a GUEST_USER I want to Uses the footer link to navigate to the admin panel from the homepage so that Ensures that the admin panel link navigates correctly and does not grant admin access without authentication … having permissions Guest access to homepage and admin login page; admin rooms overview restricted until authentication
   - Guest user is on the homepage at "/" and can see the footer— [HomePage | expect_visible | HomePage_lnk_AdminPanel]
      - HomePage_lnk_AdminPanel is visible in the footer and enabled for clicking
      - User is not authenticated as admin and no admin rooms overview content is visible
   - Guest user clicks the "Admin panel" link in the footer— [HomePage | click | HomePage_lnk_AdminPanel]
      - Clicking HomePage_lnk_AdminPanel initiates navigation to the admin login route
      - No direct access to AdminRoomsPage is granted by this click alone
   - Admin login page at "/admin" is displayed instead of the rooms overview dashboard— [AdminPage | expect_visible | AdminPage_txt_Username]
      - AdminPage_txt_Username, AdminPage_txt_Password, and AdminPage_btn_Login are visible on AdminPage
      - No rooms overview content from AdminRoomsPage is visible and the user cannot access "/admin/rooms" without logging in
@scenario_admin_login_failure_with_incorrect_password_rule_br_admin_01_br_log_04
Test Scenario: Admin login failure with incorrect password (Rule: BR-ADMIN-01, BR-LOG-04)
   As a ADMIN_USER I want to Attempts to log in to the admin portal with an incorrect password so that Verifies that invalid admin credentials do not grant access and produce an error … having permissions Admin login permission required; rooms overview access denied on failed authentication
   - Admin user is on the admin login page at "/admin"— [AdminPage | navigate | data: /admin]
      - AdminPage_ctrl_auto is visible indicating the admin login page has loaded
      - AdminRoomsPage is not accessible and no rooms overview content is displayed
   - Admin user enters "admin" into the Username field and "passwrod" into the Password field— [AdminPage | fill | AdminPage_txt_Username | data: admin]
      - AdminPage_txt_Username displays "admin"
      - AdminPage_txt_Password is available for input and remains enabled
   - Admin user fills incorrect password "passwrod" into the Password field— [AdminPage | fill | AdminPage_txt_Password | data: passwrod]
      - AdminPage_txt_Password displays the masked value corresponding to "passwrod"
      - No client-side password format error is shown before submission
   - Admin user clicks the "Login" button with the incorrect password— [AdminPage | click | AdminPage_btn_Login]
      - Clicking AdminPage_btn_Login with incorrect credentials keeps the user on AdminPage and does not navigate to AdminRoomsPage
      - An authentication failure indication is shown and AdminPage_txt_Username and AdminPage_txt_Password remain visible for retry
@scenario_admin_login_success_with_correct_credentials_and_rooms_overview_access_rule_br_admin_01_br_log_04
Test Scenario: Admin login success with correct credentials and rooms overview access (Rule: BR-ADMIN-01, BR-LOG-04)
   As a ADMIN_USER I want to Logs in to the admin portal with valid credentials and accesses the rooms overview dashboard so that Ensures that correct admin credentials grant access to the rooms overview dashboard … having permissions Admin login permission required; rooms overview access granted on successful authentication
   - Admin user is on the admin login page at "/admin" after a failed attempt— [AdminPage | expect_visible | AdminPage_txt_Username]
      - AdminPage_txt_Username, AdminPage_txt_Password, and AdminPage_btn_Login remain visible after the failed attempt
      - AdminRoomsPage is still inaccessible and no rooms overview content is displayed
   - Admin user enters "admin" into the Username field and "password" into the Password field— [AdminPage | fill | AdminPage_txt_Username | data: admin]
      - AdminPage_txt_Username displays "admin"
      - AdminPage_txt_Password is ready to accept the new password value
   - Admin user fills correct password "password" into the Password field— [AdminPage | fill | AdminPage_txt_Password | data: password]
      - AdminPage_txt_Password displays the masked value corresponding to "password"
      - No client-side password format error is shown before submission
   - Admin user clicks the "Login" button with the correct credentials— [AdminPage | click | AdminPage_btn_Login]
      - Clicking AdminPage_btn_Login with valid credentials navigates to AdminRoomsPage
      - No authentication error message is displayed and AdminPage is replaced by AdminRoomsPage
   - Admin rooms overview dashboard at "/admin/rooms" is displayed— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Admin rooms overview dashboard at "/admin/rooms" is displayed">>
      - AdminRoomsPage_ctrl_auto is visible indicating the rooms overview dashboard has loaded
      - Route reflects "/admin/rooms" and admin session is active while viewing the dashboard
@scenario_rooms_overview_dashboard_fields_presence_and_loading_state
Test Scenario: Rooms overview dashboard fields presence and loading state
   As a ADMIN_USER I want to Views the rooms overview dashboard after login so that Verifies that the rooms overview dashboard fields and loading behavior are correct … having permissions Authenticated admin session required to view rooms overview dashboard
   - Admin user is authenticated and on the rooms overview dashboard at "/admin/rooms"— [AdminRoomsPage | navigate | data: /admin/rooms]
      - AdminRoomsPage_ctrl_auto is visible indicating the rooms overview dashboard has loaded
      - Session state indicates an active admin session while on AdminRoomsPage
   - Admin user sees the fields roomname, type, accessible, roomprice, and featurecheck on the dashboard— [AdminRoomsPage | expect_visible | AdminRoomsPage_ctrl_auto]
      <<UNRESOLVED: missing control for "Admin user sees the fields roomname, type, accessible, roomprice, and featurecheck on the dashboard">>
      - Rooms overview content area on AdminRoomsPage_ctrl_auto shows columns or labels for roomname, type, accessible, roomprice, and featurecheck
      - Any initial loading indicator is replaced by actual room data once loaded
@scenario_admin_logout_terminates_session_and_redirects_to_homepage_rule_br_admin_02_br_log_04
Test Scenario: Admin logout terminates session and redirects to homepage (Rule: BR-ADMIN-02, BR-LOG-04)
   As a ADMIN_USER I want to Clicks Logout from the rooms overview dashboard so that Ensures that logout ends the admin session and returns the user to the public homepage … having permissions Authenticated admin session required to access logout; session must be terminated on logout
   - Admin user is on the rooms overview dashboard at "/admin/rooms" with an active admin session— [AdminRoomsPage | expect_visible | AdminRoomsPage_btn_Logout]
      - AdminRoomsPage_btn_Logout is visible and enabled on AdminRoomsPage
      - Session state indicates an active admin session prior to logout
   - Admin user clicks the "Logout" button— [AdminRoomsPage | click | AdminRoomsPage_btn_Logout]
      - Clicking AdminRoomsPage_btn_Logout triggers session termination and navigation away from AdminRoomsPage
      - After click, admin-only UI elements are no longer accessible without re-authentication
   - System redirects the user to the homepage at "/" after logout— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "System redirects the user to the homepage at "/" after logout">>
      - HomePage_ctrl_auto is visible and the route reflects "/" after logout
      - Attempting to access AdminRoomsPage requires re-authentication and does not show rooms overview content
Roles (reused across scenarios):
- ADMIN_USER: Authenticated administrative user who can log into the admin portal, view the rooms overview dashboard, and terminate the admin session via logout, but cannot access admin pages without successful authentication.
- GUEST_USER: Unauthenticated or non-admin user who can view the public hotel website, use the contact section under authentication rules, and navigate to the admin login page but cannot access admin rooms overview without admin credentials.