REGISTRATION_WIZARD_USER
- Can navigate to the Telerik Wizard demo landing page
- Can start a new registration wizard session
- Can view and fill account details on the Account Details step (e.g., username, email, password)
- Can validate account details client-side (e.g., required fields, format checks) before proceeding
- Can proceed from Account Details step to Personal Information step
- Can view and fill personal information fields (e.g., name, address, contact details) on the Personal Information step
- Can validate personal information client-side before proceeding
- Can proceed from Personal Information step to User Preferences step
- Can view and select user preferences (e.g., newsletter subscription, notification settings, UI options) on the User Preferences step
- Can validate user preferences client-side before proceeding
- Can navigate between wizard steps using Next/Previous controls without losing entered data in the current session
- Can view a registration summary/confirmation page after completing all wizard steps
- Can submit the completed registration on the confirmation step
- Can cancel the registration wizard before final submission
- Can view validation error messages and inline feedback on each wizard step
- Cannot modify server-side configuration of the Telerik Wizard demo
- Cannot access or modify other users’ registration data through the wizard
- Cannot bypass required wizard steps to submit incomplete registration
- Cannot directly call backend endpoints outside the wizard UI to alter registration state
- Cannot edit a registration after final confirmation within this demo flow


REGISTRATION_WIZARD_VIEWER
- Can view the Telerik Wizard demo landing page
- Can view the Account Details step fields and layout without editing
- Can view the Personal Information step fields and layout without editing
- Can view the User Preferences step fields and layout without editing
- Can view the registration summary/confirmation page for demonstration purposes
- Cannot modify any field values on any wizard step
- Cannot submit the registration wizard
- Cannot navigate using Next/Previous controls to change wizard state (view-only, no stateful progression)
- Cannot start a new registration wizard session
- Cannot cancel or reset the wizard state
- Cannot access or modify any backend endpoints related to registration


```json
{
  "feature_name": "Telerik Registration Wizard Demo",
  "roles": [
    {
      "role_name": "REGISTRATION_WIZARD_USER",
      "endpoints": [
        "GET /wizard-demo",
        "GET /wizard/account-details",
        "POST /wizard/account-details",
        "GET /wizard/personal-information",
        "POST /wizard/personal-information",
        "GET /wizard/user-preferences",
        "POST /wizard/user-preferences",
        "GET /wizard/confirmation",
        "POST /wizard/submit",
        "POST /wizard/cancel"
      ],
      "pages": [
        "Wizard Demo Landing Page",
        "Account Details Step Page",
        "Personal Information Step Page",
        "User Preferences Step Page",
        "Registration Confirmation Page"
      ],
      "capabilities_summary": "Can fully interact with the Telerik registration wizard demo: start a session, enter and validate account details, personal information, and user preferences, navigate between steps, review confirmation, submit or cancel the registration, but cannot alter server configuration, access other users' data, or bypass required steps."
    },
    {
      "role_name": "REGISTRATION_WIZARD_VIEWER",
      "endpoints": [
        "GET /wizard-demo",
        "GET /wizard/account-details",
        "GET /wizard/personal-information",
        "GET /wizard/user-preferences",
        "GET /wizard/confirmation"
      ],
      "pages": [
        "Wizard Demo Landing Page",
        "Account Details Step Page (View-Only)",
        "Personal Information Step Page (View-Only)",
        "User Preferences Step Page (View-Only)",
        "Registration Confirmation Page (View-Only)"
      ],
      "capabilities_summary": "Can view all pages and steps of the Telerik registration wizard demo in a read-only manner for demonstration or review, but cannot edit fields, progress the wizard state, submit, cancel, or interact with backend endpoints that change registration data."
    }
  ],
  "tests": [
    {
      "id": "RW-001",
      "title": "User can complete full registration wizard flow",
      "description": "Verify that REGISTRATION_WIZARD_USER can start the wizard, fill account details, personal information, and user preferences, navigate through all steps, view the confirmation page, and successfully submit the registration."
    },
    {
      "id": "RW-002",
      "title": "User cannot bypass required steps",
      "description": "Verify that REGISTRATION_WIZARD_USER cannot submit the registration without completing required fields on Account Details, Personal Information, and User Preferences steps."
    },
    {
      "id": "RW-003",
      "title": "Viewer has read-only access",
      "description": "Verify that REGISTRATION_WIZARD_VIEWER can only view wizard pages and steps, cannot edit fields, cannot progress the wizard state, and cannot submit or cancel the registration."
    },
    {
      "id": "RW-004",
      "title": "User cannot access other users' data",
      "description": "Verify that REGISTRATION_WIZARD_USER cannot view or modify registration data belonging to other users via the wizard pages or endpoints."
    },
    {
      "id": "RW-005",
      "title": "User can cancel registration before submission",
      "description": "Verify that REGISTRATION_WIZARD_USER can cancel the wizard session at any step and that the registration is not submitted after cancellation."
    }
  ],
  "acceptance_criteria": [
    "REGISTRATION_WIZARD_USER can successfully complete the wizard from landing page through confirmation and submit a registration when all required fields are valid.",
    "REGISTRATION_WIZARD_USER cannot submit the registration if any required step or field is incomplete or invalid.",
    "REGISTRATION_WIZARD_USER can navigate between steps using Next/Previous controls without losing entered data in the current session.",
    "REGISTRATION_WIZARD_USER can cancel the wizard at any step, and no registration record is finalized after cancellation.",
    "REGISTRATION_WIZARD_VIEWER can access all wizard pages in view-only mode and cannot modify fields, progress the wizard, submit, or cancel.",
    "No role can access or modify other users' registration data through the wizard.",
    "No role can change server-side configuration or call backend endpoints outside the defined wizard flow."
  ],
  "priority": "Medium"
}
```