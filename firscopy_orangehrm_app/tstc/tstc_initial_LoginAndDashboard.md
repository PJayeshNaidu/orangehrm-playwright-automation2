Login, Dashboard Access, and Logout Flow

@scenario_end_to_end_login_to_dashboard_and_logout_rule_br_nav_001_br_nav_003
Test Scenario: End-to-end login to dashboard and logout (Rule: BR-NAV-001, BR-NAV-003)
   As a ADMINISTRATIVE USER I want to Logs in with valid credentials, views the dashboard, and logs out so that Verifies full authenticated navigation from login to dashboard and back to login after logout
   - Given the user navigates to the login page at "/web/index.php/auth/login"
      - The browser loads "/web/index.php/auth/login" successfully
      - The login form container is present on "/web/index.php/auth/login"
   - When the user views the login form on the login page
      - The login form is visible on "/web/index.php/auth/login"
      - The login form contains username, password, and Login button controls
   - Then the user verifies the "Username" field is visible on the login page
      - The username input field is visible on "/web/index.php/auth/login"
      - The username input field is enabled for text entry
   - Then the user verifies the "Password" field is visible on the login page
      - The password input field is visible on "/web/index.php/auth/login"
      - The password input field is enabled for password entry
   - Then the user verifies the "Login" button is visible on the login page
      - The Login button is visible on "/web/index.php/auth/login"
      - The Login button is enabled for clicking
   - When the user enters "Admin" in the username field
      - The username input value on "/web/index.php/auth/login" equals "Admin"
      - No client-side validation error is shown for the username field after entry
   - When the user enters "admin123" in the password field
      - The password input value on "/web/index.php/auth/login" equals "admin123"
      - No client-side validation error is shown for the password field after entry
   - When the user clicks the "Login" button to submit the login form
      - A login request is submitted from "/web/index.php/auth/login" with username "Admin" and password "admin123"
      - The hidden token field is included in the submitted form payload
   - Then the system validates the submitted credentials and establishes an authenticated session
      - The authentication service returns success for username "Admin" and password "admin123"
      - A new active session is created and associated with the authenticated user (Rule: BR-SESSION-001)
   - Then the system redirects the user to the dashboard page at "/web/index.php/dashboard/index" after successful login
      - The browser URL changes from "/web/index.php/auth/login" to "/web/index.php/dashboard/index" (Rule: BR-NAV-001)
      - The dashboard page loads without critical errors and is accessible under the active session
   - Then the system loads dashboard content including the search field and user profile dropdown
      - The search text field is visible on "/web/index.php/dashboard/index" (Rule: BR-DASH-001)
      - The user profile dropdown control is visible in the top navigation header
   - When the user views the dashboard page content
      - Dashboard widgets or content are rendered in read-only mode
      - No unauthorized modification controls are available to the user on "/web/index.php/dashboard/index"
   - When the user opens the user profile dropdown from the top navigation header
      - Clicking the user profile dropdown expands a menu on "/web/index.php/dashboard/index" (Rule: BR-DASH-002)
      - The expanded dropdown menu contains a visible Logout option
   - When the user clicks the "Logout" link in the user profile dropdown
      - A logout request is sent via the logout endpoint (e.g., "/web/index.php/auth/logout") (Rule: BR-NAV-003)
      - The current authenticated session is invalidated on the server (Rule: BR-SESSION-001)
   - Then the system processes logout and redirects the user back to the login page at "/web/index.php/auth/login"
      - After logout, the browser URL becomes "/web/index.php/auth/login" (Rule: BR-NAV-003)
      - Subsequent attempts to access "/web/index.php/dashboard/index" without re-authentication result in redirection to "/web/index.php/auth/login" (Rule: BR-NAV-002)
   - Then the system logs the login attempt, successful login, and logout action with actor and timestamps
      - An audit log entry exists for the login attempt and successful login for username "Admin" (Rule: BR-LOG-001)
      - An audit log entry exists for the logout action for username "Admin" with a termination timestamp (Rule: BR-LOG-001)

@scenario_login_page_form_elements_and_required_inputs_rule_br_input_001
Test Scenario: Login page form elements and required inputs (Rule: BR-INPUT-001)
   As a USER I want to Verifies login form elements and submits with valid inputs so that Ensures login form fields and controls are present and accept valid input before authentication
   - Given the user navigates to the login page at "/web/index.php/auth/login"
      - The login page at "/web/index.php/auth/login" loads successfully
      - The login form container is visible on the page
   - Then the user verifies the presence of the hidden "token" field on the login form
      - A hidden input named "token" exists in the login form on "/web/index.php/auth/login"
      - The token field has a non-empty value prior to form submission
   - Then the user verifies the "Username" and "Password" fields and the "Login" button are present
      - Username and password inputs and the Login button are visible on "/web/index.php/auth/login"
      - All three controls are enabled for interaction
   - When the user enters "Admin" in the username field
      - The username input value equals "Admin" on "/web/index.php/auth/login"
      - No required-field error is displayed for the username field
   - When the user enters "admin123" in the password field
      - The password input value equals "admin123" on "/web/index.php/auth/login"
      - No required-field error is displayed for the password field
   - When the user clicks the "Login" button to submit the form with both fields filled
      - The login form submission includes non-empty username and password values (Rule: BR-INPUT-001)
      - The form submission is accepted for server-side authentication processing

@scenario_login_with_missing_username_shows_error_rule_br_error_001_br_input_001
Test Scenario: Login with missing username shows error (Rule: BR-ERROR-001, BR-INPUT-001)
   As a USER I want to Attempts login without entering a username so that Verifies that missing username prevents authentication and shows an actionable error
   - Given the user is on the login page at "/web/index.php/auth/login"
      - The login page at "/web/index.php/auth/login" is loaded
      - The login form is visible
   - When the user leaves the username field empty
      - The username input value is empty on "/web/index.php/auth/login"
      - No auto-filled value appears in the username field
   - When the user enters "admin123" in the password field
      - The password input value equals "admin123" on "/web/index.php/auth/login"
      - No required-field error is displayed for the password field before submission
   - When the user clicks the "Login" button with an empty username
      - The system does not navigate away from "/web/index.php/auth/login" after submission
      - No authenticated session is created for the user (Rule: BR-INPUT-001)
   - Then the system displays an error indicating that the username is required
      - An error message is shown near the username field stating that username is required (Rule: BR-ERROR-001)
      - The error message persists until a non-empty username is entered

@scenario_login_with_missing_password_shows_error_rule_br_error_001_br_input_001
Test Scenario: Login with missing password shows error (Rule: BR-ERROR-001, BR-INPUT-001)
   As a USER I want to Attempts login without entering a password so that Verifies that missing password prevents authentication and shows an actionable error
   - Given the user is on the login page at "/web/index.php/auth/login"
      - The login page at "/web/index.php/auth/login" is loaded
      - The login form is visible
   - When the user enters "Admin" in the username field
      - The username input value equals "Admin" on "/web/index.php/auth/login"
      - No required-field error is displayed for the username field before submission
   - When the user leaves the password field empty
      - The password input value is empty on "/web/index.php/auth/login"
      - No auto-filled value appears in the password field
   - When the user clicks the "Login" button with an empty password
      - The system does not navigate away from "/web/index.php/auth/login" after submission
      - No authenticated session is created for the user (Rule: BR-INPUT-001)
   - Then the system displays an error indicating that the password is required
      - An error message is shown near the password field stating that password is required (Rule: BR-ERROR-001)
      - The error message persists until a non-empty password is entered

@scenario_login_with_invalid_credentials_shows_authentication_error_rule_br_error_001_br_auth_001
Test Scenario: Login with invalid credentials shows authentication error (Rule: BR-ERROR-001, BR-AUTH-001)
   As a USER I want to Attempts login with syntactically valid but incorrect credentials so that Ensures invalid credentials do not grant access and show a clear error message
   - Given the user is on the login page at "/web/index.php/auth/login"
      - The login page at "/web/index.php/auth/login" is loaded
      - The login form is visible
   - When the user enters "Admin" in the username field
      - The username input value equals "Admin" on "/web/index.php/auth/login"
      - No required-field error is displayed for the username field
   - When the user enters "admin123" in the password field but the backend treats them as invalid credentials for this test
      - The password input value equals "admin123" on "/web/index.php/auth/login"
      - No required-field error is displayed for the password field
   - When the user clicks the "Login" button with these credentials
      - The authentication service returns failure for the submitted credentials
      - The browser remains on "/web/index.php/auth/login" and does not navigate to "/web/index.php/dashboard/index" (Rule: BR-AUTH-001)
   - Then the system displays an error indicating that the credentials are invalid
      - An error message is shown stating that the username or password is invalid (Rule: BR-ERROR-001)
      - No authenticated session is created for the user

@scenario_login_blocked_when_hidden_token_is_invalid_or_missing_rule_br_input_002
Test Scenario: Login blocked when hidden token is invalid or missing (Rule: BR-INPUT-002)
   As a USER I want to Attempts login when the hidden token is invalid or absent so that Verifies that token validation prevents login and shows an appropriate error
   - Given the user is on the login page at "/web/index.php/auth/login" with an invalid or missing hidden token
      - The hidden token input is either missing or has an invalid value on "/web/index.php/auth/login"
      - The test setup ensures the token will fail server-side validation (Rule: BR-INPUT-002)
   - When the user enters "Admin" in the username field
      - The username input value equals "Admin" on "/web/index.php/auth/login"
      - No client-side error is shown for the username field
   - When the user enters "admin123" in the password field
      - The password input value equals "admin123" on "/web/index.php/auth/login"
      - No client-side error is shown for the password field
   - When the user clicks the "Login" button with the invalid or missing token
      - The server rejects the login request due to invalid or missing token (Rule: BR-INPUT-002)
      - The browser remains on "/web/index.php/auth/login" and does not navigate to "/web/index.php/dashboard/index"
   - Then the system displays an error indicating that the login request could not be processed and the user should retry
      - An error message is shown explaining that the login request could not be processed and should be retried (Rule: BR-ERROR-001)
      - No authenticated session is created for the user

@scenario_dashboard_access_requires_valid_authenticated_session_rule_br_auth_001_br_nav_002
Test Scenario: Dashboard access requires valid authenticated session (Rule: BR-AUTH-001, BR-NAV-002)
   As a ADMINISTRATIVE USER I want to Attempts to access the dashboard directly without a valid session so that Ensures unauthenticated access to the dashboard is blocked and redirected to login
   - Given the user has no active authenticated session
      - The session store indicates no active session for the user (Rule: BR-SESSION-001)
      - No authentication cookie or token is present for the user
   - When the user navigates directly to the dashboard URL "/web/index.php/dashboard/index"
      - A request is made to "/web/index.php/dashboard/index" without valid authentication (Rule: BR-AUTH-001)
      - The server detects the absence of a valid session
   - Then the system denies access and redirects the user to the login page at "/web/index.php/auth/login"
      - The browser is redirected from "/web/index.php/dashboard/index" to "/web/index.php/auth/login" (Rule: BR-NAV-002)
      - No dashboard content is rendered before or after the redirect

@scenario_dashboard_renders_correctly_after_successful_login_rule_br_dash_001
Test Scenario: Dashboard renders correctly after successful login (Rule: BR-DASH-001)
   As a ADMINISTRATIVE USER I want to Logs in successfully and inspects dashboard controls so that Verifies dashboard page loads with primary controls after authentication
   - Given the user has successfully logged in and is redirected to "/web/index.php/dashboard/index"
      - The current URL is "/web/index.php/dashboard/index" under an active session (Rule: BR-SESSION-001)
      - The HTTP response for the dashboard page is successful (e.g., status 200)
   - Then the user verifies that the dashboard search field is visible
      - The search text input is visible on "/web/index.php/dashboard/index" (Rule: BR-DASH-001)
      - The search input is enabled for text entry
   - Then the user verifies that the user profile dropdown is visible in the top navigation header
      - The user profile dropdown control is visible on "/web/index.php/dashboard/index" (Rule: BR-DASH-002)
      - The dropdown control is enabled for clicking

@scenario_logout_from_dashboard_terminates_session_and_redirects_to_login_rule_br_nav_003_br_session_001
Test Scenario: Logout from dashboard terminates session and redirects to login (Rule: BR-NAV-003, BR-SESSION-001)
   As a ADMINISTRATIVE USER I want to Uses the user profile dropdown to log out from the dashboard so that Ensures logout invalidates the session and returns the user to the login page
   - Given the user is on the dashboard page at "/web/index.php/dashboard/index" with an active session
      - The current URL is "/web/index.php/dashboard/index"
      - The session store indicates an active authenticated session for the user (Rule: BR-SESSION-001)
   - When the user opens the user profile dropdown in the top navigation header
      - The user profile dropdown expands and displays menu options (Rule: BR-DASH-002)
      - A Logout option is visible in the dropdown menu
   - When the user clicks the "Logout" link in the dropdown
      - The logout endpoint (e.g., "/web/index.php/auth/logout") is invoked (Rule: BR-NAV-003)
      - The server marks the current session as terminated (Rule: BR-SESSION-001)
   - Then the system redirects the user to the login page at "/web/index.php/auth/login" after logout
      - The browser URL becomes "/web/index.php/auth/login" after logout (Rule: BR-NAV-003)
      - Attempting to access "/web/index.php/dashboard/index" now results in redirection back to "/web/index.php/auth/login" (Rule: BR-NAV-002)
Roles (reused across scenarios):
- ADMINISTRATIVE USER: Authenticated administrative user who can log in via the login page, access the dashboard in read-only mode, open the user profile dropdown, and log out, but cannot access the dashboard without authentication or modify dashboard configuration.
- USER: Standard user with the same capabilities as the administrative user in this flow: can log in, view the dashboard in read-only mode, use the user profile dropdown, and log out, but cannot access the dashboard without authentication or modify dashboard configuration.
