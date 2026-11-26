# Scenario: User navigates to the hotel website and scrolls to the contact section.

## Overview

This scenario describes a user submitting a booking inquiry via the hotel website’s contact section and then accessing the Admin panel to verify the rooms overview dashboard. It covers the end-to-end flow from initial navigation, form completion, and submission confirmation through to admin login, dashboard verification, and logout.

The scope is limited to the ContactFlow feature on the public homepage (`/`) and the associated Admin portal pages (`/admin` and `/admin/rooms`) as exercised in the recorded browser session.

---

## High-level Steps

1. User navigates to the hotel website homepage (`/`).
2. User scrolls to the contact section on the homepage.
3. User enters contact details:
   - Name: `Jane Doe`
   - Email: `jane.doe@example.com`
   - Phone: `012345678901`
   - Subject: `Booking Inquiry for Suite`
   - Description: `Hello, I would like to inquire about suite availability and check-in policies.`
4. User clicks the **Submit** button to send the inquiry.
5. User verifies that a confirmation of inquiry submission is displayed.
6. User clicks the **Admin panel** link in the footer.
7. User is navigated to the Admin login page (`/admin`).
8. User enters admin credentials:
   - Username: `admin`
   - Password: `password`
9. User clicks the **Login** button to access the Admin portal.
10. System navigates the user to the rooms overview dashboard (`/admin/rooms`).
11. User verifies the admin rooms overview dashboard is displayed.
12. User clicks the **Logout** button.
13. System navigates the user back to the homepage (`/`).

---

## Key Details / Notes

- **Contact section location**
  - The contact form is accessed by scrolling on the homepage (`/`) to the designated contact section.
  - The form includes the following fields: `name` (text), `email` (email), `phone` (tel), `subject` (text), `description` (textarea).

- **Form input characteristics**
  - Name and subject are free-text fields.
  - Email uses an `email` input type.
  - Phone uses a `tel` input type; the scenario uses `012345678901` as the phone value.
  - Description is a multi-line textarea for the inquiry message.

- **Submission behavior**
  - The user initiates submission via a **Submit** button on the contact form.
  - The scenario assumes that a visible confirmation of successful inquiry submission is presented to the user after clicking **Submit**.
  - The recorded flow shows multiple submit attempts and a phone number correction; the SME scenario focuses on the final, successful submission with the specified values.

- **Admin panel access**
  - The Admin panel is accessed via an **Admin panel** link in the homepage footer.
  - Clicking this link navigates the user from `/` to `/admin`.

- **Admin authentication**
  - The Admin login page (`/admin`) presents `username` (text) and `password` (password) fields, along with visible labels: “Login”, “Username”, “Password”.
  - The scenario uses credentials:
    - Username: `admin`
    - Password: `password`
  - Login is performed via a **Login** button that submits the form.

- **Rooms overview dashboard**
  - After successful login, the system navigates to `/admin/rooms`.
  - The rooms page includes fields: `roomname` (text), `type` (dropdown), `accessible` (dropdown), `roomprice` (text), `featurecheck` (checkbox).
  - The text “Loading...” is visible during page load.
  - The scenario requires the user to verify that the rooms overview dashboard is displayed (e.g., rooms listing and associated controls).

- **Logout behavior**
  - The user terminates the admin session by clicking the **Logout** button on `/admin/rooms`.
  - After logout, the user is navigated back to the homepage (`/`).

---

## Relevant Excerpts

> Page: `/` (Restful-booker-platform demo)  
> Fields: `field` (text), `name` (text), `email` (email), `phone` (tel), `subject` (text), `description` (textarea)

> 6. Click "Submit" button button  
> 7. Click "Submit" button button  
> 8. Enter phone: "12345678901"  
> 9. Click "Submit" button button  
> 10. Click "Admin panel" a → `/admin`

> Page: `/admin` (Restful-booker-platform demo)  
> Fields: `username` (text), `password` (password)  
> Visible text: "Login", "Username", "Password"

> 11. Navigated to `/admin`  
> 12. Enter username: "admin"  
> 13. Enter password: "password"  
> 14. Click "Login" button submit  
> 15. Form submit via "Login"

> Page: `/admin/rooms` (Restful-booker-platform demo)  
> Fields: `roomname` (text), `type` (dropdown), `accessible` (dropdown), `roomprice` (text), `featurecheck` (checkbox)  
> Visible text: "Loading..."

> 18. Navigated to `/admin/rooms`  
> 19. Click "Logout" button  
> 20. Navigated to `/`

---

## See Also

- App Flow: [ContactFlow App Flow](../app_flows/app_flow_ContactFlow.md)
- Business Rules: [ContactFlow Business Rules](../business_rules/business_rules_ContactFlow.md)
- Roles: [ContactFlow Roles](../roles/roles_ContactFlow.md)