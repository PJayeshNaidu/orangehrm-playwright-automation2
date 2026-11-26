ADMINISTRATIVE USER
- Can access the login page at /web/index.php/auth/login
- Can enter username and password in the login form
- Can submit the login form using the Login button
- Cannot access PIM module pages without successful authentication

- Can access the PIM Employee List page at /web/index.php/pim/viewEmployeeList via the PIM sidebar link
- Can view the list of employees on the Employee List page
- Can use the Employee Name search input on /web/index.php/pim/viewEmployeeList
- Can submit employee search using the Search button on /web/index.php/pim/viewEmployeeList
- Cannot modify employee records directly from the Employee List page (view and search only in this scenario)

- Can access the Add Employee page at /web/index.php/pim/addEmployee via the Add button on the Employee List page
- Can enter First Name, Middle Name, and Last Name on /web/index.php/pim/addEmployee
- Can save a new employee record using the Save button on /web/index.php/pim/addEmployee
- Cannot add an employee without providing required identification details (e.g., mandatory name fields)

- Can access the Personal Details page for the newly added employee at /web/index.php/pim/viewPersonalDetails
- Can view personal details of the newly created employee on /web/index.php/pim/viewPersonalDetails
- Cannot modify personal details beyond what is captured and persisted in the Add Employee flow in this scenario

- Can open the User Profile dropdown
- Can initiate logout using the Logout link
- Can terminate the session and return to the login page after logout
- Cannot perform PIM actions after logout (session terminated)


HUMAN RESOURCE EMPLOYEE
- Can access the login page at /web/index.php/auth/login
- Can enter username and password in the login form
- Can submit the login form using the Login button
- Cannot access PIM module pages without successful authentication

- Can access the PIM Employee List page at /web/index.php/pim/viewEmployeeList via the PIM sidebar link
- Can view the list of employees on the Employee List page
- Can use the Employee Name search input on /web/index.php/pim/viewEmployeeList
- Can submit employee search using the Search button on /web/index.php/pim/viewEmployeeList
- Cannot add new employees from the Employee List page in this scenario

- Can view personal details of employees on /web/index.php/pim/viewPersonalDetails when navigated from the Employee List
- Cannot modify employee personal details on /web/index.php/pim/viewPersonalDetails in this scenario

- Can open the User Profile dropdown
- Can initiate logout using the Logout link
- Can terminate the session and return to the login page after logout
- Cannot perform PIM actions after logout (session terminated)


ADMINISTRATOR
- Can access the login page at /web/index.php/auth/login
- Can enter username and password in the login form
- Can submit the login form using the Login button
- Cannot access PIM module pages without successful authentication

- Can access the PIM Employee List page at /web/index.php/pim/viewEmployeeList via the PIM sidebar link
- Can view the list of employees on the Employee List page
- Can use the Employee Name search input on /web/index.php/pim/viewEmployeeList
- Can submit employee search using the Search button on /web/index.php/pim/viewEmployeeList
- Cannot modify employee records directly from the Employee List page (view and search only in this scenario)

- Can access the Add Employee page at /web/index.php/pim/addEmployee via the Add button on the Employee List page
- Can enter First Name, Middle Name, and Last Name on /web/index.php/pim/addEmployee
- Can save a new employee record using the Save button on /web/index.php/pim/addEmployee
- Cannot add an employee without providing required identification details (e.g., mandatory name fields)

- Can access the Personal Details page for the newly added employee at /web/index.php/pim/viewPersonalDetails
- Can view personal details of the newly created employee on /web/index.php/pim/viewPersonalDetails
- Cannot modify personal details beyond what is captured and persisted in the Add Employee flow in this scenario

- Can open the User Profile dropdown
- Can initiate logout using the Logout link
- Can terminate the session and return to the login page after logout
- Cannot perform PIM actions after logout (session terminated)


```json
{
  "feature_name": "PIM Employee Provisioning and Search - Admin Login, Add Employee, Verify in Employee List, Logout",
  "roles": [
    {
      "role_name": "ADMINISTRATIVE USER",
      "endpoints": [
        "/web/index.php/auth/login",
        "/web/index.php/pim/viewEmployeeList",
        "/web/index.php/pim/addEmployee",
        "/web/index.php/pim/viewPersonalDetails"
      ],
      "pages": [
        "Login page",
        "PIM Employee List page",
        "PIM Add Employee page",
        "PIM Personal Details page",
        "User Profile dropdown",
        "Logout confirmation state"
      ],
      "capabilities_summary": "Can authenticate, navigate to PIM, add a new employee via Add Employee page, view and search employees in Employee List, view personal details of the newly created employee, and log out; cannot modify employees directly from the Employee List, cannot bypass required fields when adding employees, and cannot perform PIM actions after logout."
    },
    {
      "role_name": "HUMAN RESOURCE EMPLOYEE",
      "endpoints": [
        "/web/index.php/auth/login",
        "/web/index.php/pim/viewEmployeeList",
        "/web/index.php/pim/viewPersonalDetails"
      ],
      "pages": [
        "Login page",
        "PIM Employee List page",
        "PIM Personal Details page",
        "User Profile dropdown",
        "Logout confirmation state"
      ],
      "capabilities_summary": "Can authenticate, navigate to PIM Employee List, view and search employees, view personal details of employees, and log out; cannot add new employees, cannot modify employee personal details, and cannot perform PIM actions after logout."
    },
    {
      "role_name": "ADMINISTRATOR",
      "endpoints": [
        "/web/index.php/auth/login",
        "/web/index.php/pim/viewEmployeeList",
        "/web/index.php/pim/addEmployee",
        "/web/index.php/pim/viewPersonalDetails"
      ],
      "pages": [
        "Login page",
        "PIM Employee List page",
        "PIM Add Employee page",
        "PIM Personal Details page",
        "User Profile dropdown",
        "Logout confirmation state"
      ],
      "capabilities_summary": "Can authenticate, navigate to PIM, add a new employee via Add Employee page, view and search employees in Employee List, view personal details of the newly created employee, and log out; cannot modify employees directly from the Employee List, cannot bypass required fields when adding employees, and cannot perform PIM actions after logout."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Administrator login and access to PIM Employee List",
      "description": "Verify that an authenticated Administrative User or Administrator can log in via /web/index.php/auth/login and access the PIM Employee List page at /web/index.php/pim/viewEmployeeList using the PIM sidebar link."
    },
    {
      "id": "TC-002",
      "title": "Add new employee via PIM Add Employee page",
      "description": "Verify that an Administrative User or Administrator can open /web/index.php/pim/addEmployee from the Employee List, enter First Name, Middle Name, and Last Name, and successfully save a new employee record using the Save button."
    },
    {
      "id": "TC-003",
      "title": "Verify newly added employee appears in Employee List search",
      "description": "Verify that after adding a new employee, an Administrative User or Administrator can return to /web/index.php/pim/viewEmployeeList, search by employee name using the Employee Name search input and Search button, and see the newly created employee in the search results."
    },
    {
      "id": "TC-004",
      "title": "View personal details of newly added employee",
      "description": "Verify that an Administrative User or Administrator can access /web/index.php/pim/viewPersonalDetails for the newly added employee and view the persisted personal identification details."
    },
    {
      "id": "TC-005",
      "title": "Logout from user profile",
      "description": "Verify that all roles can open the User Profile dropdown, click the Logout link, terminate the session, and be redirected to the login page, and that PIM endpoints are no longer accessible without re-authentication."
    },
    {
      "id": "TC-006",
      "title": "Human Resource Employee search-only access",
      "description": "Verify that a Human Resource Employee can log in, access /web/index.php/pim/viewEmployeeList, search and view employees, and view personal details, but cannot access /web/index.php/pim/addEmployee or modify employee records."
    }
  ],
  "acceptance_criteria": [
    "Administrative User and Administrator can successfully authenticate via the login page and access the PIM Employee List.",
    "Administrative User and Administrator can open the Add Employee page, enter required name fields, and save a new employee record without errors.",
    "Newly added employee is visible in the Employee List search results when queried by name.",
    "Personal details for the newly added employee are correctly displayed on the Personal Details page after creation.",
    "Human Resource Employee can view and search employees but cannot access the Add Employee page or modify employee records.",
    "Logout via the User Profile dropdown terminates the session and prevents access to PIM endpoints until re-authentication.",
    "All role permissions behave as specified for the scoped endpoints and pages, with no unauthorized access or modification."
  ],
  "priority": "High"
}
```