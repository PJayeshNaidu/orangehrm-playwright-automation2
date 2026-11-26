Loan Request and Approval Scenario
Test Scenario
   As a EndUser I want to submits a loan request so that initiate the loan approval process … having permissions EndUser permissions
   - The EndUser is logged in— [LoginPage | click | ctrl_Login]
      - User is redirected to the DashboardPage
   - The EndUser fills out the loan request form— [LoanApplicationPage | fill | txt_Amount | data: amount_case1]
      - Loan amount input accepts the value
   - The EndUser submits the loan request— [LoanApplicationPage | click | ctrl_ApplyForLoan]
      - Loan request is successfully submitted
      - Confirmation message is displayed
Test Scenario
   As a Approver I want to reviews and approves a loan request so that finalize the loan approval … having permissions Approver permissions
   - The Approver is logged in— [LoginPage | click | ctrl_Login]
      - User is redirected to the StaffDashboardPage
   - The Approver views the pending loan requests— [StaffDashboardPage | expect_visible | ctrl_Approve]
      - List of pending loan requests is visible
   - The Approver clicks on a loan request to review— [StaffDashboardPage | click | ctrl_Approve]
      - Details of the selected loan request are displayed
   - The Approver approves the loan request— [StaffDashboardPage | click | ctrl_Approve]
      - Loan request is marked as approved
      - Approval action records the actor and timestamp
Test Scenario
   As a Admin I want to manages user roles and permissions so that ensure proper access control … having permissions Admin permissions
   - The Admin is logged in— [LoginPage | click | ctrl_Login]
      - User is redirected to the Admin Dashboard
   - The Admin configures role-based access— [StaffDashboardPage | expect_visible | ctrl_Approve]
      - Options to manage user roles and permissions are visible
   - The Admin saves the changes to user permissions— [StaffDashboardPage | click | ctrl_Approve]
      - Changes to user permissions are saved successfully
      - An audit log entry is created for the action
Roles (reused across scenarios):
- Admin: Can manage users and permissions, configure role-based access, but cannot perform actions without audit logging.
- Approver: Can review and approve or reject requests, view approval history, but cannot alter requester ownership.
- EndUser: Can sign in and access assigned areas, view relevant information, but cannot access administrative settings.


Examples:
  | amount_case1 |
  |  |
  |  |
  |  |
  |  |
