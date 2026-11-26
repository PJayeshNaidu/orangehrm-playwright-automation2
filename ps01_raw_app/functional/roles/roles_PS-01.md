ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR
- Can start a new provider enrollment application from the "New Enrollment" page
- Can access and view the "Provider Information" page for the current application
- Can enter and modify provider demographic details via the provider-information endpoint
- Can access and view the "Practice Locations" page for the current application
- Can add, edit, and remove practice locations via the practice-locations endpoint
- Can access and view the "Services and Specialties" page for the current application
- Can add, edit, and remove services and specialties via the services-specialties endpoint
- Can access and view the "Licenses and Certifications" page for the current application
- Can add, edit, and remove licenses and certifications via the licenses-certifications endpoint
- Can access and view the "Ownership and Affiliations" page for the current application
- Can add, edit, and remove ownership and affiliation details via the ownership-affiliations endpoint
- Can access and view the "Billing and Contact Information" page for the current application
- Can add, edit, and remove billing and contact information via the billing-contact endpoint
- Can upload, replace, and delete supporting documents via the documents-upload endpoint
- Can save application progress as draft via the application-draft endpoint
- Can view application draft status on the "Application Summary" page
- Can edit any section of an application while it is in draft status via section-specific endpoints
- Can view validation errors and completeness indicators on the "Review Application" page
- Cannot submit the application for final processing via the application-submit endpoint
- Cannot modify any application that is in submitted or locked status
- Cannot approve, reject, or otherwise disposition an application
- Cannot change provider enrollment decisions or statuses beyond draft/editable states

ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER
- Can view the "Application Summary" page for applications ready for submission
- Can view all completed sections of the application via section-specific endpoints in read-only mode
- Can view uploaded documents via the documents-upload endpoint in read-only mode
- Can run final validation checks via the application-validate endpoint
- Can submit a completed application via the application-submit endpoint
- Can electronically sign the application via the application-signature endpoint
- Can view submission confirmation and tracking information on the "Submission Confirmation" page
- Can view submission history and status via the application-status endpoint
- Cannot modify provider demographic details via the provider-information endpoint after submission
- Cannot modify practice locations via the practice-locations endpoint after submission
- Cannot modify services and specialties via the services-specialties endpoint after submission
- Cannot modify licenses and certifications via the licenses-certifications endpoint after submission
- Cannot modify ownership and affiliation details via the ownership-affiliations endpoint after submission
- Cannot modify billing and contact information via the billing-contact endpoint after submission
- Cannot upload, replace, or delete documents via the documents-upload endpoint after submission
- Cannot create a new provider enrollment application from the "New Enrollment" page
- Cannot approve, reject, or otherwise disposition an application beyond submitting it

```json
{
  "feature_name": "Online Provider Enrollment application creation and submission",
  "roles": [
    {
      "role_name": "ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR",
      "endpoints": [
        "new-enrollment",
        "provider-information",
        "practice-locations",
        "services-specialties",
        "licenses-certifications",
        "ownership-affiliations",
        "billing-contact",
        "documents-upload",
        "application-draft",
        "application-summary",
        "review-application"
      ],
      "pages": [
        "New Enrollment",
        "Provider Information",
        "Practice Locations",
        "Services and Specialties",
        "Licenses and Certifications",
        "Ownership and Affiliations",
        "Billing and Contact Information",
        "Documents Upload",
        "Application Summary",
        "Review Application"
      ],
      "capabilities_summary": "Can create and edit provider enrollment applications in draft status, including all core sections and document uploads, and can save and review drafts but cannot submit or modify submitted/locked applications."
    },
    {
      "role_name": "ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER",
      "endpoints": [
        "application-summary",
        "provider-information",
        "practice-locations",
        "services-specialties",
        "licenses-certifications",
        "ownership-affiliations",
        "billing-contact",
        "documents-upload",
        "application-validate",
        "application-submit",
        "application-signature",
        "submission-confirmation",
        "application-status"
      ],
      "pages": [
        "Application Summary",
        "Provider Information (read-only)",
        "Practice Locations (read-only)",
        "Services and Specialties (read-only)",
        "Licenses and Certifications (read-only)",
        "Ownership and Affiliations (read-only)",
        "Billing and Contact Information (read-only)",
        "Documents Upload (read-only)",
        "Submission Confirmation",
        "Submission History / Status"
      ],
      "capabilities_summary": "Can review completed applications, run final validation, sign, and submit them, and view submission status and history, but cannot create new applications or modify application content or documents."
    }
  ],
  "tests": [
    {
      "id": "T1",
      "title": "Creator can save draft but cannot submit application",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role can start a new enrollment, complete sections, save the application as draft, and is blocked from accessing or invoking the application-submit endpoint."
    },
    {
      "id": "T2",
      "title": "Submitter can submit completed application but cannot edit content",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role can view all application sections in read-only mode, run validation, sign, and submit the application, and is blocked from modifying any section or documents."
    },
    {
      "id": "T3",
      "title": "Post-submission immutability of application data",
      "description": "Verify that after an application is submitted, neither the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR nor the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER can modify application data or documents, and both can only view status and summary information."
    }
  ],
  "acceptance_criteria": [
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role can fully create and edit enrollment applications in draft status across all defined sections and can save and review drafts.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role cannot submit applications and cannot modify applications once they are submitted or locked.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role can access completed applications, view all sections in read-only mode, perform final validation, sign, and submit applications.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role cannot create new applications and cannot modify any application content or documents before or after submission.",
    "After submission, application data and documents are read-only for both roles, and submission status and history are visible via the application-status and related pages.",
    "Role-based access control is enforced at both the page and endpoint levels for all creation, editing, validation, and submission actions within the Online Provider Enrollment application."
  ],
  "priority": "High"
}
```