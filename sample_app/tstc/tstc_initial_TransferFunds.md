Transfer Funds Scenario

Test Scenario
   As a EndUser I want to transfer funds so that Funds are successfully transferred to the recipient
   - Given the user is logged in
      - User is redirected to the dashboard after successful login
   - When the user initiates a fund transfer
      - Transfer Funds Page is displayed
   - And the user enters valid transfer details
      - Input fields accept valid data without errors
   - And the user confirms the transfer
      - A success message is displayed confirming the transfer
   - Then the funds are deducted from the user's account
      - User's account balance reflects the deducted amount
   - And the user logs out
      - User is redirected to the login page after logout

Test Scenario
   As a EndUser I want to attempt to transfer funds with invalid input so that User receives an error message for invalid input
   - Given the user is logged in
      - User is redirected to the dashboard after successful login
   - When the user initiates a fund transfer
      - Transfer Funds Page is displayed
   - And the user enters invalid transfer details
      - Input fields show an error message for invalid data
   - And the user attempts to confirm the transfer
      - The transfer is not processed and an actionable error message is displayed
   - Then the user logs out
      - User is redirected to the login page after logout
Roles (reused across scenarios):
- Approver: Can review and approve or reject requests, view approval history, but cannot alter requester ownership.
- Admin: Can manage users and permissions, configure role-based access, but cannot perform actions without audit logging.
- EndUser: Can sign in and access assigned areas, view relevant information, but cannot access administrative settings.
