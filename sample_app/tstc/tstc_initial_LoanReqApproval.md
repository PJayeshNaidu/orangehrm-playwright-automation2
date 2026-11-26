Loan Request and Approval Scenario

Test Scenario
   As a EndUser I want to submits a loan request so that to initiate the loan approval process
   - Given the EndUser is logged in
      - The user should be redirected to the Dashboard page after login.
   - When the EndUser fills out the loan request form
      - The loan request form should accept the loan amount input.
   - Then the EndUser submits the loan request
      - The loan request should be successfully submitted.
      - A confirmation message should be displayed.

Test Scenario
   As a Approver I want to reviews and approves a loan request so that to finalize the loan approval
   - Given the Approver is logged in
      - The user should be redirected to the Approval Dashboard after login.
   - When the Approver views the pending loan requests
      - The Approver should see a list of pending loan requests.
   - Then the Approver clicks on a loan request to review
      - The details of the selected loan request should be displayed.
   - When the Approver approves the loan request
      - The loan request should be marked as approved.
      - The approval action should record the actor and timestamp.

Test Scenario
   As a Admin I want to manages user roles and permissions so that to ensure proper access control
   - Given the Admin is logged in
      - The user should be redirected to the Admin Dashboard after login.
   - When the Admin configures role-based access
      - The Admin should see options to manage user roles and permissions.
   - Then the Admin saves the changes to user permissions
      - The changes to user permissions should be saved successfully.
      - An audit log entry should be created for the action.
Roles (reused across scenarios):
- Approver: Can review and approve or reject requests, view approval history, but cannot alter requester ownership.
- Admin: Can manage users and permissions, configure role-based access, but cannot perform actions without audit logging.
- EndUser: Can sign in and access assigned areas, view relevant information, but cannot access administrative settings.
