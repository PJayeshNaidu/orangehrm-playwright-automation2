Login, Dashboard Access, and Logout Flow
@scenario_end_to_end_login_to_dashboard_and_logout_rule_br_nav_001_br_nav_003
Test Scenario: End-to-end login to dashboard and logout (Rule: BR-NAV-001, BR-NAV-003)
   As a ADMINISTRATIVE USER I want to Logs in with valid credentials, views the dashboard, and logs out so that Verifies full authenticated navigation from login to dashboard and back to login after logout … having permissions Requires ability to authenticate, view dashboard in read-only mode, access user profile dropdown, and invoke logout
   - User navigates to the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - Browser successfully loads WebPhpLoginPage at URL "/web/index.php/auth/login" without HTTP errors
      - Login form container (WebPhpLoginPage_ctrl_auto) is present and visible on WebPhpLoginPage
   - User views the login form on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the login form on the login page">>
      - WebPhpLoginPage_ctrl_auto is visible within the viewport on WebPhpLoginPage
      - WebPhpLoginPage_ctrl_auto contains child controls for username, password, and Login button
   - User verifies the "Username" field is visible on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_txt_Username]
      - WebPhpLoginPage_txt_Username is visible on WebPhpLoginPage and not obscured by other elements
      - WebPhpLoginPage_txt_Username is enabled and accepts keyboard text input
   - User verifies the "Password" field is visible on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_txt_Password]
      - WebPhpLoginPage_txt_Password is visible on WebPhpLoginPage and not obscured by other elements
      - WebPhpLoginPage_txt_Password is enabled and masks entered characters as password input
   - User verifies the "Login" button is visible on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_btn_Login]
      - WebPhpLoginPage_btn_Login is visible on WebPhpLoginPage with distinguishable button styling
      - WebPhpLoginPage_btn_Login is enabled and clickable (not disabled or loading)
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - After input, WebPhpLoginPage_txt_Username value equals "Admin"
      - No client-side validation or error indicator is shown for WebPhpLoginPage_txt_Username after entry
   - User enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - After input, WebPhpLoginPage_txt_Password value equals "admin123"
      - No client-side validation or error indicator is shown for WebPhpLoginPage_txt_Password after entry
   - User clicks the "Login" button to submit the login form— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login triggers a form submission request from WebPhpLoginPage with current username and password values
      - Form submission payload includes any required hidden token field and does not show client-side submission errors
   - System validates the submitted credentials and establishes an authenticated session— [WebPhpLoginPage | assert_text]
      - Server-side authentication response indicates success for the submitted credentials (e.g., HTTP 200 with redirect)
      - A new authenticated session cookie or token is present in the browser following successful login
   - System redirects the user to the dashboard page at "/web/index.php/dashboard/index" after successful login— [WebPhpDashboardPage | navigate | data: /web/index.php/dashboard/index]
      - Browser URL changes from "/web/index.php/auth/login" to "/web/index.php/dashboard/index"
      - WebPhpDashboardPage loads without critical JavaScript or HTTP errors and is accessible under the authenticated session
   - System loads dashboard content including the search field and user profile dropdown— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System loads dashboard content including the search field and user profile dropdown">>
      - WebPhpDashboardPage_ctrl_auto is visible and represents main dashboard content region
      - Dashboard header area shows user profile section and any search-related controls as part of WebPhpDashboardPage_ctrl_auto
   - User views the dashboard page content— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the dashboard page content">>
      - Dashboard widgets or content within WebPhpDashboardPage_ctrl_auto are rendered and readable
      - No controls allowing configuration changes or data modification are visible to the administrative user in this context
   - User opens the user profile dropdown from the top navigation header— [WebPhpDashboardPage | click | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User opens the user profile dropdown from the top navigation header">>
      - Clicking the user profile area within WebPhpDashboardPage_ctrl_auto expands a dropdown menu
      - Expanded dropdown menu contains a visible option associated with WebPhpDashboardPage_mnu_Logout
   - User clicks the "Logout" link in the user profile dropdown— [WebPhpDashboardPage | click | WebPhpDashboardPage_mnu_Logout]
      - Clicking WebPhpDashboardPage_mnu_Logout sends a request to the logout endpoint (e.g., "/web/index.php/auth/logout")
      - Server invalidates the current authenticated session and clears any session cookies or tokens
   - System processes logout and redirects the user back to the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - After logout, browser URL becomes "/web/index.php/auth/login" and WebPhpLoginPage is loaded
      - Subsequent direct navigation to "/web/index.php/dashboard/index" results in redirect back to WebPhpLoginPage due to missing valid session
   - System logs the login attempt, successful login, and logout action with actor and timestamps— [WebPhpLoginPage | assert_text]
      - Audit log contains entries for login attempt and successful login for username "Admin" with timestamps
      - Audit log contains an entry for logout action for username "Admin" including session termination timestamp
@scenario_login_page_form_elements_and_required_inputs_rule_br_input_001
Test Scenario: Login page form elements and required inputs (Rule: BR-INPUT-001)
   As a USER I want to Verifies login form elements and submits with valid inputs so that Ensures login form fields and controls are present and accept valid input before authentication … having permissions Requires ability to view login page and submit login form
   - User navigates to the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - WebPhpLoginPage loads successfully at URL "/web/index.php/auth/login" with HTTP 200 response
      - Login form container (WebPhpLoginPage_ctrl_auto) is visible on WebPhpLoginPage
   - User verifies the presence of the hidden "token" field on the login form— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies the presence of the hidden "token" field on the login form">>
      - DOM within WebPhpLoginPage_ctrl_auto contains a hidden input element representing the token field
      - Token field value is non-empty prior to form submission as inspected via DOM or developer tools
   - User verifies the "Username" and "Password" fields and the "Login" button are present— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies the "Username" and "Password" fields and the "Login" button are present">>
      - WebPhpLoginPage_txt_Username, WebPhpLoginPage_txt_Password, and WebPhpLoginPage_btn_Login are present in WebPhpLoginPage_ctrl_auto
      - All three controls are visible and enabled for interaction (not disabled or hidden)
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username value equals "Admin" after typing
      - No required-field error or visual validation indicator appears for WebPhpLoginPage_txt_Username
   - User enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password value equals "admin123" after typing (as inspected via test framework, not UI text)
      - No required-field error or visual validation indicator appears for WebPhpLoginPage_txt_Password
   - User clicks the "Login" button to submit the form with both fields filled— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login submits the login form with non-empty username and password values
      - Form submission is accepted for server-side authentication (no client-side blocking or validation errors shown)
@scenario_login_with_missing_username_shows_error_rule_br_error_001_br_input_001
Test Scenario: Login with missing username shows error (Rule: BR-ERROR-001, BR-INPUT-001)
   As a USER I want to Attempts login without entering a username so that Verifies that missing username prevents authentication and shows an actionable error … having permissions Requires ability to view login page and submit login form
   - User is on the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page at "/web/index.php/auth/login"">>
      - WebPhpLoginPage is loaded at URL "/web/index.php/auth/login"
      - Login form container WebPhpLoginPage_ctrl_auto is visible on the page
   - User leaves the username field empty— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username]
      - WebPhpLoginPage_txt_Username value is an empty string after the step
      - No auto-filled or browser-suggested value remains in WebPhpLoginPage_txt_Username
   - User enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password value equals "admin123" after typing
      - No required-field error is displayed for WebPhpLoginPage_txt_Password before form submission
   - User clicks the "Login" button with an empty username— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login with empty WebPhpLoginPage_txt_Username does not navigate away from WebPhpLoginPage
      - No authenticated session cookie or token is created for the user after submission
   - System displays an error indicating that the username is required— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System displays an error indicating that the username is required">>
      - An error message element associated with WebPhpLoginPage_txt_Username is visible indicating username is required
      - Error message remains visible until a non-empty value is entered into WebPhpLoginPage_txt_Username and validation passes
@scenario_login_with_missing_password_shows_error_rule_br_error_001_br_input_001
Test Scenario: Login with missing password shows error (Rule: BR-ERROR-001, BR-INPUT-001)
   As a USER I want to Attempts login without entering a password so that Verifies that missing password prevents authentication and shows an actionable error … having permissions Requires ability to view login page and submit login form
   - User is on the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page at "/web/index.php/auth/login"">>
      - WebPhpLoginPage is loaded at URL "/web/index.php/auth/login"
      - Login form container WebPhpLoginPage_ctrl_auto is visible on the page
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username value equals "Admin" after typing
      - No required-field error is displayed for WebPhpLoginPage_txt_Username before form submission
   - User leaves the password field empty— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password]
      - WebPhpLoginPage_txt_Password value is an empty string after the step
      - No auto-filled or browser-suggested value remains in WebPhpLoginPage_txt_Password
   - User clicks the "Login" button with an empty password— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login with empty WebPhpLoginPage_txt_Password does not navigate away from WebPhpLoginPage
      - No authenticated session cookie or token is created for the user after submission
   - System displays an error indicating that the password is required— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System displays an error indicating that the password is required">>
      - An error message element associated with WebPhpLoginPage_txt_Password is visible indicating password is required
      - Error message remains visible until a non-empty value is entered into WebPhpLoginPage_txt_Password and validation passes
@scenario_login_with_invalid_credentials_shows_authentication_error_rule_br_error_001_br_auth_001
Test Scenario: Login with invalid credentials shows authentication error (Rule: BR-ERROR-001, BR-AUTH-001)
   As a USER I want to Attempts login with syntactically valid but incorrect credentials so that Ensures invalid credentials do not grant access and show a clear error message … having permissions Requires ability to view login page and submit login form
   - User is on the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page at "/web/index.php/auth/login"">>
      - WebPhpLoginPage is loaded at URL "/web/index.php/auth/login"
      - Login form container WebPhpLoginPage_ctrl_auto is visible on the page
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username value equals "Admin" after typing
      - No required-field error is displayed for WebPhpLoginPage_txt_Username
   - User enters "admin123" in the password field but backend treats them as invalid credentials for this test— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password value equals "admin123" after typing
      - No required-field error is displayed for WebPhpLoginPage_txt_Password
   - User clicks the "Login" button with these credentials— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login sends credentials to authentication service which returns failure for this test data
      - Browser remains on WebPhpLoginPage at "/web/index.php/auth/login" and does not navigate to "/web/index.php/dashboard/index"
   - System displays an error indicating that the credentials are invalid— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System displays an error indicating that the credentials are invalid">>
      - An error message element associated with the login form is visible indicating invalid username or password
      - No authenticated session cookie or token is created for the user after the failed login attempt
@scenario_login_blocked_when_hidden_token_is_invalid_or_missing_rule_br_input_002
Test Scenario: Login blocked when hidden token is invalid or missing (Rule: BR-INPUT-002)
   As a USER I want to Attempts login when the hidden token is invalid or absent so that Verifies that token validation prevents login and shows an appropriate error … having permissions Requires ability to view login page and submit login form
   - User is on the login page at "/web/index.php/auth/login" with an invalid or missing hidden token— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page at "/web/index.php/auth/login" with an invalid or missing hidden token">>
      - WebPhpLoginPage is loaded at URL "/web/index.php/auth/login"
      - Hidden token input within WebPhpLoginPage_ctrl_auto is either missing or has a value configured to fail server-side validation for this test
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username value equals "Admin" after typing
      - No client-side error indicator is shown for WebPhpLoginPage_txt_Username
   - User enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password value equals "admin123" after typing
      - No client-side error indicator is shown for WebPhpLoginPage_txt_Password
   - User clicks the "Login" button with the invalid or missing token— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - Clicking WebPhpLoginPage_btn_Login sends a login request that the server rejects due to invalid or missing token
      - Browser remains on WebPhpLoginPage and does not navigate to "/web/index.php/dashboard/index"
   - System displays an error indicating that the login request could not be processed and the user should retry— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System displays an error indicating that the login request could not be processed and the user should retry">>
      - An error message element associated with the login form is visible explaining that the login request could not be processed and should be retried
      - No authenticated session cookie or token is created for the user after the rejected login attempt
@scenario_dashboard_access_requires_valid_authenticated_session_rule_br_auth_001_br_nav_002
Test Scenario: Dashboard access requires valid authenticated session (Rule: BR-AUTH-001, BR-NAV-002)
   As a ADMINISTRATIVE USER I want to Attempts to access the dashboard directly without a valid session so that Ensures unauthenticated access to the dashboard is blocked and redirected to login … having permissions Requires ability to navigate to dashboard URL; no authenticated session present
   - User has no active authenticated session— [WebPhpLoginPage | assert_text]
      - Test setup confirms absence of authentication cookie or token in the browser
      - Session store or server-side inspection indicates no active session for the user
   - User navigates directly to the dashboard URL "/web/index.php/dashboard/index"— [WebPhpDashboardPage | navigate | data: /web/index.php/dashboard/index]
      - Browser issues a request to "/web/index.php/dashboard/index" without valid authentication credentials
      - Server detects absence of a valid session and does not render full dashboard content
   - System denies access and redirects the user to the login page at "/web/index.php/auth/login"— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - Browser is redirected from "/web/index.php/dashboard/index" to "/web/index.php/auth/login"
      - No dashboard content is visible either before or after the redirect; WebPhpLoginPage is displayed instead
@scenario_dashboard_renders_correctly_after_successful_login_rule_br_dash_001
Test Scenario: Dashboard renders correctly after successful login (Rule: BR-DASH-001)
   As a ADMINISTRATIVE USER I want to Logs in successfully and inspects dashboard controls so that Verifies dashboard page loads with primary controls after authentication … having permissions Requires valid authenticated session and access to dashboard in read-only mode
   - User has successfully logged in and is redirected to "/web/index.php/dashboard/index"— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User has successfully logged in and is redirected to "/web/index.php/dashboard/index"">>
      - Current browser URL is "/web/index.php/dashboard/index" and WebPhpDashboardPage is loaded under an active session
      - HTTP response for the dashboard page is successful (e.g., status 200) and WebPhpDashboardPage_ctrl_auto is visible
   - User verifies that the dashboard search field is visible— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies that the dashboard search field is visible">>
      - Search input control within WebPhpDashboardPage_ctrl_auto is visible on WebPhpDashboardPage
      - Search input is enabled for text entry and not read-only
   - User verifies that the user profile dropdown is visible in the top navigation header— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies that the user profile dropdown is visible in the top navigation header">>
      - User profile dropdown area within WebPhpDashboardPage_ctrl_auto is visible in the top navigation header
      - User profile dropdown control is enabled for clicking and can be expanded
@scenario_logout_from_dashboard_terminates_session_and_redirects_to_login_rule_br_nav_003_br_session_001
Test Scenario: Logout from dashboard terminates session and redirects to login (Rule: BR-NAV-003, BR-SESSION-001)
   As a ADMINISTRATIVE USER I want to Uses the user profile dropdown to log out from the dashboard so that Ensures logout invalidates the session and returns the user to the login page … having permissions Requires active authenticated session and access to dashboard and logout functionality
   - User is on the dashboard page at "/web/index.php/dashboard/index" with an active session— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the dashboard page at "/web/index.php/dashboard/index" with an active session">>
      - Current browser URL is "/web/index.php/dashboard/index" and WebPhpDashboardPage_ctrl_auto is visible
      - Session store or server-side inspection indicates an active authenticated session for the user
   - User opens the user profile dropdown in the top navigation header— [WebPhpDashboardPage | click | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User opens the user profile dropdown in the top navigation header">>
      - Clicking the user profile area within WebPhpDashboardPage_ctrl_auto expands the dropdown menu
      - Expanded dropdown menu shows a visible option corresponding to WebPhpDashboardPage_mnu_Logout
   - User clicks the "Logout" link in the dropdown— [WebPhpDashboardPage | click | WebPhpDashboardPage_mnu_Logout]
      - Clicking WebPhpDashboardPage_mnu_Logout invokes the logout endpoint (e.g., "/web/index.php/auth/logout")
      - Server marks the current session as terminated and clears any authentication cookies or tokens
   - System redirects the user to the login page at "/web/index.php/auth/login" after logout— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - After logout, browser URL becomes "/web/index.php/auth/login" and WebPhpLoginPage is displayed
      - Any attempt to access "/web/index.php/dashboard/index" now results in redirect back to WebPhpLoginPage due to missing valid session
Roles (reused across scenarios):
- ADMINISTRATIVE USER: Authenticated administrative user who can log in via the login page, access the dashboard in read-only mode, open the user profile dropdown, and log out, but cannot access the dashboard without authentication or modify dashboard configuration.
- USER: Standard user with the same capabilities as the administrative user in this flow: can log in, view the dashboard in read-only mode, use the user profile dropdown, and log out, but cannot access the dashboard without authentication or modify dashboard configuration.