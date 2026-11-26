# Business Rules Document  
**Scenario:** Administrative user logs in, adds a new employee in the PIM module, verifies the employee in the employee list search, and logs out.  
**System Context:** OrangeHRM – Authentication, PIM Employee List, PIM Add Employee, PIM Personal Details, Logout  

---

## 1. Authentication & Session Management

### 1. User Authentication Requirement

**Rule 1 – Authenticated Access to PIM Features**  
- **Rule ID:** BR-AUTH-001  
- **Description:** The administrative user must be successfully authenticated before accessing the dashboard, PIM module, Add Employee, Employee List, and Personal Details pages.  
- **Validation Logic / Conditions:**
  - Access to:
    - `/web/index.php/dashboard/index`
    - `/web/index.php/pim/viewPimModule`
    - `/web/index.php/pim/viewEmployeeList`
    - `/web/index.php/pim/addEmployee`
    - `/web/index.php/pim/viewPersonalDetails/*`
  - is permitted only if:
    - A valid login has been completed via `/web/index.php/auth/login`, and  
    - A valid authenticated session exists for the user.
  - If the user is not authenticated:
    - Any attempt to access the above pages must be redirected to `/web/index.php/auth/login`.  
- **Impact on User Experience:**
  - Users must log in before performing HR provisioning or search activities.
  - Unauthorized users cannot view or manipulate employee data.
  - Clear separation between public (login) and protected (PIM) areas.

---

### 2. Login Credentials Validation

**Rule 2 – Username Input Validation**  
- **Rule ID:** BR-AUTH-002  
- **Description:** The username field on the login page must be validated before authentication is attempted.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/auth/login`  
  - Field: `username` (text)
  - Conditions:
    - Must not be empty when the user clicks the “Connexion” (Login) button.
    - Must conform to allowed username format (e.g., alphanumeric and permitted symbols, as defined by system policy).
  - If invalid:
    - Authentication is not attempted.
    - An actionable error message is displayed (e.g., “Username is required” or “Invalid username format”).  
- **Impact on User Experience:**
  - Prevents unnecessary authentication attempts with missing or malformed usernames.
  - Guides the user to correct input before proceeding.

**Rule 3 – Password Input Validation**  
- **Rule ID:** BR-AUTH-003  
- **Description:** The password field on the login page must be validated before authentication is attempted.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/auth/login`  
  - Field: `password` (password)
  - Conditions:
    - Must not be empty when the user clicks “Connexion”.
    - Must meet minimum password policy (e.g., length, complexity) as defined by system security standards.
  - If invalid:
    - Authentication is not attempted.
    - An actionable error message is displayed (e.g., “Password is required” or “Password does not meet complexity requirements”).  
- **Impact on User Experience:**
  - Ensures users provide a valid password before login.
  - Reduces failed login attempts due to missing or weak passwords.

**Rule 4 – Authentication Outcome Handling**  
- **Rule ID:** BR-AUTH-004  
- **Description:** The system must clearly handle successful and failed authentication attempts.  
- **Validation Logic / Conditions:**
  - On “Connexion” submit:
    - If credentials are valid:
      - User is redirected to `/web/index.php/dashboard/index`.
      - Authenticated session is established.
    - If credentials are invalid:
      - User remains on `/web/index.php/auth/login`.
      - An actionable error message is displayed (e.g., “Invalid username or password”).  
- **Impact on User Experience:**
  - Provides immediate feedback on login success or failure.
  - Prevents access to protected features when credentials are incorrect.

---

### 3. Session Validity & Logout

**Rule 5 – Session Continuity Across Scenario**  
- **Rule ID:** BR-SESSION-001  
- **Description:** The user’s session must remain valid and authenticated throughout the entire scenario until logout.  
- **Validation Logic / Conditions:**
  - After successful login:
    - Session must remain active while navigating:
      - Dashboard → PIM → Employee List → Add Employee → Personal Details → Employee List → Logout.
    - No session timeout or invalidation should occur during normal flow.
  - If session becomes invalid (e.g., timeout):
    - Any subsequent navigation to protected pages must redirect to `/web/index.php/auth/login`.  
- **Impact on User Experience:**
  - Ensures uninterrupted workflow for adding and verifying employees.
  - Prevents partial operations due to unexpected session expiry.

**Rule 6 – Logout Behavior**  
- **Rule ID:** BR-SESSION-002  
- **Description:** When the user selects “Déconnexion” (Logout), the session must be terminated and the user returned to the login page.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/viewEmployeeList`  
  - Control: “Déconnexion” link → `/web/index.php/auth/logout`
  - Conditions:
    - On logout:
      - Current authenticated session is invalidated.
      - User is redirected to `/web/index.php/auth/login`.
      - Subsequent access to protected pages requires re-authentication.  
- **Impact on User Experience:**
  - Provides a clear end to the session.
  - Protects employee data by preventing continued access after logout.

---

## 2. PIM Navigation & Access Control

### 4. Access to PIM Module and Employee List

**Rule 7 – PIM Module Access Restriction**  
- **Rule ID:** BR-PIM-001  
- **Description:** Only authenticated users may access the PIM module and its sub-pages.  
- **Validation Logic / Conditions:**
  - Navigation from `/web/index.php/dashboard/index` to:
    - `/web/index.php/pim/viewPimModule`
    - `/web/index.php/pim/viewEmployeeList`
  - is allowed only if:
    - User is authenticated (per BR-AUTH-001).
  - If not authenticated:
    - Redirect to `/web/index.php/auth/login`.  
- **Impact on User Experience:**
  - Ensures that employee data is accessible only to authorized users.
  - Maintains security and privacy of HR information.

**Rule 8 – Add Employee Page Access**  
- **Rule ID:** BR-PIM-002  
- **Description:** Access to the Add Employee page is restricted to authenticated users with appropriate administrative privileges.  
- **Validation Logic / Conditions:**
  - From `/web/index.php/pim/viewEmployeeList`, clicking “Add” navigates to `/web/index.php/pim/addEmployee`.
  - Conditions:
    - User must be authenticated.
    - User must have permission to add employees (administrative role).
  - If permissions are insufficient:
    - Access is denied and an actionable message is displayed (e.g., “You do not have permission to add employees”).  
- **Impact on User Experience:**
  - Only authorized administrators can create new employee records.
  - Prevents unauthorized modifications to HR data.

---

## 3. Add Employee – Input Validation & Persistence

### 5. Employee Name Fields Validation

**Rule 9 – First Name Required**  
- **Rule ID:** BR-EMP-001  
- **Description:** First Name is a mandatory field when adding a new employee.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/addEmployee`  
  - Field: `firstname` (currency-type input as observed, treated as text for business rule)
  - Conditions:
    - Must not be empty when “Save” is clicked.
    - Must contain valid characters per name policy (e.g., alphabetic plus allowed punctuation).
  - If invalid or empty:
    - Employee record is not saved.
    - An actionable error message is displayed (e.g., “First Name is required”).  
- **Impact on User Experience:**
  - Ensures that every employee record has a first name.
  - Prevents incomplete or unusable employee entries.

**Rule 10 – Last Name Required**  
- **Rule ID:** BR-EMP-002  
- **Description:** Last Name is a mandatory field when adding a new employee.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/addEmployee`  
  - Field: `lastname` (text)
  - Conditions:
    - Must not be empty when “Save” is clicked.
    - Must conform to allowed name characters.
  - If invalid or empty:
    - Employee record is not saved.
    - An actionable error message is displayed (e.g., “Last Name is required”).  
- **Impact on User Experience:**
  - Guarantees that employee records can be uniquely identified by surname.
  - Reduces ambiguity in search and reporting.

**Rule 11 – Middle Name Optional but Validated**  
- **Rule ID:** BR-EMP-003  
- **Description:** Middle Name is optional but must be validated if provided.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/addEmployee`  
  - Field: `middlename` (text)
  - Conditions:
    - May be left empty.
    - If provided, must conform to allowed name characters.
  - If invalid:
    - Employee record is not saved.
    - An actionable error message is displayed (e.g., “Middle Name contains invalid characters”).  
- **Impact on User Experience:**
  - Allows flexibility for employees without middle names.
  - Maintains data quality for optional fields.

---

### 6. Save Action & Employee Record Creation

**Rule 12 – Input Validation Before Save**  
- **Rule ID:** BR-EMP-004  
- **Description:** All relevant inputs on the Add Employee page must be validated before the employee record is persisted.  
- **Validation Logic / Conditions:**
  - On “Save” submit from `/web/index.php/pim/addEmployee`:
    - Validate:
      - First Name (BR-EMP-001)
      - Last Name (BR-EMP-002)
      - Middle Name (BR-EMP-003)
    - If any validation fails:
      - Do not create or update the employee record.
      - Display actionable error messages near the affected fields and/or at the top of the form.
    - If all validations pass:
      - Create a new employee record.
      - Assign a unique employee number (e.g., `empNumber/275` as observed).
      - Redirect to `/web/index.php/pim/viewPersonalDetails/empNumber/{newEmpNumber}`.  
- **Impact on User Experience:**
  - Prevents saving incomplete or invalid employee data.
  - Provides clear feedback on what needs correction.
  - Confirms successful creation by redirecting to the new employee’s Personal Details page.

**Rule 13 – Post-Save Navigation to Personal Details**  
- **Rule ID:** BR-EMP-005  
- **Description:** After successfully adding an employee, the user must be taken to the Personal Details page for that employee.  
- **Validation Logic / Conditions:**
  - On successful “Save”:
    - System navigates to `/web/index.php/pim/viewPersonalDetails/empNumber/{newEmpNumber}`.
    - The page displays the newly created employee’s name fields (First, Middle, Last) and additional personal details fields (e.g., date of birth, gender radio buttons).  
- **Impact on User Experience:**
  - Provides immediate confirmation that the employee has been created.
  - Allows the administrator to review or update additional personal details right after creation.

---

## 4. Employee List Search & Verification

### 7. Employee List Search Input Validation

**Rule 14 – Employee Name Search Input Validation**  
- **Rule ID:** BR-SEARCH-001  
- **Description:** The employee name search input on the Employee List page must be validated before executing the search.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/viewEmployeeList`  
  - Field: `type_for_hints` / Employee Name search (text)
  - Conditions:
    - Input may be empty to show default list (subject to system behavior).
    - If provided, must conform to allowed characters (e.g., letters, spaces, basic punctuation).
    - Must not contain prohibited characters or patterns (e.g., script tags).
  - If invalid:
    - Search is not executed.
    - An actionable error message is displayed (e.g., “Search text contains invalid characters”).  
- **Impact on User Experience:**
  - Ensures safe and meaningful search queries.
  - Prevents errors or security issues due to malformed input.

---

### 8. Search Execution & Result Verification

**Rule 15 – Search Execution on Submit**  
- **Rule ID:** BR-SEARCH-002  
- **Description:** Clicking the “Rechercher” (Search) button must trigger a search based on the provided employee name.  
- **Validation Logic / Conditions:**
  - On “Rechercher” submit from `/web/index.php/pim/viewEmployeeList`:
    - If search input passes validation (BR-SEARCH-001):
      - Execute search against employee records using the entered name (e.g., “Sarah Conor”).
      - Display matching results in the Employee List grid.
    - If no matches are found:
      - Display an empty result set with an appropriate message (e.g., “No employees found”).  
- **Impact on User Experience:**
  - Allows administrators to quickly locate newly created employees.
  - Provides clear feedback whether the employee exists in the directory.

**Rule 16 – Verification of Newly Added Employee in List**  
- **Rule ID:** BR-SEARCH-003  
- **Description:** The newly added employee must be discoverable via the Employee List search immediately after creation.  
- **Validation Logic / Conditions:**
  - After adding an employee (e.g., “Sarah Jane Conor”) and navigating back to `/web/index.php/pim/viewEmployeeList`:
    - Enter the employee’s name (e.g., “Sarah Conor”) in the search input.
    - Click “Rechercher”.
    - Conditions:
      - The newly created employee record must appear in the search results if the search criteria match the stored name.
      - Displayed data must be consistent with the saved record (e.g., correct first and last name).  
- **Impact on User Experience:**
  - Confirms that the add operation was successful and persisted.
  - Provides confidence in the reliability of the PIM search functionality.

---

## 5. Personal Details Page – Data Consistency

### 9. Display of Employee Name Fields

**Rule 17 – Consistent Display of Name Fields in Personal Details**  
- **Rule ID:** BR-PERSONAL-001  
- **Description:** The Personal Details page must display the employee’s name fields exactly as stored during the Add Employee operation.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/viewPersonalDetails/empNumber/{empNumber}`  
  - Fields: `firstname`, `middlename`, `lastname`
  - Conditions:
    - Values displayed must match the saved record from `/web/index.php/pim/addEmployee`.
    - Any subsequent updates to these fields must be validated similarly to BR-EMP-001–003.  
- **Impact on User Experience:**
  - Ensures data consistency between creation and viewing.
  - Allows administrators to verify that the correct employee was created.

**Rule 18 – Additional Personal Details Fields Validation (View Context)**  
- **Rule ID:** BR-PERSONAL-002  
- **Description:** Additional personal details fields (e.g., date of birth, gender) must be presented in a valid format when viewed.  
- **Validation Logic / Conditions:**
  - Page: `/web/index.php/pim/viewPersonalDetails/empNumber/{empNumber}`  
  - Fields:
    - `yyyy_mm_dd` (text – date)
    - `male` (radio)
    - `female` (radio)
  - Conditions:
    - Date field must display a valid date format (e.g., YYYY-MM-DD).
    - Gender radio buttons must reflect the stored value (male or female).
  - If data is invalid:
    - Display a clear indication that the data needs correction (e.g., “Invalid date format”).  
- **Impact on User Experience:**
  - Provides a clear and accurate view of personal details.
  - Facilitates quick identification of data issues for correction.

---

## 6. Error Messaging & Logging

### 10. Actionable Error Messages

**Rule 19 – Actionable Error Messages for Invalid Inputs**  
- **Rule ID:** BR-UX-001  
- **Description:** All invalid inputs in the scenario must trigger clear, actionable error messages.  
- **Validation Logic / Conditions:**
  - Applies to:
    - Login page inputs (username, password).
    - Add Employee inputs (first name, middle name, last name).
    - Employee List search input.
  - Conditions:
    - When validation fails:
      - Error messages must:
        - Indicate which field is invalid.
        - Explain why it is invalid.
        - Suggest how to correct it (e.g., “Enter at least one character”, “Remove special characters”).  
- **Impact on User Experience:**
  - Reduces confusion and speeds up correction of errors.
  - Improves usability and data quality.

---

### 11. Logging of Significant Actions

**Rule 20 – Logging of Authentication Events**  
- **Rule ID:** BR-LOG-001  
- **Description:** Successful and failed login attempts must be logged with actor and timestamp.  
- **Validation Logic / Conditions:**
  - On login attempt at `/web/index.php/auth/login`:
    - Log entries must include:
      - Actor identifier (e.g., username).
      - Timestamp of the attempt.
      - Outcome (success or failure).
  - Logs must be retained according to security and audit policies.  
- **Impact on User Experience:**
  - No direct UI impact; however, supports security audits and incident investigations.
  - Indirectly improves trust in system security.

**Rule 21 – Logging of Employee Creation**  
- **Rule ID:** BR-LOG-002  
- **Description:** Creation of a new employee record must be logged with actor and timestamp.  
- **Validation Logic / Conditions:**
  - On successful “Save” at `/web/index.php/pim/addEmployee`:
    - Log entries must include:
      - Actor (administrative user who performed the action).
      - Timestamp of creation.
      - Key employee identifiers (e.g., employee number, name).  
- **Impact on User Experience:**
  - No direct UI impact; supports auditability of HR changes.
  - Enables traceability of who created which employee and when.

**Rule 22 – Logging of Employee Search Actions**  
- **Rule ID:** BR-LOG-003  
- **Description:** Employee search actions in the Employee List must be logged for audit and usage analysis.  
- **Validation Logic / Conditions:**
  - On “Rechercher” submit at `/web/index.php/pim/viewEmployeeList`:
    - Log entries must include:
      - Actor (user performing the search).
      - Timestamp.
      - Search criteria (e.g., “Sarah Conor”).  
- **Impact on User Experience:**
  - No direct UI impact.
  - Supports monitoring of system usage and potential misuse.

**Rule 23 – Logging of Logout Events**  
- **Rule ID:** BR-LOG-004  
- **Description:** User logout actions must be logged with actor and timestamp.  
- **Validation Logic / Conditions:**
  - On “Déconnexion” at `/web/index.php/pim/viewEmployeeList`:
    - Log entries must include:
      - Actor (user logging out).
      - Timestamp.
      - Session identifier (if applicable).  
- **Impact on User Experience:**
  - No direct UI impact.
  - Supports session tracking and security audits.

---

## 7. Scenario-Level Consistency Rules

### 12. End-to-End Flow Integrity

**Rule 24 – Consistent Navigation Across Scenario**  
- **Rule ID:** BR-FLOW-001  
- **Description:** The system must support the complete end-to-end flow without broken links or inconsistent navigation.  
- **Validation Logic / Conditions:**
  - Flow:
    1. Login → `/web/index.php/auth/login`
    2. Dashboard → `/web/index.php/dashboard/index`
    3. PIM → `/web/index.php/pim/viewPimModule`
    4. Employee List → `/web/index.php/pim/viewEmployeeList`
    5. Add Employee → `/web/index.php/pim/addEmployee`
    6. Personal Details → `/web/index.php/pim/viewPersonalDetails/empNumber/{newEmpNumber}`
    7. Employee List (return) → `/web/index.php/pim/viewEmployeeList`
    8. Logout → `/web/index.php/auth/logout`
  - Conditions:
    - Each navigation step must be reachable via visible controls (links/buttons).
    - No step should result in an error page or unauthorized access message when the user is properly authenticated and authorized.  
- **Impact on User Experience:**
  - Provides a smooth, predictable workflow for HR provisioning and verification.
  - Minimizes user frustration due to navigation issues.

**Rule 25 – Data Consistency Between Add and Search**  
- **Rule ID:** BR-FLOW-002  
- **Description:** Employee data entered during the Add Employee step must be immediately available and consistent in the Employee List search.  
- **Validation Logic / Conditions:**
  - After successful creation of an employee:
    - The employee record must be committed to the underlying data store.
    - Search results must reflect the new record without delay.
    - Name fields in search results must match those entered on the Add Employee page and displayed on the Personal Details page.  
- **Impact on User Experience:**
  - Reinforces trust that actions taken (adding employees) are effective and persistent.
  - Enables immediate verification of newly added employees.

---

## 8. Summary

This business rules document defines the required behavior for the scenario in which an administrative user:

1. Authenticates into OrangeHRM.  
2. Navigates to the PIM module and Employee List.  
3. Adds a new employee via the Add Employee page.  
4. Confirms the employee’s creation via the Personal Details page.  
5. Searches for and verifies the employee in the Employee List.  
6. Logs out, terminating the session.

The rules focus on:

- **Authentication & Session Management** (BR-AUTH, BR-SESSION)  
- **PIM Access & Add Employee Validation** (BR-PIM, BR-EMP, BR-PERSONAL)  
- **Search & Verification** (BR-SEARCH)  
- **Error Messaging & Logging** (BR-UX, BR-LOG)  
- **End-to-End Flow Integrity** (BR-FLOW)

These rules are intended to guide both business stakeholders and technical teams in ensuring secure, reliable, and user-friendly HR employee provisioning and search within the defined scenario.