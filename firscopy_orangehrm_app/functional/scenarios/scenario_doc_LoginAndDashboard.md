# Scenario: Scenario: User logs in with valid credentials, accesses the dashboard, and logs out.

## Overview

This scenario describes an administrative user successfully logging into the OrangeHRM portal using valid demo credentials, accessing the dashboard, and then logging out. It focuses on the standard authentication flow and subsequent navigation back to the login page.

The scope is limited to the login page, the dashboard page, and the user profile/logout controls in the top navigation header. It documents the expected behavior when valid credentials are provided and the logout action is initiated.

---

## High-level Steps

1. User navigates to the OrangeHRM login page at `/web/index.php/auth/login`.
2. User verifies the presence of the "Username" field.
3. User enters `Admin` in the username field.
4. User enters `admin123` in the password field.
5. User clicks the "Login" button to submit the form.
6. System authenticates the user and navigates to the dashboard at `/web/index.php/dashboard/index`.
7. From the dashboard, user opens the user profile menu (top navigation header) and selects the "Logout" option.
8. System processes logout and redirects the user back to the login page at `/web/index.php/auth/login`.

---

## Key Details / Notes

- **Authentication page URL:** `/web/index.php/auth/login`
- **Dashboard page URL:** `/web/index.php/dashboard/index`
- **Login form fields:**
  - `token` (hidden)
  - `username` (text)
  - `password` (password)
- **Login control:** "Login" button triggers form submission and authentication.
- **Dashboard field:** `search` (text) is present on the dashboard page.
- **Logout control:** "Logout" link is accessed via the user profile dropdown in the top navigation header.
- **Post-logout behavior:** User is redirected to the login page (`/web/index.php/auth/login`).
- **Credentials used in this scenario:** Username `Admin`, Password `admin123` (demo credentials).

---

## Relevant Excerpts

> Page: `/web/index.php/auth/login` (OrangeHRM)  
> Fields: token (hidden), username (text), password (password)

> 1. Verify: "Username"  
> 2. Enter username: "Admin"  
> 3. Enter password: "admin123"  
> 4. Click "Login" button submit  
> 5. Form submit via "Login"

> Page: `/web/index.php/dashboard/index` (OrangeHRM)  
> Fields: search (text)

> 6. Navigated to `/web/index.php/dashboard/index`  
> 7. Click "Logout" a → `/web/index.php/auth/logout`

> Page: `/web/index.php/auth/login` (OrangeHRM)  
> 8. Navigated to `/web/index.php/auth/login`

---

## See Also

- **App Flow:** `../app_flows/app_flow_LoginAndDashboard.md`
- **Business Rules:** `../business_rules/business_rules_LoginAndDashboard.md`
- **Roles:** `../roles/roles_LoginAndDashboard.md`