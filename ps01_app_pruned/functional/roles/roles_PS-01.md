ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR
- Can initiate a new provider enrollment application from the Online Provider Enrollment dashboard page
- Can access the provider enrollment application creation page
- Can view and edit provider demographic information section on the application page
- Can view and edit practice location information section on the application page
- Can view and edit billing and pay-to address information section on the application page
- Can view and edit provider identifiers (NPI, Tax ID, license numbers) section on the application page
- Can view and edit specialty and taxonomy information section on the application page
- Can view and edit participation type and network selection section on the application page
- Can view and edit ownership and control interest section on the application page
- Can view and edit disclosure and attestation section on the application page
- Can upload, replace, and remove required supporting documents on the document upload page
- Can save the application as draft at any point from any section page
- Can resume and continue editing a previously saved draft application from the draft applications page
- Can navigate between application sections using the application navigation menu
- Can view validation errors and system messages on each application section page
- Can correct validation errors and resubmit section data on the application page
- Can view a read-only summary of the application prior to submission on the review and summary page
- Can view application status as "Draft" on the application status page
- Can discard a draft application from the draft applications page
- Cannot submit the application for processing from the submission page
- Cannot modify an application after it has been submitted and marked as "Submitted" on the application status page
- Cannot approve, reject, or otherwise adjudicate an application on any page
- Cannot modify system configuration, provider enrollment workflows, or role assignments from any page

ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER
- Can access the provider enrollment application submission page
- Can view the full application summary on the review and summary page
- Can view all completed application sections in read-only mode on the application pages
- Can validate that all required sections are complete before submission on the submission page
- Can electronically sign the application on the attestation and signature page
- Can submit a completed provider enrollment application for processing from the submission page
- Can view submission confirmation and tracking ID on the submission confirmation page
- Can view application status as "Submitted" or "In Review" on the application status page
- Can view submission history and previously submitted applications on the submission history page
- Can download a copy of the submitted application from the submission history or summary page
- Can view validation errors preventing submission on the submission page
- Cannot modify application content after submission from any page
- Cannot edit provider demographic, practice location, billing, identifiers, specialty, ownership, or disclosure sections on the application pages
- Cannot create a new provider enrollment application from the Online Provider Enrollment dashboard page
- Cannot delete or discard a submitted application from any page
- Cannot approve, reject, or otherwise adjudicate an application on any page
- Cannot modify system configuration, provider enrollment workflows, or role assignments from any page

```json
{
  "feature_name": "Online Provider Enrollment application creation and submission",
  "roles": [
    {
      "role_name": "ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR",
      "endpoints": [
        "GET /provider-enrollment/dashboard",
        "POST /provider-enrollment/applications",
        "GET /provider-enrollment/applications/{applicationId}",
        "PUT /provider-enrollment/applications/{applicationId}/demographics",
        "PUT /provider-enrollment/applications/{applicationId}/practice-locations",
        "PUT /provider-enrollment/applications/{applicationId}/billing-addresses",
        "PUT /provider-enrollment/applications/{applicationId}/identifiers",
        "PUT /provider-enrollment/applications/{applicationId}/specialties",
        "PUT /provider-enrollment/applications/{applicationId}/participation",
        "PUT /provider-enrollment/applications/{applicationId}/ownership",
        "PUT /provider-enrollment/applications/{applicationId}/disclosures",
        "POST /provider-enrollment/applications/{applicationId}/documents",
        "DELETE /provider-enrollment/applications/{applicationId}/documents/{documentId}",
        "PUT /provider-enrollment/applications/{applicationId}/save-draft",
        "GET /provider-enrollment/applications?status=draft",
        "DELETE /provider-enrollment/applications/{applicationId}"
      ],
      "pages": [
        "Online Provider Enrollment dashboard page",
        "Provider enrollment application creation page",
        "Application demographics section page",
        "Practice locations section page",
        "Billing and pay-to addresses section page",
        "Provider identifiers section page",
        "Specialty and taxonomy section page",
        "Participation and network selection section page",
        "Ownership and control interest section page",
        "Disclosure and attestation section page",
        "Document upload page",
        "Draft applications list page",
        "Application review and summary page",
        "Application status page"
      ],
      "capabilities_summary": "Can create, edit, and manage draft provider enrollment applications, including all application sections and document uploads; can save drafts, resume editing, and discard drafts; can view a read-only summary before submission; cannot submit applications or modify submitted applications; cannot adjudicate applications or change system configuration."
    },
    {
      "role_name": "ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER",
      "endpoints": [
        "GET /provider-enrollment/applications/{applicationId}/summary",
        "GET /provider-enrollment/applications/{applicationId}",
        "POST /provider-enrollment/applications/{applicationId}/validate-for-submission",
        "POST /provider-enrollment/applications/{applicationId}/sign",
        "POST /provider-enrollment/applications/{applicationId}/submit",
        "GET /provider-enrollment/applications/{applicationId}/status",
        "GET /provider-enrollment/applications?status=submitted",
        "GET /provider-enrollment/applications/{applicationId}/download"
      ],
      "pages": [
        "Application review and summary page",
        "Application read-only section pages",
        "Application submission page",
        "Attestation and signature page",
        "Submission confirmation page",
        "Application status page",
        "Submission history page"
      ],
      "capabilities_summary": "Can review completed applications in read-only mode, validate readiness for submission, electronically sign, and submit applications; can view submission confirmation, status, and history, and download submitted applications; cannot create new applications or edit application content; cannot delete submitted applications, adjudicate applications, or change system configuration."
    }
  ],
  "tests": [
    {
      "id": "T1",
      "title": "Creator can initiate and save a draft application",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role can access the dashboard, start a new application, complete required sections, upload documents, and save the application as draft, and that the draft appears in the draft applications list."
    },
    {
      "id": "T2",
      "title": "Creator cannot submit an application",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role cannot access submission controls or successfully call the submission endpoint for any application, and that the application remains in Draft status."
    },
    {
      "id": "T3",
      "title": "Submitter can submit a completed application",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role can view a completed application in read-only mode, validate it for submission, sign the attestation, submit the application, receive a confirmation with tracking ID, and see the status updated to Submitted."
    },
    {
      "id": "T4",
      "title": "Submitter cannot modify application content",
      "description": "Verify that a user with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role cannot edit any application sections or documents, and that all section pages are read-only with no save or update actions available."
    },
    {
      "id": "T5",
      "title": "Post-submission immutability for both roles",
      "description": "Verify that once an application is submitted, neither the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR nor the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER can modify application data or documents, and that only view and download actions are available."
    }
  ],
  "acceptance_criteria": [
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role can create, edit, and save provider enrollment applications as drafts, including all defined sections and document uploads.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION CREATOR role cannot submit applications and do not see or cannot invoke submission actions.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role can access completed applications in read-only mode, perform validation, sign, and submit applications.",
    "Users with the ONLINE PROVIDER ENROLLMENT APPLICATION SUBMITTER role cannot create new applications or edit application content or documents.",
    "After submission, applications are immutable for both roles, with only view, status, and download capabilities available.",
    "Role-based access control is enforced at both the UI page level and API endpoint level for all creation and submission actions within the Online Provider Enrollment feature."
  ],
  "priority": "High"
}
```