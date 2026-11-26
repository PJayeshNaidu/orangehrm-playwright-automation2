Transfer Funds
Test Scenario
   As a EndUser I want to transfer funds so that Funds are successfully transferred to the recipient … having permissions EndUser
   - User is logged in— [LoginPage | click | ctrl_Login]
      - User is redirected to the DashboardPage after successful login
   - User initiates a fund transfer— [DashboardPage | click | lnk_Transfer]
      - Transfer Funds Page is displayed
   - User enters valid transfer details— [TransferPage | fill | txt_ReceiverId | data: data: invalid_receiver_id]
      - Input fields accept valid data without errors
   - User enters valid transfer amount— [TransferPage | fill | txt_Amount | data: data: amount_case1]
      - Input fields accept valid data without errors
   - User confirms the transfer— [TransferPage | click | lnk_Transfer]
      - A success message is displayed confirming the transfer
   - Funds are deducted from the user's account— [TransactionsPage | expect_visible | lnk_Transactions]
      - User's account balance reflects the deducted amount
   - User logs out— [TransactionsPage | click | ctrl_Logout]
      - User is redirected to the LoginPage after logout
Test Scenario
   As a EndUser I want to attempt to transfer funds with invalid input so that User receives an error message for invalid input … having permissions EndUser
   - User is logged in— [LoginPage | click | ctrl_Login]
      - User is redirected to the DashboardPage after successful login
   - User initiates a fund transfer— [DashboardPage | click | lnk_Transfer]
      - Transfer Funds Page is displayed
   - User enters invalid transfer details— [TransferPage | fill | txt_ReceiverId | data: data: invalid_receiver_id]
      - Input fields show an error message for invalid data
   - User attempts to confirm the transfer— [TransferPage | click | lnk_Transfer]
      - The transfer is not processed and an actionable error message is displayed
   - User logs out— [TransactionsPage | click | ctrl_Logout]
      - User is redirected to the LoginPage after logout
Roles (reused across scenarios):
- Admin: Can manage users and permissions, configure role-based access, but cannot perform actions without audit logging.
- Approver: Can review and approve or reject requests, view approval history, but cannot alter requester ownership.
- EndUser: Can sign in and access assigned areas, view relevant information, but cannot access administrative settings.


Examples:
  | invalid_receiver_id | amount_case1 |
  |  |  |
  |  |  |
