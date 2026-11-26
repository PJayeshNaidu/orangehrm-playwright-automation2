# Scenario: User navigates to the hotel website and scrolls to the contact section.

## Overview

This scenario describes a user submitting a booking-related inquiry via the hotel website’s contact section and then accessing the Admin portal to verify the rooms overview dashboard before logging out. It covers the end-to-end flow from the public landing page to the admin rooms view, focusing on the ContactUs feature and related admin navigation.

The scope includes user data entry in the contact form, submission confirmation, navigation to the admin panel, admin authentication, verification of the rooms overview page, and termination of the admin session.

---

## High-level Steps

1. User navigates to the hotel website landing page (`/`).
2. User scrolls to the contact section on the landing page.
3. User enters contact details:
   - Name: `Jane Doe`
   - Email: `jane.doe@example.com`
   - Phone: `012345678901`
   - Subject: `Booking Inquiry for Suite`
   - Description: `Hello, I would like to inquire about suite availability and check-in policies.`
4. User clicks the **Submit** button to send the inquiry.
5. User verifies confirmation that the inquiry has been submitted.
6. User clicks the **Admin panel** link in the footer, navigating to `/admin`.
7. On `/admin`, user enters:
   - Username: `admin`
   - Password: (initially mistyped, then corrected to) `password`
8. User clicks the **Login** button to submit the admin login form.
9. User is navigated to the admin rooms overview page at `/admin/rooms`.
10. User verifies the admin rooms overview dashboard is displayed.
11. User clicks the **Logout** button.
12. User is navigated back to the landing page (`/`).

---

## Key Details / Notes

- **ContactUs feature location**
  - The contact form is accessed from the main landing page (`/`) by scrolling to the contact section.
  - The form includes fields for name, email, phone, subject, and description.

- **Form fields and values (Contact section)**
  - Name (text): `Jane Doe`
  - Email (text): `jane.doe@example.com`
  - Phone (text): `012345678901`
  - Subject (text): `Booking Inquiry for Suite`
  - Description (text): `Hello, I would like to inquire about suite availability and check-in policies.`
  - Submission is initiated via the **Submit** button.

- **Submission confirmation**
  - The user verifies that a confirmation of inquiry submission is presented.
  - The specific confirmation text is not detailed in the recording; only the verification action is noted.

- **Admin panel access**
  - The **Admin panel** link is located in the footer of the landing page.
  - Clicking the link navigates the user from `/` to `/admin`.

- **Admin login behavior**
  - Admin login page (`/admin`) displays fields:
    - Username (text)
    - Password (password)
  - Visible text includes: `Login`, `Username`, `Password`.
  - The password is initially entered as `passwrod` (typo) and submitted.
  - The password is then re-entered correctly as `password` and submitted again via the **Login** button.
  - The flow indicates that successful authentication results in navigation to `/admin/rooms`.

- **Admin rooms overview dashboard**
  - After successful login, the user is navigated to `/admin/rooms`.
  - Fields present on `/admin/rooms` include:
    - `roomname` (text)
    - `type` (dropdown)
    - `accessible` (dropdown)
    - `roomprice` (text)
    - `featurecheck` (checkbox)
  - Visible text includes `Loading...` during page load.
  - The user verifies that the rooms overview dashboard is accessible (no additional interactions with room fields are recorded in this scenario).

- **Logout behavior**
  - The user clicks the **Logout** button from `/admin/rooms`.
  - After logout, the user is navigated back to the landing page (`/`).

- **Error handling**
  - The recording shows an initial incorrect password entry (`passwrod`) followed by a corrected entry (`password`).
  - No explicit error dialog or message text is captured in the context; only the sequence of form submissions and navigation is recorded.

---

## Relevant Excerpts

> Page: `/` (Restful-booker-platform demo)  
> Fields: field (text)  
> 1. Enter name: "Jane Doe"  
> 2. Enter email: "jane.doe@example.com"  
> 3. Enter phone: "012345678901"  
> 4. Enter subject: "Booking Inquiry for Suite"  
> 5. Enter description: "Hello, I would like to inquire about suite availability and check-in policies."  
> 6. Click "Submit" button button  
> 7. Click "Admin panel" a → `/admin`

> Page: `/admin` (Restful-booker-platform demo)  
> Fields: username (text), password (password)  
> Visible text: "Login", "Username", "Password"  
> 8. Navigated to `/admin`  
> 9. Enter username: "admin"  
> 10. Enter password: "passwrod"  
> 11. Click "Login" button submit  
> 12. Form submit via "Login"  
> 13. Enter password: "password"  
> 14. Click "Login" button submit  
> 15. Form submit via "Login"

> Page: `/admin/rooms` (Restful-booker-platform demo)  
> Fields: roomname (text), type (dropdown), accessible (dropdown), roomprice (text), featurecheck (checkbox)  
> Visible text: "Loading..."  
> 16. Navigated to `/admin/rooms`  
> 17. Click "Logout" button

> Page: `/` (Restful-booker-platform demo)  
> 18. Navigated to `/`

---

## See Also

- App Flow: [ContactUs App Flow](../app_flows/app_flow_ContactUs.md)
- Business Rules: [ContactUs Business Rules](../business_rules/business_rules_ContactUs.md)
- Roles: [ContactUs Roles](../roles/roles_ContactUs.md)