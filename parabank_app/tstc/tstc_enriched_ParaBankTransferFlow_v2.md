ParaBank Customer Transfer and Logout Journey
@scenario_end_to_end_successful_login_transfer_and_logout
Test Scenario: End-to-end successful login, transfer, and logout
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to logs in, performs a funds transfer, verifies completion, and logs out so that ensures the core transfer flow and session termination work correctly … having permissions Customer authentication, account overview access, transfer funds, logout
   - Navigate to the ParaBank home page.— [ParabankPage | navigate | data: https://parabank.parasoft.com/parabank/index.htm]
      - Browser loads the ParaBank home page URL and HTTP response is successful.
      - Customer Login panel with username and password fields and Log In button is visible and enabled.
   - Enter a valid username in the Username field in the Customer Login panel.— [ParabankPage | fill | ParabankPage_txt_Username | data: username]
      - Username textbox is visible, enabled, and focused or focusable.
      - Entered username value is present in the field and matches the provided test data key 'username'.
   - Enter a valid password in the Password field in the Customer Login panel.— [ParabankPage | fill | ParabankPage_txt_Password | data: password]
      - Password textbox is visible and enabled, with input masked as password characters.
      - Entered password value is stored in the field and matches the provided test data key 'password'.
   - Click the Log In button to submit the login form.— [ParabankPage | click | ParabankPage_btn_LogIn]
      - Log In button is visible and enabled at the time of click.
      - After click, a login request is sent and the page begins navigation away from the login form (e.g., URL change or loading indicator).
   - Verify the user is redirected to the Accounts Overview page after successful login.— [ParabankOverviewHtmPage | expect_visible | data: /parabank/overview.htm]
      - Current browser URL ends with '/parabank/overview.htm'.
      - Accounts Overview content is displayed (e.g., heading and account summary table) and no login form is visible.
   - Click the Transfer Funds navigation link on the Accounts Overview page.— [ParabankPage | click | ParabankPage_lnk_TransferFunds]
      - Transfer Funds navigation link is visible and enabled in the navigation panel.
      - After click, navigation is initiated toward the Transfer Funds page (URL change toward 'transfer.htm').
   - Verify the Transfer Funds page is displayed.— [ParabankTransferHtmPage | expect_visible | data: /parabank/transfer.htm]
      - Current browser URL ends with '/parabank/transfer.htm'.
      - Transfer form is visible, including an amount input field and a Transfer button.
   - Enter a valid transfer amount in the Amount field on the Transfer Funds page.— [ParabankPage | fill | ParabankPage_txt_Input | data: input]
      - Amount input field is visible, enabled, and accepts numeric input only.
      - Entered amount value is present in the field and matches the provided test data key 'input'.
   - Click the Transfer button to submit the transfer form.— [ParabankPage | click | ParabankPage_btn_Transfer]
      - Transfer button is visible and enabled at the time of click.
      - After click, a transfer request is sent and the page processes the request (e.g., loading or content update) rather than remaining idle.
   - Verify a transfer completion confirmation message is displayed indicating a successful transfer.— [ParabankTransferHtmPage | expect_visible | data: msg_transfer_complete]
      - A success confirmation message for transfer completion is visible on the Transfer Funds page.
      - No transfer error message or validation error is displayed for the submitted transfer.
   - Click the Log Out link in the left navigation panel.— [ParabankPage | click | ParabankPage_lnk_LogOut]
      - Log Out link is visible and enabled in the navigation panel.
      - After click, a logout request is processed and navigation away from the protected page is initiated.
   - Verify the user is redirected back to the ParaBank home page after logout.— [ParabankPage | expect_visible | data: /parabank/index.htm]
      - Current browser URL ends with '/parabank/index.htm' after logout completes.
      - Customer Login panel is visible and no authenticated account overview or transfer content is displayed.
@scenario_failed_login_with_invalid_credentials_shows_error_and_stays_on_login_page
Test Scenario: Failed login with invalid credentials shows error and stays on login page
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to attempts to log in with invalid credentials so that ensures invalid authentication attempts do not grant access to account pages … having permissions Public access to login form only; no account access
   - Navigate to the ParaBank home page as an unauthenticated visitor.— [ParabankPage | navigate | data: https://parabank.parasoft.com/parabank/index.htm]
      - Browser loads the ParaBank home page URL successfully.
      - Customer Login panel with username and password fields and Log In button is visible.
   - Enter an invalid username in the Username field.— [ParabankPage | fill | ParabankPage_txt_Username | data: username]
      - Username textbox is visible and enabled.
      - Field value equals the string 'invalid_username'.
   - Enter an invalid password in the Password field.— [ParabankPage | fill | ParabankPage_txt_Password | data: password]
      - Password textbox is visible and enabled, with input masked.
      - Field value equals the string 'invalid_password'.
   - Click the Log In button with invalid credentials.— [ParabankPage | click | ParabankPage_btn_LogIn]
      - Log In button is visible and enabled at the time of click.
      - After click, the application processes the login attempt but does not navigate to '/parabank/overview.htm'.
   - Verify a login error message is displayed and the visitor remains on the login page.— [ParabankPage | expect_visible | data: msg_login_error]
      - An authentication error message is visible on the login page.
      - Current URL remains '/parabank/index.htm' and no Accounts Overview content is displayed.
@scenario_unauthenticated_visitor_cannot_access_accounts_overview_or_transfer_funds_pages_directly
Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds pages directly
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to tries to open protected pages without logging in so that verifies that protected resources require authentication … having permissions No authenticated permissions; access limited to public pages
   - Directly navigate to the Accounts Overview URL without logging in.— [ParabankOverviewHtmPage | navigate | data: https://parabank.parasoft.com/parabank/overview.htm]
      - Browser attempts to load '/parabank/overview.htm' while no authenticated session exists.
      - Access to account details is blocked, and either a login page or an unauthorized access indication is shown instead of account balances.
   - Directly navigate to the Transfer Funds URL without logging in.— [ParabankTransferHtmPage | navigate | data: https://parabank.parasoft.com/parabank/transfer.htm]
      - Browser attempts to load '/parabank/transfer.htm' while no authenticated session exists.
      - Transfer form is not displayed; instead, the user is redirected to or presented with a login or authentication prompt.
   - Verify the visitor is required to authenticate before accessing transfer functionality.— [ParabankPage | expect_visible | data: /parabank/index.htm]
      - Application shows the login page at '/parabank/index.htm' or equivalent authentication prompt after direct access attempts.
      - No funds transfer operation can be initiated and no account overview data is visible while unauthenticated.
@scenario_transfer_failure_keeps_user_on_transfer_funds_page_with_error
Test Scenario: Transfer failure keeps user on Transfer Funds page with error
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to attempts a transfer that fails validation or processing so that ensures failed transfers do not show success and remain on the transfer page … having permissions Authenticated access to Transfer Funds page
   - Ensure the authenticated user is on the Transfer Funds page.— [ParabankTransferHtmPage | expect_visible | data: /parabank/transfer.htm]
      - Current URL is '/parabank/transfer.htm'.
      - Transfer form is visible, including amount input and Transfer button, indicating the page is ready for input.
   - Enter an invalid amount in the Amount field that will cause the transfer to fail.— [ParabankPage | fill | ParabankPage_txt_Input | data: invalid_amount]
      - Amount input field is visible and enabled.
      - Field value equals the string 'invalid_amount' (or other invalid format) and is accepted into the control.
   - Click the Transfer button to submit the invalid transfer request.— [ParabankPage | click | ParabankPage_btn_Transfer]
      - Transfer button is visible and enabled at the time of click.
      - After click, the application processes the invalid request but does not navigate away from '/parabank/transfer.htm'.
   - Verify a transfer error message is displayed and the user remains on the Transfer Funds page.— [ParabankTransferHtmPage | expect_visible | data: msg_transfer_error]
      - An error message indicating transfer failure is visible on the Transfer Funds page.
      - No transfer success confirmation message is displayed and the current URL remains '/parabank/transfer.htm'.
@scenario_post_logout_access_to_protected_pages_requires_re_authentication
Test Scenario: Post-logout access to protected pages requires re-authentication
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to logs out and then attempts to access protected pages so that ensures session termination prevents further access without login … having permissions Session termination and subsequent unauthenticated access only
   - Verify the user is on the ParaBank home page immediately after logout.— [ParabankPage | expect_visible | data: /parabank/index.htm]
      - Current URL is '/parabank/index.htm' following logout.
      - Customer Login panel is visible and no authenticated account information or transfer content is displayed.
   - Directly navigate to the Accounts Overview URL after logout.— [ParabankOverviewHtmPage | navigate | data: https://parabank.parasoft.com/parabank/overview.htm]
      - Browser attempts to load '/parabank/overview.htm' after the session has been terminated.
      - Account balances or overview content are not shown; instead, the user is redirected to or presented with a login page or authentication prompt.
   - Directly navigate to the Transfer Funds URL after logout.— [ParabankTransferHtmPage | navigate | data: https://parabank.parasoft.com/parabank/transfer.htm]
      - Browser attempts to load '/parabank/transfer.htm' after the session has been terminated.
      - Transfer form is not displayed; instead, the user is redirected to or presented with a login page or authentication prompt.
   - Verify the user is prompted to log in again before accessing any protected content.— [ParabankPage | expect_visible | data: /parabank/index.htm]
      - For both direct access attempts, the application shows the login page at '/parabank/index.htm' or equivalent authentication prompt.
      - No account overview or transfer actions are available until valid credentials are provided and a new authenticated session is established.
Roles (reused across scenarios):
- PARABANK_AUTHENTICATED_CUSTOMER: A logged-in ParaBank customer who can view accounts, perform transfers, and log out, but cannot access administrative functions.
- PARABANK_UNAUTHENTICATED_VISITOR: A visitor who has not logged in and can only see the home page and login form, without access to account or transfer pages.