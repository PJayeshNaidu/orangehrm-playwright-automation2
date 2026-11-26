GUEST_USER
- Can navigate to the hotel website home page
- Can scroll to the contact section on the hotel website
- Can view the contact section fields (Name, Email, Phone, Subject, Description)
- Can enter Name into the contact form
- Can enter Email into the contact form
- Can enter Phone into the contact form
- Can enter Subject into the contact form
- Can enter Description into the contact form
- Can click the Submit button on the contact form
- Can submit an inquiry with provided contact details and message
- Can view confirmation of successful inquiry submission
- Can view validation errors if required contact form fields are missing or invalid
- Can navigate to the Admin panel link in the footer
- Cannot access the Admin portal dashboard without valid admin credentials
- Cannot view or modify admin rooms overview dashboard
- Cannot manage or modify hotel room data from the contact section
- Cannot view other users’ inquiries from the contact section
- Cannot log out of the Admin portal (no active admin session)

ADMIN_USER
- Can navigate to the hotel website home page
- Can scroll to the contact section on the hotel website
- Can view the contact section fields (Name, Email, Phone, Subject, Description)
- Can submit an inquiry via the contact form as an authenticated admin user
- Can view confirmation of successful inquiry submission
- Can navigate to the Admin panel via the footer link
- Can view the Admin login page
- Can enter admin username on the Admin login page
- Can enter admin password on the Admin login page
- Can click Login to authenticate to the Admin portal
- Can access the admin rooms overview dashboard after successful login
- Can view the rooms overview dashboard data (view-only)
- Cannot modify room data from the rooms overview dashboard (view-only)
- Can click Logout to terminate the administrative session
- Can view post-logout confirmation or redirect page
- Cannot access the admin rooms overview dashboard after logout
- Cannot submit contact form inquiries on behalf of other users without using the contact section
- Cannot modify submitted inquiries from the contact section via the public website pages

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
        "GET /admin",
        "GET /admin/login"
      ],
      "pages": [
        "Hotel Home Page",
        "Contact Section",
        "Contact Submission Confirmation",
        "Admin Panel Link (Footer)",
        "Admin Login Page (unauthenticated view only)"
      ],
      "capabilities_summary": "Guest users can navigate to the hotel website, scroll to and complete the contact form, submit inquiries, and view submission confirmation. They can see the Admin panel link but cannot access or view the admin rooms overview dashboard or modify any admin data."
    },
    {
      "role_name": "ADMIN_USER",
      "endpoints": [
        "GET /",
        "GET /contact",
        "POST /contact/submit",
        "GET /admin",
        "POST /admin/login",
        "GET /admin/rooms",
        "POST /admin/logout"
      ],
      "pages": [
        "Hotel Home Page",
        "Contact Section",
        "Contact Submission Confirmation",
        "Admin Panel Link (Footer)",
        "Admin Login Page",
        "Admin Rooms Overview Dashboard",
        "Admin Logout Confirmation/Redirect Page"
      ],
      "capabilities_summary": "Admin users can use the public contact section like guests, and additionally can log into the Admin portal via the footer link, view the rooms overview dashboard in a view-only capacity, and log out to terminate the administrative session."
    }
  ],
  "tests": [
    {
      "id": "T1",
      "title": "Guest submits contact inquiry successfully",
      "description": "Verify that a guest user can navigate to the hotel website, scroll to the contact section, enter Name 'Jane Doe', Email 'jane.doe@example.com', Phone '012345678901', Subject 'Booking Inquiry for Suite', and Description 'Hello, I would like to inquire about suite availability and check-in policies.', click Submit, and see a confirmation of successful inquiry submission."
    },
    {
      "id": "T2",
      "title": "Guest cannot access admin rooms overview dashboard",
      "description": "Verify that a guest user who clicks the Admin panel link in the footer is either redirected to the Admin login page or blocked from directly accessing the admin rooms overview dashboard, and cannot view or modify room data."
    },
    {
      "id": "T3",
      "title": "Admin logs in and views rooms overview dashboard",
      "description": "Verify that an admin user can navigate via the footer link to the Admin login page, log in with username 'admin' and password 'password', and successfully view the admin rooms overview dashboard."
    },
    {
      "id": "T4",
      "title": "Admin logout terminates administrative session",
      "description": "Verify that after viewing the admin rooms overview dashboard, the admin user can click Logout, the session is terminated, and subsequent attempts to access the rooms overview dashboard require re-authentication."
    },
    {
      "id": "T5",
      "title": "Admin contact form usage behaves like guest",
      "description": "Verify that an authenticated admin user can navigate to the public contact section, submit an inquiry with valid data, and receive the same confirmation behavior as a guest user, without additional modification capabilities from the contact page."
    }
  ],
  "acceptance_criteria": [
    "Guest users can access the hotel website, scroll to the contact section, and submit inquiries with all required fields, receiving a clear confirmation message upon success.",
    "Validation errors are displayed to guest and admin users when contact form fields are missing or invalid, preventing submission until corrected.",
    "The Admin panel link in the footer is visible to all users but requires valid admin credentials to access the admin rooms overview dashboard.",
    "Guest users cannot view or modify any data on the admin rooms overview dashboard and are redirected or blocked when attempting direct access.",
    "Admin users can log in via the Admin portal using valid credentials and view the rooms overview dashboard in a view-only mode without modification controls.",
    "Admin users can log out from the Admin portal, and after logout, attempts to access the rooms overview dashboard require re-authentication.",
    "Admin users can use the public contact section in the same way as guest users, with no additional modification capabilities exposed on that page."
  ],
  "priority": "High"
}
```