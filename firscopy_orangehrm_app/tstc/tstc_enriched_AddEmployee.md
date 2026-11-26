PIM Employee Provisioning and Search - Admin Login, Add Employee, Verify in Employee List, Logout
@scenario_end_to_end_add_and_verify_employee_with_authenticated_admin_rule_br_flow_001_br_flow_002
Test Scenario: End-to-end add and verify employee with authenticated admin (Rule: BR-FLOW-001, BR-FLOW-002)
   As a ADMINISTRATIVE USER I want to Logs in, navigates through PIM, adds an employee, verifies via search, and logs out so that Validates complete provisioning and verification flow with consistent navigation and data … having permissions Requires authentication, PIM access, and add employee permission; PIM access blocked after logout
   - User navigates to the login page— [WebPhpLoginPage | navigate | data: /web/index.php/auth/login]
      - Browser loads WebPhpLoginPage at URL /web/index.php/auth/login
      - Protected PIM URLs such as /web/index.php/pim/viewEmployeeList redirect to WebPhpLoginPage when unauthenticated
   - User enters "Admin" in the username field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username is visible and enabled for input
      - After typing, WebPhpLoginPage_txt_Username value equals "Admin" and is non-empty and format-valid per BR-AUTH-002
   - User enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password is visible, enabled, and masks entered characters
      - After typing, WebPhpLoginPage_txt_Password value equals "admin123" and meets password policy per BR-AUTH-003
   - User clicks the "Connexion" button to submit login— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - WebPhpLoginPage_btn_Login is visible and enabled before click
      - On click with valid credentials, user is redirected to WebPhpDashboardPage or WebIndexPhpDashboardIndexPage and an authenticated session is established per BR-AUTH-004 and BR-LOG-001
   - User views the dashboard page— [WebPhpDashboardPage | expect_visible | WebPhpDashboardPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the dashboard page">>
      - Dashboard content represented by WebPhpDashboardPage_ctrl_auto is visible and loaded
      - Session remains valid and user is not redirected back to WebPhpLoginPage per BR-SESSION-001
   - User fills the dashboard search field with "perfs"— [WebPhpDashboardPage | fill | WebPhpDashboardPage_txt_Rechercher | data: perfs]
      - WebPhpDashboardPage_txt_Rechercher is visible and enabled for typing
      - After typing, WebPhpDashboardPage_txt_Rechercher value equals "perfs" and no navigation to PIM occurs until a PIM control is clicked per BR-FLOW-001
   - User clicks the "Mes Infos" link to open My Details— [WebPhpDashboardPage | click | WebPhpDashboardPage_lnk_MesInfos]
      - WebPhpDashboardPage_lnk_MesInfos is visible and clickable in the dashboard
      - On click, browser navigates to /web/index.php/pim/viewMyDetails and access succeeds only while authenticated per BR-AUTH-001
   - User returns to the dashboard by clicking the "Dashboard" link— [WebPhpPimViewPersonalDetailsEmpNumberPage | click | WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_Dashboard]
      - WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_Dashboard is visible on the personal details view and enabled
      - On click, user is navigated back to WebPhpDashboardPage or WebIndexPhpDashboardIndexPage and session continuity is preserved per BR-SESSION-001
   - User clicks the "PIM" link in the sidebar— [WebPhpDashboardPage | click | WebPhpDashboardPage_lnk_Pim]
      - WebPhpDashboardPage_lnk_Pim is visible in the dashboard sidebar and clickable
      - On click, user is navigated to a PIM module page such as WebPhpPimViewEmployeeListPage and navigation is allowed only for authenticated users per BR-AUTH-001 and BR-PIM-001
   - User views the Employee List page— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the Employee List page">>
      - Employee list content represented by WebPhpPimViewEmployeeListPage_ctrl_auto is visible and loaded
      - Employee list grid is displayed and accessible per BR-PIM-001
   - User clicks the "Add" button to start adding an employee— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_btn_Add]
      - WebPhpPimViewEmployeeListPage_btn_Add is visible and enabled on the Employee List page
      - On click, user is navigated to WebPhpPimAddEmployeePage (/web/index.php/pim/addEmployee) and access is allowed only for users with add permission per BR-PIM-002
   - User views the Add Employee page— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the Add Employee page">>
      - WebPhpPimAddEmployeePage_ctrl_auto is visible indicating Add Employee page has loaded
      - WebPhpPimAddEmployeePage_txt_Firstname, WebPhpPimAddEmployeePage_txt_Middlename, and WebPhpPimAddEmployeePage_txt_Lastname controls are present per BR-EMP-001 to BR-EMP-003
   - User enters "Sarah" in the First Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Firstname | data: Sarah]
      - WebPhpPimAddEmployeePage_txt_Firstname is visible and enabled for input
      - After typing, WebPhpPimAddEmployeePage_txt_Firstname value equals "Sarah" and is non-empty and character-valid per BR-EMP-001
   - User enters "Jane" in the Middle Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Middlename | data: Jane]
      - WebPhpPimAddEmployeePage_txt_Middlename is visible and enabled for input
      - After typing, WebPhpPimAddEmployeePage_txt_Middlename value equals "Jane" and characters are valid per BR-EMP-003
   - User enters "Conor" in the Last Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Lastname | data: Conor]
      - WebPhpPimAddEmployeePage_txt_Lastname is visible and enabled for input
      - After typing, WebPhpPimAddEmployeePage_txt_Lastname value equals "Conor" and is non-empty and character-valid per BR-EMP-002
   - User clicks the "Save" button to create the employee— [WebPhpPimAddEmployeePage | click | WebPhpPimAddEmployeePage_btn_Save]
      - WebPhpPimAddEmployeePage_btn_Save is visible and enabled before click
      - On click with valid name fields, a new employee record is created, user is redirected to WebPhpPimViewPersonalDetailsEmpNumberPage, and creation is logged per BR-EMP-004, BR-EMP-005, and BR-LOG-002
   - User views the new employee Personal Details page— [WebPhpPimViewPersonalDetailsEmpNumberPage | expect_visible | WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the new employee Personal Details page">>
      - WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto is visible indicating Personal Details page has loaded for the new employee
      - Displayed firstname, middlename, and lastname fields on Personal Details match "Sarah", "Jane", and "Conor" per BR-PERSONAL-001
   - User verifies date and gender fields formatting— [WebPhpPimViewPersonalDetailsEmpNumberPage | expect_visible | WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies date and gender fields formatting">>
      - Date field on Personal Details shows a valid YYYY-MM-DD format per BR-PERSONAL-002
      - Gender radio buttons are visible, one option is selected, and selection reflects stored gender value per BR-PERSONAL-002
   - User clicks the "Employee List" link to return to the list— [WebPhpPimViewPersonalDetailsEmpNumberPage | click | WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_EmployeeList]
      - WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_EmployeeList is visible and clickable on Personal Details page
      - On click, user is navigated back to WebPhpPimViewEmployeeListPage and session remains active per BR-SESSION-001
   - User enters "Sarah Conor" in the employee name search field— [WebPhpPimViewEmployeeListPage | fill | WebPhpPimViewEmployeeListPage_txt_TypeForHints | data: Sarah Conor]
      - WebPhpPimViewEmployeeListPage_txt_TypeForHints is visible and enabled for input
      - After typing, WebPhpPimViewEmployeeListPage_txt_TypeForHints value equals "Sarah Conor" and contains no prohibited characters per BR-SEARCH-001
   - User clicks the "Rechercher" button to execute the search— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_btn_Rechercher]
      - WebPhpPimViewEmployeeListPage_btn_Rechercher is visible and enabled before click
      - On click, search is executed, results grid is refreshed, and search action is logged with criteria "Sarah Conor" per BR-SEARCH-002 and BR-LOG-003
   - User verifies that the newly added employee appears in the search results— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies that the newly added employee appears in the search results">>
      - Employee list grid within WebPhpPimViewEmployeeListPage_ctrl_auto shows at least one row matching first name "Sarah" and last name "Conor" per BR-SEARCH-003
      - Employee data in the matching row (names and key identifiers) matches the Personal Details and Add Employee data per BR-FLOW-002
   - User clicks the "Déconnexion" link to log out— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_mnu_Dconnexion]
      - WebPhpPimViewEmployeeListPage_mnu_Dconnexion is visible and clickable on the Employee List page
      - On click, user is redirected to WebPhpLoginPage (/web/index.php/auth/login), session is invalidated per BR-SESSION-002, and logout event is logged per BR-LOG-004
   - User verifies that protected PIM pages are no longer accessible without re-authentication— [WebIndexPhpPimViewemployeelistPage | navigate | data: /web/index.php/pim/viewEmployeeList]
      - Direct navigation to /web/index.php/pim/viewEmployeeList results in redirect back to WebPhpLoginPage per BR-AUTH-001
      - No PIM content or employee data is displayed until a new valid login is performed
@scenario_login_input_validation_with_empty_username_rule_br_auth_002_br_ux_001
Test Scenario: Login input validation with empty username (Rule: BR-AUTH-002, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts login without entering a username so that Ensures username validation prevents authentication and shows actionable error … having permissions Requires access to login page; authentication should be blocked when username is empty
   - User is on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page">>
      - WebPhpLoginPage_ctrl_auto is visible indicating login page is loaded at /web/index.php/auth/login
      - WebPhpLoginPage_txt_Username and WebPhpLoginPage_txt_Password controls are visible
   - User leaves the username field empty and enters "admin123" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: admin123]
      - WebPhpLoginPage_txt_Password is visible and enabled and accepts input "admin123"
      - WebPhpLoginPage_txt_Username remains empty while WebPhpLoginPage_txt_Password meets basic policy per BR-AUTH-003
   - User clicks the "Connexion" button— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - WebPhpLoginPage_btn_Login is visible and enabled before click
      - On click with empty username, user remains on WebPhpLoginPage, no authenticated session is created per BR-AUTH-002, and a username-required error message alias is visible per BR-UX-001
@scenario_login_input_validation_with_empty_password_rule_br_auth_003_br_ux_001
Test Scenario: Login input validation with empty password (Rule: BR-AUTH-003, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts login without entering a password so that Ensures password validation prevents authentication and shows actionable error … having permissions Requires access to login page; authentication should be blocked when password is empty
   - User is on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page">>
      - WebPhpLoginPage_ctrl_auto is visible indicating login page is loaded at /web/index.php/auth/login
      - Login form controls including WebPhpLoginPage_txt_Username and WebPhpLoginPage_txt_Password are displayed
   - User enters "Admin" in the username field and leaves the password field empty— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username is visible and enabled and accepts input "Admin"
      - WebPhpLoginPage_txt_Username value is "Admin" and format-valid per BR-AUTH-002 while WebPhpLoginPage_txt_Password remains empty
   - User clicks the "Connexion" button— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - WebPhpLoginPage_btn_Login is visible and enabled before click
      - On click with empty password, user remains on WebPhpLoginPage, no authenticated session is created per BR-AUTH-003, and a password-required error message alias is visible per BR-UX-001
@scenario_authentication_failure_with_invalid_credentials_rule_br_auth_004
Test Scenario: Authentication failure with invalid credentials (Rule: BR-AUTH-004)
   As a ADMINISTRATIVE USER I want to Attempts login with incorrect username or password so that Verifies failed authentication keeps user on login page with error feedback … having permissions Requires access to login page; authentication must fail with invalid credentials
   - User is on the login page— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the login page">>
      - WebPhpLoginPage_ctrl_auto is visible indicating login page is loaded at /web/index.php/auth/login
      - Login form is ready for input with WebPhpLoginPage_txt_Username and WebPhpLoginPage_txt_Password visible
   - User enters "Admin" in the username field and "wrong_password" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Username | data: Admin]
      - WebPhpLoginPage_txt_Username is visible and enabled and accepts input "Admin"
      - WebPhpLoginPage_txt_Username value equals "Admin" and WebPhpLoginPage_txt_Password is subsequently filled with "wrong_password" and both inputs are non-empty and format-valid
   - User enters "wrong_password" in the password field— [WebPhpLoginPage | fill | WebPhpLoginPage_txt_Password | data: wrong_password]
      - WebPhpLoginPage_txt_Password is visible and enabled and accepts input "wrong_password"
      - WebPhpLoginPage_txt_Password value equals "wrong_password" and is non-empty prior to login attempt
   - User clicks the "Connexion" button— [WebPhpLoginPage | click | WebPhpLoginPage_btn_Login]
      - WebPhpLoginPage_btn_Login is visible and enabled before click
      - On click with invalid credentials, user remains on WebPhpLoginPage, is not redirected to any dashboard page per BR-AUTH-004, and an invalid-credentials error message alias is displayed per BR-AUTH-004 and BR-UX-001
@scenario_unauthenticated_access_to_pim_redirects_to_login_rule_br_auth_001_br_pim_001
Test Scenario: Unauthenticated access to PIM redirects to login (Rule: BR-AUTH-001, BR-PIM-001)
   As a HUMAN RESOURCE EMPLOYEE I want to Attempts to access PIM Employee List without logging in so that Ensures protected PIM pages are not accessible without authentication … having permissions No authenticated session; PIM Employee List must be protected and require login
   - User has no active authenticated session— [WebPhpLoginPage | expect_visible | WebPhpLoginPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User has no active authenticated session">>
      - No valid session cookie is present or session is marked unauthenticated
      - WebPhpLoginPage is the default page for unauthenticated access attempts
   - User navigates directly to the Employee List page URL— [WebIndexPhpPimViewemployeelistPage | navigate | data: /web/index.php/pim/viewEmployeeList]
      - HTTP request to /web/index.php/pim/viewEmployeeList results in redirect to WebPhpLoginPage per BR-AUTH-001 and BR-PIM-001
      - No employee list content is rendered before login; only login page controls are visible
@scenario_add_employee_mandatory_first_name_validation_rule_br_emp_001_br_emp_004
Test Scenario: Add Employee mandatory first name validation (Rule: BR-EMP-001, BR-EMP-004)
   As a ADMINISTRATOR I want to Attempts to save a new employee without a first name so that Ensures first name is required and prevents record creation when missing … having permissions Requires authenticated session with Add Employee access; save must be blocked when first name is empty
   - User is authenticated and on the Add Employee page— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Add Employee page">>
      - WebPhpPimAddEmployeePage_ctrl_auto is visible indicating Add Employee page is loaded at /web/index.php/pim/addEmployee
      - Session is valid per BR-SESSION-001 and name fields are visible
   - User leaves the First Name field empty and enters "Jane" in the Middle Name field and "Conor" in the Last Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Middlename | data: Jane]
      - WebPhpPimAddEmployeePage_txt_Firstname remains empty before save attempt
      - WebPhpPimAddEmployeePage_txt_Middlename and WebPhpPimAddEmployeePage_txt_Lastname are visible and enabled and accept "Jane" and "Conor" respectively, with Last Name non-empty per BR-EMP-002
   - User enters "Conor" in the Last Name field while First Name is empty— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Lastname | data: Conor]
      - WebPhpPimAddEmployeePage_txt_Lastname value equals "Conor" and is non-empty
      - WebPhpPimAddEmployeePage_txt_Firstname value remains empty prior to clicking Save
   - User clicks the "Save" button— [WebPhpPimAddEmployeePage | click | WebPhpPimAddEmployeePage_btn_Save]
      - WebPhpPimAddEmployeePage_btn_Save is visible and enabled before click
      - On click with empty first name, employee record is not created, user remains on WebPhpPimAddEmployeePage per BR-EMP-001 and BR-EMP-004, and a first-name-required error message alias is visible per BR-UX-001
@scenario_add_employee_mandatory_last_name_validation_rule_br_emp_002_br_emp_004
Test Scenario: Add Employee mandatory last name validation (Rule: BR-EMP-002, BR-EMP-004)
   As a ADMINISTRATOR I want to Attempts to save a new employee without a last name so that Ensures last name is required and prevents record creation when missing … having permissions Requires authenticated session with Add Employee access; save must be blocked when last name is empty
   - User is authenticated and on the Add Employee page— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Add Employee page">>
      - WebPhpPimAddEmployeePage_ctrl_auto is visible indicating Add Employee page is loaded at /web/index.php/pim/addEmployee
      - User has add permission per BR-PIM-002 and name fields are visible
   - User enters "Sarah" in the First Name field and "Jane" in the Middle Name field and leaves the Last Name field empty— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Firstname | data: Sarah]
      - WebPhpPimAddEmployeePage_txt_Firstname is visible and enabled and accepts "Sarah"
      - WebPhpPimAddEmployeePage_txt_Middlename is filled with "Jane" and WebPhpPimAddEmployeePage_txt_Lastname remains empty, with First Name non-empty per BR-EMP-001
   - User enters "Jane" in the Middle Name field while Last Name is empty— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Middlename | data: Jane]
      - WebPhpPimAddEmployeePage_txt_Middlename value equals "Jane" and is character-valid
      - WebPhpPimAddEmployeePage_txt_Lastname value remains empty prior to clicking Save
   - User clicks the "Save" button— [WebPhpPimAddEmployeePage | click | WebPhpPimAddEmployeePage_btn_Save]
      - WebPhpPimAddEmployeePage_btn_Save is visible and enabled before click
      - On click with empty last name, employee record is not created, user remains on WebPhpPimAddEmployeePage per BR-EMP-002 and BR-EMP-004, and a last-name-required error message alias is visible per BR-UX-001
@scenario_add_employee_middle_name_optional_validation_rule_br_emp_003
Test Scenario: Add Employee middle name optional validation (Rule: BR-EMP-003)
   As a ADMINISTRATOR I want to Adds an employee without a middle name so that Confirms middle name can be omitted while still creating a valid employee record … having permissions Requires authenticated session with Add Employee access; save should succeed when middle name is empty
   - User is authenticated and on the Add Employee page— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Add Employee page">>
      - WebPhpPimAddEmployeePage_ctrl_auto is visible indicating Add Employee page is loaded at /web/index.php/pim/addEmployee
      - Session is valid per BR-SESSION-001 and name fields are visible
   - User enters "Sarah" in the First Name field and leaves the Middle Name field empty and enters "Conor" in the Last Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Firstname | data: Sarah]
      - WebPhpPimAddEmployeePage_txt_Firstname is visible and enabled and accepts "Sarah"
      - WebPhpPimAddEmployeePage_txt_Lastname is filled with "Conor" while WebPhpPimAddEmployeePage_txt_Middlename remains empty, and First and Last Name satisfy BR-EMP-001 and BR-EMP-002
   - User enters "Conor" in the Last Name field while Middle Name is empty— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Lastname | data: Conor]
      - WebPhpPimAddEmployeePage_txt_Lastname value equals "Conor" and is non-empty and character-valid
      - WebPhpPimAddEmployeePage_txt_Middlename value remains empty prior to clicking Save
   - User clicks the "Save" button— [WebPhpPimAddEmployeePage | click | WebPhpPimAddEmployeePage_btn_Save]
      - WebPhpPimAddEmployeePage_btn_Save is visible and enabled before click
      - On click with empty middle name but valid first and last names, employee record is created, user is redirected to WebPhpPimViewPersonalDetailsEmpNumberPage per BR-EMP-004 and BR-EMP-005, and Personal Details shows empty or absent middle name per BR-PERSONAL-001
@scenario_add_employee_invalid_characters_in_middle_name_rule_br_emp_003_br_ux_001
Test Scenario: Add Employee invalid characters in middle name (Rule: BR-EMP-003, BR-UX-001)
   As a ADMINISTRATOR I want to Attempts to save an employee with invalid characters in middle name so that Ensures invalid middle name input is rejected with clear error … having permissions Requires authenticated session with Add Employee access; save must be blocked when middle name contains invalid characters
   - User is authenticated and on the Add Employee page— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Add Employee page">>
      - WebPhpPimAddEmployeePage_ctrl_auto is visible indicating Add Employee page is loaded at /web/index.php/pim/addEmployee
      - Name fields WebPhpPimAddEmployeePage_txt_Firstname, WebPhpPimAddEmployeePage_txt_Middlename, and WebPhpPimAddEmployeePage_txt_Lastname are visible
   - User enters "Sarah" in the First Name field and "<invalid>" in the Middle Name field and "Conor" in the Last Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Firstname | data: Sarah]
      - WebPhpPimAddEmployeePage_txt_Firstname is visible and enabled and accepts "Sarah"
      - WebPhpPimAddEmployeePage_txt_Middlename is filled with "<invalid>" and WebPhpPimAddEmployeePage_txt_Lastname with "Conor", and middle name contains prohibited characters per BR-EMP-003
   - User enters "<invalid>" in the Middle Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Middlename | data: <invalid>]
      - WebPhpPimAddEmployeePage_txt_Middlename value equals "<invalid>" after input
      - Validation logic flags WebPhpPimAddEmployeePage_txt_Middlename as containing invalid characters per BR-EMP-003
   - User enters "Conor" in the Last Name field— [WebPhpPimAddEmployeePage | fill | WebPhpPimAddEmployeePage_txt_Lastname | data: Conor]
      - WebPhpPimAddEmployeePage_txt_Lastname value equals "Conor" and is non-empty
      - Only middle name field is invalid while first and last names remain valid
   - User clicks the "Save" button— [WebPhpPimAddEmployeePage | click | WebPhpPimAddEmployeePage_btn_Save]
      - WebPhpPimAddEmployeePage_btn_Save is visible and enabled before click
      - On click with invalid middle name, employee record is not created, user remains on WebPhpPimAddEmployeePage per BR-EMP-004, and a middle-name-invalid-characters error message alias is visible per BR-UX-001
@scenario_employee_list_search_with_valid_name_and_no_results_rule_br_search_001_br_search_002
Test Scenario: Employee List search with valid name and no results (Rule: BR-SEARCH-001, BR-SEARCH-002)
   As a ADMINISTRATIVE USER I want to Searches for an employee name that does not exist so that Verifies search executes and shows empty results with appropriate message … having permissions Requires authenticated session with access to Employee List; search must execute even when no results
   - User is authenticated and on the Employee List page— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Employee List page">>
      - WebPhpPimViewEmployeeListPage_ctrl_auto is visible indicating Employee List page is loaded at /web/index.php/pim/viewEmployeeList
      - Employee list search input WebPhpPimViewEmployeeListPage_txt_TypeForHints is visible
   - User enters "Nonexistent Employee" in the employee name search field— [WebPhpPimViewEmployeeListPage | fill | WebPhpPimViewEmployeeListPage_txt_TypeForHints | data: Nonexistent Employee]
      - WebPhpPimViewEmployeeListPage_txt_TypeForHints is enabled and accepts "Nonexistent Employee"
      - Search text value equals "Nonexistent Employee" and passes validation per BR-SEARCH-001
   - User clicks the "Rechercher" button— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_btn_Rechercher]
      - WebPhpPimViewEmployeeListPage_btn_Rechercher is visible and enabled before click
      - On click, search is executed, results grid is refreshed per BR-SEARCH-002, and search action is logged per BR-LOG-003
   - User sees no employees in the search results and an informative message— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees no employees in the search results and an informative message">>
      - Results grid within WebPhpPimViewEmployeeListPage_ctrl_auto shows zero matching employees for "Nonexistent Employee" per BR-SEARCH-002
      - A no-results informational message alias (e.g., msg_NoEmployeesFound) is visible per BR-SEARCH-002
@scenario_employee_list_search_input_invalid_characters_rule_br_search_001_br_ux_001
Test Scenario: Employee List search input invalid characters (Rule: BR-SEARCH-001, BR-UX-001)
   As a ADMINISTRATIVE USER I want to Attempts search with prohibited characters in search input so that Ensures invalid search input is rejected and search not executed … having permissions Requires authenticated session with access to Employee List; search must be blocked when input contains prohibited characters
   - User is authenticated and on the Employee List page— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and on the Employee List page">>
      - WebPhpPimViewEmployeeListPage_ctrl_auto is visible indicating Employee List page is loaded at /web/index.php/pim/viewEmployeeList
      - Search input WebPhpPimViewEmployeeListPage_txt_TypeForHints is ready for entry
   - User enters "<script>" in the employee name search field— [WebPhpPimViewEmployeeListPage | fill | WebPhpPimViewEmployeeListPage_txt_TypeForHints | data: <script>]
      - WebPhpPimViewEmployeeListPage_txt_TypeForHints is enabled and accepts "<script>" as raw input
      - Validation flags the value "<script>" as violating allowed characters per BR-SEARCH-001
   - User clicks the "Rechercher" button— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_btn_Rechercher]
      - WebPhpPimViewEmployeeListPage_btn_Rechercher is visible and enabled before click
      - On click with invalid search text, search is not executed, results grid is not refreshed per BR-SEARCH-001, and an invalid-search-characters error message alias is visible per BR-UX-001
@scenario_personal_details_name_consistency_after_add_employee_rule_br_personal_001
Test Scenario: Personal Details name consistency after Add Employee (Rule: BR-PERSONAL-001)
   As a ADMINISTRATIVE USER I want to Compares name fields between Add Employee and Personal Details so that Ensures names displayed in Personal Details match those entered during creation … having permissions Requires prior successful Add Employee operation and access to Personal Details for the new employee
   - User has just created an employee via Add Employee with "Sarah", "Jane", and "Conor"— [WebPhpPimAddEmployeePage | expect_visible | WebPhpPimAddEmployeePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User has just created an employee via Add Employee with "Sarah", "Jane", and "Conor"">>
      - Previous Add Employee submission used WebPhpPimAddEmployeePage_txt_Firstname="Sarah", WebPhpPimAddEmployeePage_txt_Middlename="Jane", WebPhpPimAddEmployeePage_txt_Lastname="Conor"
      - Save action redirected to WebPhpPimViewPersonalDetailsEmpNumberPage per BR-EMP-005
   - User views the Personal Details page for the new employee— [WebPhpPimViewPersonalDetailsEmpNumberPage | expect_visible | WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User views the Personal Details page for the new employee">>
      - WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto is visible indicating Personal Details page for the new employee is loaded
      - Name fields on Personal Details are visible and readable
   - User verifies that firstname, middlename, and lastname fields show "Sarah", "Jane", and "Conor" respectively— [WebPhpPimViewPersonalDetailsEmpNumberPage | assert_text | WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto | data: Sarah Jane Conor]
      <<UNRESOLVED: missing control for "User verifies that firstname, middlename, and lastname fields show "Sarah", "Jane", and "Conor" respectively">>
      - Firstname field on Personal Details shows "Sarah", middlename shows "Jane", lastname shows "Conor" per BR-PERSONAL-001
      - No discrepancy exists between Add Employee input values and Personal Details displayed data per BR-FLOW-002
@scenario_logout_terminates_session_and_blocks_further_pim_access_rule_br_session_002
Test Scenario: Logout terminates session and blocks further PIM access (Rule: BR-SESSION-002)
   As a HUMAN RESOURCE EMPLOYEE I want to Logs out from Employee List and attempts to access PIM again so that Verifies logout invalidates session and enforces re-authentication for PIM … having permissions Requires authenticated session with access to Employee List; after logout, PIM access must be blocked until re-authentication
   - User is authenticated and currently on the Employee List page— [WebPhpPimViewEmployeeListPage | expect_visible | WebPhpPimViewEmployeeListPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is authenticated and currently on the Employee List page">>
      - WebPhpPimViewEmployeeListPage_ctrl_auto is visible indicating Employee List page is loaded at /web/index.php/pim/viewEmployeeList
      - Session is active per BR-SESSION-001 and employee data is accessible
   - User clicks the "Déconnexion" link— [WebPhpPimViewEmployeeListPage | click | WebPhpPimViewEmployeeListPage_mnu_Dconnexion]
      - WebPhpPimViewEmployeeListPage_mnu_Dconnexion is visible and clickable on Employee List page
      - On click, user is redirected to WebPhpLoginPage (/web/index.php/auth/login) per BR-SESSION-002 and logout event is logged per BR-LOG-004
   - User attempts to navigate back to the Employee List page URL— [WebIndexPhpPimViewemployeelistPage | navigate | data: /web/index.php/pim/viewEmployeeList]
      - Navigation to /web/index.php/pim/viewEmployeeList after logout results in redirect to WebPhpLoginPage per BR-AUTH-001
      - No employee data or PIM content is accessible without re-authentication
Roles (reused across scenarios):
- ADMINISTRATIVE USER: Authenticated HR administrator who can log in, navigate to PIM, add employees via Add Employee, search and view employees in Employee List, view Personal Details, and log out; cannot perform PIM actions after logout.
- ADMINISTRATOR: Privileged user equivalent to Administrative User who can authenticate, access PIM, add employees, view and search Employee List, view Personal Details, and log out; subject to mandatory field and access control rules.
- HUMAN RESOURCE EMPLOYEE: Authenticated HR staff who can log in, access Employee List, search and view employees and their Personal Details, and log out; cannot add new employees or modify personal details in this scenario.