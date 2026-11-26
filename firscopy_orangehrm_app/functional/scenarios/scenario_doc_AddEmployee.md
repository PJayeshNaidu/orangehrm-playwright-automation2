# Scenario: Scenario: Administrative user logs in, adds a new employee in the PIM module, verifies the employee in the employee list search, and logs out.

## Overview

This scenario describes an administrative user performing an end-to-end employee provisioning and verification flow in OrangeHRM. The user authenticates, navigates to the Personnel Information Management (PIM) module, adds a new employee record, confirms the record via the Employee List search, and then logs out.

The scope is limited to the standard web UI flow across the login, dashboard, PIM Employee List, Add Employee, Personal Details, and logout pages, using the controls and field values observed in the recording.

---

## High-level Steps

1. Open the OrangeHRM login page (`/web/index.php/auth/login`).
2. Enter administrative credentials and submit the login form.
3. Land on the dashboard (`/web/index.php/dashboard/index`).
4. Navigate to the PIM module.
5. Open the Employee List (`/web/index.php/pim/viewEmployeeList`).
6. Initiate the Add Employee flow.
7. Enter the new employee’s name details and save.
8. View the newly created employee’s Personal Details page.
9. Return to the Employee List.
10. Search for the newly added employee by name.
11. Verify that the employee appears in the search results.
12. Log out and return to the login page.

---

## Key Details / Notes

- **Authentication**
  - Login page: `/web/index.php/auth/login`.
  - Fields present: `token` (hidden), `username` (text), `password` (password).
  - Username entered: `Admin`.
  - Password entered: `admin123`.
  - Login is submitted via the **“Connexion”** button.

- **Dashboard Navigation**
  - Post-login landing page: `/web/index.php/dashboard/index`.
  - A search field (`search` text) is available.
  - The user initially interacts with dashboard search (`Rechercher: "perfs"`) and navigates to **“Mes Infos”** (`/web/index.php/pim/viewMyDetails`), then returns to the dashboard via **“Dashboard”**.
  - The PIM module is accessed from the dashboard via the **“PIM”** link.

- **PIM Employee List**
  - Employee List page: `/web/index.php/pim/viewEmployeeList`.
  - Fields include `rechercher` (text), `type_for_hints` (text), and `field` (checkbox).
  - The **“Add”** button is used to start the Add Employee flow.

- **Add Employee**
  - Add Employee page: `/web/index.php/pim/addEmployee`.
  - Fields include `search` (text), `field` (checkbox), `firstname` (currency), `middlename` (text), `lastname` (text).
  - Values entered:
    - First Name: `Sarah`
    - Middle Name: `Jane`
    - Last Name: `Conor`
  - The new employee record is persisted via the **“Save”** button.

- **Personal Details (New Employee)**
  - After saving, the user is redirected to `/web/index.php/pim/viewPersonalDetails/empNumber/275`.
  - Fields include `search` (text), `firstname` (currency), `middlename` (text), `lastname` (text), `field` (checkbox), `yyyy_mm_dd` (text), `male` (radio), `female` (radio).
  - The **“Employee List”** link is used to return to the Employee List.

- **Verification via Employee List Search**
  - Employee List page is reloaded: `/web/index.php/pim/viewEmployeeList`.
  - The user enters `Sarah Conor` into the `Type_for_hints...` field.
  - The search is executed via the **“Rechercher”** button.
  - The scenario assumes the search results are used to verify the presence of the newly added employee.

- **Logout**
  - From the Employee List page, the user clicks **“Déconnexion”**.
  - The session ends and the user is redirected back to `/web/index.php/auth/login`.

---

## Relevant Excerpts

> Page: `/web/index.php/auth/login`  
> Fields: token (hidden), username (text), password (password)  
> 1. Enter username: "Admin"  
> 2. Enter password: "admin123"  
> 3. Click "Connexion" button submit  

> Page: `/web/index.php/pim/viewEmployeeList`  
> 12. Navigated to `/web/index.php/pim/viewEmployeeList`  
> 13. Click "Add" button  

> Page: `/web/index.php/pim/addEmployee`  
> 15. Enter firstName: "Sarah"  
> 16. Enter middleName: "Jane"  
> 17. Enter lastName: "Conor"  
> 18. Click "Save" button submit  

> Page: `/web/index.php/pim/viewPersonalDetails/empNumber/275`  
> 20. Navigated to `/web/index.php/pim/viewPersonalDetails/empNumber/275`  
> 21. Click "Employee List" a  

> Page: `/web/index.php/pim/viewEmployeeList`  
> 23. Enter Type_for_hints...: "Sarah Conor"  
> 24. Click "Rechercher" button submit  

> 26. Click "Déconnexion" a → `/web/index.php/auth/logout`  
> 27. Navigated to `/web/index.php/auth/login`

---

## See Also

- **App Flow – Add Employee**  
  `../app_flows/app_flow_AddEmployee.md`

- **Business Rules – Add Employee**  
  `../business_rules/business_rules_AddEmployee.md`

- **Roles – Add Employee**  
  `../roles/roles_AddEmployee.md`