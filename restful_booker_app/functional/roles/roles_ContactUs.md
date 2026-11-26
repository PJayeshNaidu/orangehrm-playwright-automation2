GUEST_USER
- Can view the hotel website home page
- Can scroll to and view the contact section on the hotel website
- Can view contact form fields: Name, Email, Phone, Subject, Description
- Can enter Name into the contact form
- Can enter Email into the contact form
- Can enter Phone into the contact form
- Can enter Subject into the contact form
- Can enter Description into the contact form
- Can click the Submit button to send a contact inquiry
- Can trigger client-side validation for contact form fields
- Can view confirmation message after successful contact inquiry submission
- Can view error messages if contact form submission fails
- Can navigate to the Admin panel login page via the footer link
- Cannot access admin rooms overview dashboard without valid admin credentials
- Cannot view or modify any administrative data without logging in as ADMIN_USER
- Cannot modify website structure or contact form configuration
- Cannot view other users’ contact inquiries

ADMIN_USER
- Can view the Admin panel login page
- Can enter admin username and password on the Admin login form
- Can submit Admin login credentials for authentication
- Can access the admin rooms overview dashboard after successful login
- Can view rooms overview data on the admin dashboard
- Can view a list or summary of room availability and status on the admin dashboard
- Can navigate within the admin panel pages related to rooms overview
- Can click Logout to terminate the administrative session
- Can view post-logout confirmation or redirect to the Admin login page
- Cannot access the admin rooms overview dashboard before successful authentication
- Cannot submit contact inquiries from within the admin panel interface (contact form is on public site)
- Cannot modify guest contact form submissions from the public contact section (view-only in this scenario)
- Cannot modify core authentication mechanisms (login/logout endpoints) from the UI
- Cannot perform non-rooms-related administrative actions not exposed on the rooms overview dashboard in this scenario

```json
{
  "feature_name": "Hotel Website Contact Section and Admin Rooms Overview Access",
  "roles": [
    {
      "role_name": "GUEST_USER",
      "endpoints": [
        "GET /",
        "GET /contact",
        "POST /contact/submit",
        "GET /contact/confirmation",
        "GET /admin/login"
      ],
      "pages": [
        "Home Page",
        "Contact Section",
        "Contact Confirmation Page",
        "Admin Login Page"
      ],
      "capabilities_summary": "Can view and use the contact section to submit an inquiry and see confirmation; can navigate to the Admin login page but cannot access admin rooms overview or modify administrative data."
    },
    {
      "role_name": "ADMIN_USER",
      "endpoints": [
        "GET /admin/login",
        "POST /admin/login",
        "GET /admin/rooms-overview",
        "POST /admin/logout"
      ],
      "pages": [
        "Admin Login Page",
        "Admin Rooms Overview Dashboard",
        "Admin Logout Redirect Page"
      ],
      "capabilities_summary": "Can authenticate into the admin portal, view the rooms overview dashboard, and log out; cannot access admin rooms overview without login or modify guest contact form submissions from the admin interface in this scenario."
    }
  ],
  "tests": [
    {
      "id": "T1",
      "title": "Guest submits contact inquiry successfully",
      "description": "Verify that a guest user can navigate to the hotel website, scroll to the contact section, fill in Name, Email, Phone, Subject, and Description, click Submit, and see a confirmation of successful inquiry submission."
    },
    {
      "id": "T2",
      "title": "Guest cannot access admin rooms overview without login",
      "description": "Verify that a guest user who navigates to the Admin panel via the footer link is presented with the Admin login page and cannot directly access the admin rooms overview dashboard."
    },
    {
      "id": "T3",
      "title": "Admin logs in and views rooms overview dashboard",
      "description": "Verify that an admin user can log into the Admin portal with valid credentials and is able to view the admin rooms overview dashboard."
    },
    {
      "id": "T4",
      "title": "Admin logout terminates session",
      "description": "Verify that clicking Logout in the Admin portal terminates the administrative session and redirects the user to a non-authenticated state (e.g., Admin login page)."
    }
  ],
  "acceptance_criteria": [
    "Guest user can access the contact section from the hotel website and all contact form fields (Name, Email, Phone, Subject, Description) are visible and editable.",
    "Submitting a valid contact inquiry displays a clear confirmation message and persists the inquiry on the backend (or triggers the configured handling mechanism).",
    "Invalid or incomplete contact form submissions show appropriate error messages and do not proceed to confirmation.",
    "Guest user navigating to the Admin panel via the footer link is shown the Admin login page and is blocked from accessing the rooms overview dashboard without authentication.",
    "Admin user with valid credentials can successfully log in and see the rooms overview dashboard with room data displayed.",
    "Admin user can log out from the admin portal, and the session is terminated such that revisiting the rooms overview requires re-authentication."
  ],
  "priority": "High"
}
```