ADMINISTRATIVE USER
- Can view the login page at /web/index.php/auth/login
- Can enter username into the Username input field on the login page
- Can enter password into the Password input field on the login page
- Can submit credentials using the Login button on the login page
- Can authenticate with valid credentials and start a logged-in session
- Can access and view the dashboard page at /web/index.php/dashboard/index
- Can view dashboard widgets and content in a read-only manner
- Can open the user profile dropdown in the top navigation header on the dashboard page
- Can initiate logout using the Logout link in the user profile dropdown
- Can end the current session and be redirected back to the login page after logout
- Cannot access the dashboard page at /web/index.php/dashboard/index without successful authentication
- Cannot modify dashboard widgets or underlying dashboard configuration from this flow
- Cannot perform any actions beyond login, dashboard access, profile dropdown usage, and logout within this scenario

USER
- Can view the login page at /web/index.php/auth/login
- Can enter username into the Username input field on the login page
- Can enter password into the Password input field on the login page
- Can submit credentials using the Login button on the login page
- Can authenticate with valid credentials and start a logged-in session
- Can access and view the dashboard page at /web/index.php/dashboard/index
- Can view dashboard widgets and content in a read-only manner
- Can open the user profile dropdown in the top navigation header on the dashboard page
- Can initiate logout using the Logout link in the user profile dropdown
- Can end the current session and be redirected back to the login page after logout
- Cannot access the dashboard page at /web/index.php/dashboard/index without successful authentication
- Cannot modify dashboard widgets or underlying dashboard configuration from this flow
- Cannot perform any actions beyond login, dashboard access, profile dropdown usage, and logout within this scenario

```json
{
  "feature_name": "Login, Dashboard Access, and Logout Flow",
  "roles": [
    {
      "role_name": "ADMINISTRATIVE USER",
      "endpoints": [
        "/web/index.php/auth/login",
        "/web/index.php/dashboard/index"
      ],
      "pages": [
        "Login Page",
        "Dashboard Page"
      ],
      "capabilities_summary": "Can authenticate with valid credentials using the login form, access and view the dashboard, open the user profile dropdown, initiate logout, and be redirected back to the login page; cannot access the dashboard without authentication or modify dashboard configuration within this scenario."
    },
    {
      "role_name": "USER",
      "endpoints": [
        "/web/index.php/auth/login",
        "/web/index.php/dashboard/index"
      ],
      "pages": [
        "Login Page",
        "Dashboard Page"
      ],
      "capabilities_summary": "Can authenticate with valid credentials using the login form, access and view the dashboard, open the user profile dropdown, initiate logout, and be redirected back to the login page; cannot access the dashboard without authentication or modify dashboard configuration within this scenario."
    }
  ],
  "tests": [
    {
      "id": "T001",
      "title": "Successful login with valid administrative credentials",
      "description": "Verify that an administrative user can load the login page, enter valid credentials (Admin / admin123), submit the login form, and is redirected to the dashboard page at /web/index.php/dashboard/index."
    },
    {
      "id": "T002",
      "title": "Dashboard visibility after authentication",
      "description": "Verify that after successful login, the dashboard page renders correctly, including visible dashboard content and the user profile dropdown in the top navigation header."
    },
    {
      "id": "T003",
      "title": "Logout via user profile dropdown",
      "description": "Verify that the user can open the user profile dropdown on the dashboard, click the Logout link, the session is terminated, and the user is redirected back to the login page at /web/index.php/auth/login."
    },
    {
      "id": "T004",
      "title": "Dashboard access restriction without authentication",
      "description": "Verify that accessing /web/index.php/dashboard/index directly without an active authenticated session redirects the user to the login page and does not display the dashboard."
    }
  ],
  "acceptance_criteria": [
    "Login page at /web/index.php/auth/login is accessible and displays Username, Password inputs, and Login button.",
    "Submitting valid credentials (Admin / admin123) from the login page successfully authenticates the user and redirects to /web/index.php/dashboard/index.",
    "Dashboard page loads after authentication and displays dashboard content and the user profile dropdown in the top navigation header.",
    "User profile dropdown can be opened from the dashboard and contains a functional Logout link.",
    "Clicking the Logout link terminates the session and redirects the user back to the login page at /web/index.php/auth/login.",
    "Attempting to access /web/index.php/dashboard/index without an authenticated session does not show the dashboard and results in redirection to the login page."
  ],
  "priority": "High"
}
```