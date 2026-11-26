PIM Employee Provisioning and Search - Admin Login, Add Employee, Verify in Employee List, Logout

@scenario_end_to_end_add_and_verify_employee_with_authenticated_admin_rule_br_flow_001_br_flow_002
Test Scenario: End-to-end add and verify employee with authenticated admin (Rule: BR-FLOW-001, BR-FLOW-002)
   As a ADMINISTRATIVE USER I want to Logs in, navigates through PIM, adds an employee, verifies via search, and logs out so that Validates complete provisioning and verification flow with consistent navigation and data
   - Given the user navigates to the login page
      - User is shown /web/index.php/auth/login
      - Protected PIM URLs redirect to /web/index.php/auth/login when unauthenticated per BR-AUTH-001
   - When the user enters "Admin" in the username field
      - Username input on /web/index.php/auth/login contains "Admin"
      - Username is non-empty and format-valid per BR-AUTH-002
   - And the user enters "admin123" in the password field
      - Password input on /web/index.php/auth/login contains "admin123"
      - Password is non-empty and meets policy per BR-AUTH-003
   - And the user clicks the "Connexion" button to submit login
      - On valid credentials, user is redirected to /web/index.php/dashboard/index per BR-AUTH-004
      - An authenticated session is established and logged per BR-LOG-001
   - Then the user views the dashboard page
      - Current URL is /web/index.php/dashboard/index
      - Session remains valid per BR-SESSION-001
   - When the user fills the dashboard search field with "perfs"
      - Dashboard search field contains "perfs"
      - No navigation to PIM occurs until a PIM control is clicked per BR-FLOW-001
   - And the user clicks the "Mes Infos" link to open My Details
      - User is navigated to /web/index.php/pim/viewMyDetails
      - Access to My Details succeeds only while authenticated per BR-AUTH-001
   - Then the user returns to the dashboard by clicking the "Dashboard" link
      - User is navigated back to /web/index.php/dashboard/index
      - Session continuity is preserved per BR-SESSION-001
   - When the user clicks the "PIM" link in the sidebar
      - User is navigated to a PIM module page such as /web/index.php/pim/viewEmployeeList per BR-PIM-001
      - Navigation to PIM is allowed only for authenticated users per BR-AUTH-001
   - Then the user views the Employee List page
      - Current URL is /web/index.php/pim/viewEmployeeList
      - Employee list grid is displayed and accessible per BR-PIM-001
   - When the user clicks the "Add" button to start adding an employee
      - User is navigated to /web/index.php/pim/addEmployee per BR-PIM-002
      - Access to Add Employee is allowed only for users with add permission per BR-PIM-002
   - Then the user views the Add Employee page
      - Current URL is /web/index.php/pim/addEmployee
      - First Name, Middle Name, and Last Name inputs are present per BR-EMP-001 to BR-EMP-003
   - When the user enters "Sarah" in the First Name field
      - First Name field contains "Sarah" on /web/index.php/pim/addEmployee
      - First Name is non-empty and character-valid per BR-EMP-001
   - And the user enters "Jane" in the Middle Name field
      - Middle Name field contains "Jane" on /web/index.php/pim/addEmployee
      - Middle Name characters are valid per BR-EMP-003
   - And the user enters "Conor" in the Last Name field
      - Last Name field contains "Conor" on /web/index.php/pim/addEmployee
      - Last Name is non-empty and character-valid per BR-EMP-002
   - And the user clicks the "Save" button to create the employee
      - All name fields pass validation and a new employee record is created per BR-EMP-004
      - System redirects to /web/index.php/pim/viewPersonalDetails/empNumber/{newEmpNumber} and logs creation per BR-EMP-005 and BR-LOG-002
   - Then the user views the new employee Personal Details page
      - Current URL matches /web/index.php/pim/viewPersonalDetails/empNumber/*
      - Displayed firstname, middlename, and lastname match "Sarah", "Jane", "Conor" per BR-PERSONAL-001
   - And the user verifies date and gender fields formatting
      - Date field yyyy_mm_dd shows a valid YYYY-MM-DD format per BR-PERSONAL-002
      - Gender radio buttons reflect stored value per BR-PERSONAL-002
   - When the user clicks the "Employee List" link to return to the list
      - User is navigated back to /web/index.php/pim/viewEmployeeList
      - Session remains active during navigation per BR-SESSION-001
   - Then the user enters "Sarah Conor" in the employee name search field
      - Employee name search input contains "Sarah Conor" on /web/index.php/pim/viewEmployeeList
      - Search text passes validation and contains no prohibited characters per BR-SEARCH-001
   - And the user clicks the "Rechercher" button to execute the search
      - Search is executed and results grid is refreshed per BR-SEARCH-002
      - Search action is logged with criteria "Sarah Conor" per BR-LOG-003
   - Then the user verifies that the newly added employee appears in the search results
      - Search results include an entry with first name "Sarah" and last name "Conor" per BR-SEARCH-003
      - Employee data in results matches Personal Details and Add Employee data per BR-FLOW-002
   - When the user clicks the "Déconnexion" link to log out
      - User is redirected to /web/index.php/auth/login and session is invalidated per BR-SESSION-002
      - Logout event is logged with actor and timestamp per BR-LOG-004
   - Then the user verifies that protected PIM pages are no longer accessible without re-authentication
      - Direct navigation to /web/index.php/pim/viewEmployeeList redirects back to /web/index.php/auth/login per BR-AUTH-001
      - No PIM content is shown until a new valid login is performed

@scenario_login_input_validation_with_empty_username_rule_br_auth_002_br_ux_001
Test Scenario: Login input validation with empty username (Rule: BR-AUTH-002, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts login without entering a username so that Ensures username validation prevents authentication and shows actionable error
   - Given the user is on the login page
      - Current URL is /web/index.php/auth/login
      - Username and password fields are visible
   - When the user leaves the username field empty and enters "admin123" in the password field
      - Password field contains "admin123" while username is empty
      - Password meets basic policy per BR-AUTH-003
   - And the user clicks the "Connexion" button
      - User remains on /web/index.php/auth/login and authentication is not attempted per BR-AUTH-002
      - An error message indicates username is required and how to correct it per BR-UX-001

@scenario_login_input_validation_with_empty_password_rule_br_auth_003_br_ux_001
Test Scenario: Login input validation with empty password (Rule: BR-AUTH-003, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts login without entering a password so that Ensures password validation prevents authentication and shows actionable error
   - Given the user is on the login page
      - Current URL is /web/index.php/auth/login
      - Login form is displayed
   - When the user enters "Admin" in the username field and leaves the password field empty
      - Username field contains "Admin" while password is empty
      - Username format is valid per BR-AUTH-002
   - And the user clicks the "Connexion" button
      - User remains on /web/index.php/auth/login and authentication is not attempted per BR-AUTH-003
      - An error message indicates password is required and how to correct it per BR-UX-001

@scenario_authentication_failure_with_invalid_credentials_rule_br_auth_004
Test Scenario: Authentication failure with invalid credentials (Rule: BR-AUTH-004)
   As a ADMINISTRATIVE USER I want to Attempts login with incorrect username or password so that Verifies failed authentication keeps user on login page with error feedback
   - Given the user is on the login page
      - Current URL is /web/index.php/auth/login
      - Login form is ready for input
   - When the user enters "Admin" in the username field and "wrong_password" in the password field
      - Username field contains "Admin" and password field contains "wrong_password"
      - Inputs are non-empty and format-valid
   - And the user clicks the "Connexion" button
      - User remains on /web/index.php/auth/login and is not redirected to dashboard per BR-AUTH-004
      - An error message such as invalid username or password is displayed per BR-AUTH-004 and BR-UX-001

@scenario_unauthenticated_access_to_pim_redirects_to_login_rule_br_auth_001_br_pim_001
Test Scenario: Unauthenticated access to PIM redirects to login (Rule: BR-AUTH-001, BR-PIM-001)
   As a HUMAN RESOURCE EMPLOYEE I want to Attempts to access PIM Employee List without logging in so that Ensures protected PIM pages are not accessible without authentication
   - Given the user has no active authenticated session
      - Session cookie is absent or invalid
      - User is not logged in
   - When the user navigates directly to the Employee List page URL
      - Request to /web/index.php/pim/viewEmployeeList results in redirect to /web/index.php/auth/login per BR-AUTH-001 and BR-PIM-001
      - No employee data is displayed before login

@scenario_add_employee_mandatory_first_name_validation_rule_br_emp_001_br_emp_004
Test Scenario: Add Employee mandatory first name validation (Rule: BR-EMP-001, BR-EMP-004)
   As a ADMINISTRATOR I want to Attempts to save a new employee without a first name so that Ensures first name is required and prevents record creation when missing
   - Given the user is authenticated and on the Add Employee page
      - Current URL is /web/index.php/pim/addEmployee
      - Session is valid per BR-SESSION-001
   - When the user leaves the First Name field empty and enters "Jane" in the Middle Name field and "Conor" in the Last Name field
      - Middle Name field contains "Jane" and Last Name field contains "Conor" while First Name is empty
      - Last Name is non-empty per BR-EMP-002
   - And the user clicks the "Save" button
      - Employee record is not created and user remains on /web/index.php/pim/addEmployee per BR-EMP-001 and BR-EMP-004
      - An error message indicates First Name is required per BR-UX-001

@scenario_add_employee_mandatory_last_name_validation_rule_br_emp_002_br_emp_004
Test Scenario: Add Employee mandatory last name validation (Rule: BR-EMP-002, BR-EMP-004)
   As a ADMINISTRATOR I want to Attempts to save a new employee without a last name so that Ensures last name is required and prevents record creation when missing
   - Given the user is authenticated and on the Add Employee page
      - Current URL is /web/index.php/pim/addEmployee
      - User has add permission per BR-PIM-002
   - When the user enters "Sarah" in the First Name field and "Jane" in the Middle Name field and leaves the Last Name field empty
      - First Name field contains "Sarah" and Middle Name field contains "Jane" while Last Name is empty
      - First Name is non-empty per BR-EMP-001
   - And the user clicks the "Save" button
      - Employee record is not created and user remains on /web/index.php/pim/addEmployee per BR-EMP-002 and BR-EMP-004
      - An error message indicates Last Name is required per BR-UX-001

@scenario_add_employee_middle_name_optional_validation_rule_br_emp_003
Test Scenario: Add Employee middle name optional validation (Rule: BR-EMP-003)
   As a ADMINISTRATOR I want to Adds an employee without a middle name so that Confirms middle name can be omitted while still creating a valid employee record
   - Given the user is authenticated and on the Add Employee page
      - Current URL is /web/index.php/pim/addEmployee
      - Session is valid per BR-SESSION-001
   - When the user enters "Sarah" in the First Name field and leaves the Middle Name field empty and enters "Conor" in the Last Name field
      - First Name field contains "Sarah" and Last Name field contains "Conor" while Middle Name is empty
      - First and Last Name satisfy BR-EMP-001 and BR-EMP-002
   - And the user clicks the "Save" button
      - Employee record is created and user is redirected to /web/index.php/pim/viewPersonalDetails/empNumber/{newEmpNumber} per BR-EMP-004 and BR-EMP-005
      - Personal Details page shows empty or absent middle name per BR-PERSONAL-001

@scenario_add_employee_invalid_characters_in_middle_name_rule_br_emp_003_br_ux_001
Test Scenario: Add Employee invalid characters in middle name (Rule: BR-EMP-003, BR-UX-001)
   As a ADMINISTRATOR I want to Attempts to save an employee with invalid characters in middle name so that Ensures invalid middle name input is rejected with clear error
   - Given the user is authenticated and on the Add Employee page
      - Current URL is /web/index.php/pim/addEmployee
      - Name fields are visible
   - When the user enters "Sarah" in the First Name field and "<invalid>" in the Middle Name field and "Conor" in the Last Name field
      - Middle Name field contains "<invalid>" while First Name is "Sarah" and Last Name is "Conor"
      - Middle Name contains prohibited characters per BR-EMP-003
   - And the user clicks the "Save" button
      - Employee record is not created and user remains on /web/index.php/pim/addEmployee per BR-EMP-004
      - An error message indicates Middle Name contains invalid characters per BR-UX-001

@scenario_employee_list_search_with_valid_name_and_no_results_rule_br_search_001_br_search_002
Test Scenario: Employee List search with valid name and no results (Rule: BR-SEARCH-001, BR-SEARCH-002)
   As a ADMINISTRATIVE USER I want to Searches for an employee name that does not exist so that Verifies search executes and shows empty results with appropriate message
   - Given the user is authenticated and on the Employee List page
      - Current URL is /web/index.php/pim/viewEmployeeList
      - Employee list search input is visible
   - When the user enters "Nonexistent Employee" in the employee name search field
      - Search input contains "Nonexistent Employee"
      - Search text passes validation per BR-SEARCH-001
   - And the user clicks the "Rechercher" button
      - Search is executed and results grid is refreshed per BR-SEARCH-002
      - Search action is logged per BR-LOG-003
   - Then the user sees no employees in the search results and an informative message
      - Results grid shows no matching employees for "Nonexistent Employee" per BR-SEARCH-002
      - A message such as "No employees found" is displayed per BR-SEARCH-002

@scenario_employee_list_search_input_invalid_characters_rule_br_search_001_br_ux_001
Test Scenario: Employee List search input invalid characters (Rule: BR-SEARCH-001, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts search with prohibited characters in search input so that Ensures invalid search input is rejected and search not executed
   - Given the user is authenticated and on the Employee List page
      - Current URL is /web/index.php/pim/viewEmployeeList
      - Search input is ready for entry
   - When the user enters "<script>" in the employee name search field
      - Search input contains "<script>"
      - Search text violates allowed characters per BR-SEARCH-001
   - And the user clicks the "Rechercher" button
      - Search is not executed and results grid is not refreshed per BR-SEARCH-001
      - An error message indicates invalid search characters and how to correct them per BR-UX-001

@scenario_personal_details_name_consistency_after_add_employee_rule_br_personal_001
Test Scenario: Personal Details name consistency after Add Employee (Rule: BR-PERSONAL-001)
   As a ADMINISTRATIVE USER I want to Compares name fields between Add Employee and Personal Details so that Ensures names displayed in Personal Details match those entered during creation
   - Given the user has just created an employee via Add Employee with "Sarah", "Jane", and "Conor"
      - Add Employee form was submitted with First Name "Sarah", Middle Name "Jane", Last Name "Conor"
      - Save action redirected to Personal Details per BR-EMP-005
   - When the user views the Personal Details page for the new employee
      - Current URL matches /web/index.php/pim/viewPersonalDetails/empNumber/*
      - Name fields are visible
   - Then the user verifies that firstname, middlename, and lastname fields show "Sarah", "Jane", and "Conor" respectively
      - Firstname field shows "Sarah", middlename shows "Jane", lastname shows "Conor" per BR-PERSONAL-001
      - No discrepancy exists between Add Employee and Personal Details data per BR-FLOW-002

@scenario_logout_terminates_session_and_blocks_further_pim_access_rule_br_session_002
Test Scenario: Logout terminates session and blocks further PIM access (Rule: BR-SESSION-002)
   As a HUMAN RESOURCE EMPLOYEE I want to Logs out from Employee List and attempts to access PIM again so that Verifies logout invalidates session and enforces re-authentication for PIM
   - Given the user is authenticated and currently on the Employee List page
      - Current URL is /web/index.php/pim/viewEmployeeList
      - Session is active per BR-SESSION-001
   - When the user clicks the "Déconnexion" link
      - User is redirected to /web/index.php/auth/login per BR-SESSION-002
      - Logout event is logged per BR-LOG-004
   - Then the user attempts to navigate back to the Employee List page URL
      - Navigation to /web/index.php/pim/viewEmployeeList redirects to /web/index.php/auth/login per BR-AUTH-001
      - No employee data is accessible without re-authentication
Roles (reused across scenarios):
- ADMINISTRATIVE USER: Authenticated HR administrator who can log in, navigate to PIM, add employees via Add Employee, search and view employees in Employee List, view Personal Details, and log out; cannot perform PIM actions after logout.
- HUMAN RESOURCE EMPLOYEE: Authenticated HR staff who can log in, access Employee List, search and view employees and their Personal Details, and log out; cannot add new employees or modify personal details in this scenario.
- ADMINISTRATOR: Privileged user equivalent to Administrative User who can authenticate, access PIM, add employees, view and search Employee List, view Personal Details, and log out; subject to mandatory field and access control rules.
