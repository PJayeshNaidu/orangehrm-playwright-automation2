ParaBank Customer Transfer and Logout Journey
@scenario_end_to_end_successful_login_transfer_and_logout
Test Scenario: End-to-end successful login, transfer, and logout
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Authenticate, perform a funds transfer, verify confirmation, and securely log out so that Customer successfully completes a transfer and terminates the session, returning to the home page … having permissions Requires authenticated customer access to Accounts Overview and Transfer Funds; logout revokes access to authenticated-only navigation
   - Customer navigates to the ParaBank home page at https://parabank.parasoft.com/parabank/index.htm— [ParabankPage | navigate | data: https://parabank.parasoft.com/parabank/index.htm]
      - ParabankPage is loaded successfully with HTTP 200 response
      - Customer Login panel containing username and password inputs is visible and enabled on ParabankPage
   - Customer verifies no authenticated session indicators are present on the home page— [ParabankPage | expect_visible]
      - Authenticated-only navigation links such as Accounts Overview and Transfer Funds are not visible or are disabled on ParabankPage
      - No account balances or user-specific overview content is displayed on ParabankPage
   - Customer enters username in the Username field of the Customer Login panel— [ParabankPage | fill | ParabankPage_txt_Username | data: username]
      - ParabankPage_txt_Username is visible, enabled, and accepts text input
      - The value of ParabankPage_txt_Username equals the test data value for key 'username' (e.g., 'john')
   - Customer enters password in the Password field of the Customer Login panel— [ParabankPage | fill | ParabankPage_txt_Password | data: password]
      - ParabankPage_txt_Password is visible, enabled, and masks entered characters
      - The value of ParabankPage_txt_Password equals the test data value for key 'password' (e.g., 'demo')
   - Customer clicks the Log In button to submit the login form— [ParabankPage | click | ParabankPage_btn_LogIn]
      - ParabankPage_btn_LogIn is visible, enabled, and responds to click without client-side validation errors
      - Clicking ParabankPage_btn_LogIn triggers a navigation away from ParabankPage toward an authenticated page
   - Customer is redirected to the Accounts Overview page after successful authentication— [ParabankOverviewHtmPage | expect_visible]
      - Browser current URL path matches '/parabank/overview.htm' for ParabankOverviewHtmPage
      - Account list and balances content are visible, confirming an authenticated session on ParabankOverviewHtmPage
   - Customer clicks the Transfer Funds navigation link on the Accounts Overview page— [ParabankPage | click | ParabankPage_lnk_TransferFunds]
      - ParabankPage_lnk_TransferFunds is visible and enabled in the navigation panel for an authenticated customer
      - Clicking ParabankPage_lnk_TransferFunds initiates navigation to the Transfer Funds page with URL path '/parabank/transfer.htm'
   - Transfer Funds page is displayed to the authenticated customer— [ParabankTransferHtmPage | expect_visible]
      - Browser current URL path matches '/parabank/transfer.htm' for ParabankTransferHtmPage
      - Transfer form including amount input field is visible and enabled on ParabankTransferHtmPage
   - Customer enters a valid amount in the Amount field on the Transfer Funds page— [ParabankPage | fill | ParabankPage_txt_Input | data: input]
      - ParabankPage_txt_Input is visible, enabled, and accepts numeric input only
      - The value of ParabankPage_txt_Input equals the test data value for key 'input' (e.g., 250) and is greater than zero
   - Customer clicks the Transfer button to submit the transfer form— [ParabankPage | click | ParabankPage_btn_Transfer]
      - ParabankPage_btn_Transfer is visible, enabled, and responds to click without client-side validation errors
      - Submitting the transfer form with the entered amount triggers transfer processing and does not display client-side error indicators
   - Customer sees the Transfer Complete confirmation message indicating a successful transfer— [ParabankTransferHtmPage | assert_text]
      - A transfer success confirmation element is visible on ParabankTransferHtmPage indicating completion (e.g., msg_TransferComplete)
      - No transfer error message element (e.g., err_TransferFailed) is visible on ParabankTransferHtmPage after submission
   - Customer clicks the Log Out link in the left navigation panel— [ParabankPage | click | ParabankPage_lnk_LogOut]
      - ParabankPage_lnk_LogOut is visible and enabled in the navigation panel for an authenticated customer
      - Clicking ParabankPage_lnk_LogOut sends a request to '/parabank/logout.htm' and initiates logout flow
   - Customer is redirected back to the ParaBank home page indicating the session is terminated— [ParabankPage | expect_visible]
      - Browser current URL path after logout matches '/parabank/index.htm' for ParabankPage
      - Authenticated-only navigation options such as Transfer Funds are no longer visible or are disabled, and the Customer Login panel is visible
@scenario_login_failure_with_invalid_credentials_shows_error_and_prevents_access
Test Scenario: Login failure with invalid credentials shows error and prevents access
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to Attempt to log in with invalid credentials so that Visitor sees a login error and remains unauthenticated without access to Accounts Overview … having permissions Unauthenticated visitor has access only to the home page and login form; access to Accounts Overview requires successful authentication
   - Visitor navigates to the ParaBank home page at https://parabank.parasoft.com/parabank/index.htm— [ParabankPage | navigate | data: https://parabank.parasoft.com/parabank/index.htm]
      - ParabankPage loads successfully with HTTP 200 response
      - Customer Login panel with username and password inputs is visible and enabled on ParabankPage
   - Visitor enters an invalid username in the Username field of the Customer Login panel— [ParabankPage | fill | ParabankPage_txt_Username | data: username]
      - ParabankPage_txt_Username is visible and enabled for input
      - The value of ParabankPage_txt_Username equals 'invalid_username' and differs from any known valid username test data
   - Visitor enters an invalid password in the Password field of the Customer Login panel— [ParabankPage | fill | ParabankPage_txt_Password | data: password]
      - ParabankPage_txt_Password is visible and enabled for input
      - The value of ParabankPage_txt_Password equals 'invalid_password' and differs from any known valid password test data
   - Visitor clicks the Log In button to submit the login form with invalid credentials— [ParabankPage | click | ParabankPage_btn_LogIn]
      - ParabankPage_btn_LogIn is visible and enabled and responds to click
      - Submitting the login form with invalid credentials does not navigate to '/parabank/overview.htm' and keeps the visitor on ParabankPage
   - A login error message is displayed and the visitor remains on the home page— [ParabankPage | expect_visible]
      - A login error message element (e.g., err_LoginFailed) is visible on ParabankPage after the failed login attempt
      - Browser current URL path remains '/parabank/index.htm' and no Accounts Overview content is accessible
@scenario_transfer_failure_with_invalid_amount_shows_error_and_prevents_completion
Test Scenario: Transfer failure with invalid amount shows error and prevents completion
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Attempt to execute a transfer with an invalid amount after successful login so that Customer sees a transfer error message and the transfer is not completed … having permissions Requires authenticated customer access to Transfer Funds; invalid input must not alter account balances
   - Customer is authenticated and on the Accounts Overview page at /parabank/overview.htm— [ParabankOverviewHtmPage | expect_visible]
      - Browser current URL path is '/parabank/overview.htm' for ParabankOverviewHtmPage
      - Account balances are visible, confirming an authenticated session on ParabankOverviewHtmPage
   - Customer clicks the Transfer Funds navigation link on the Accounts Overview page— [ParabankPage | click | ParabankPage_lnk_TransferFunds]
      - ParabankPage_lnk_TransferFunds is visible and enabled for the authenticated customer
      - Clicking ParabankPage_lnk_TransferFunds initiates navigation to '/parabank/transfer.htm'
   - Transfer Funds page is displayed to the authenticated customer— [ParabankTransferHtmPage | expect_visible]
      - Browser current URL path matches '/parabank/transfer.htm' for ParabankTransferHtmPage
      - Transfer form including amount input field is visible and enabled on ParabankTransferHtmPage
   - Customer enters an invalid amount in the Amount field on the Transfer Funds page— [ParabankPage | fill | ParabankPage_txt_Input | data: invalid_amount]
      - ParabankPage_txt_Input is visible and enabled for input on the transfer form
      - The value of ParabankPage_txt_Input equals 'invalid_amount' and does not meet numeric or business rule validation (e.g., non-numeric or negative)
   - Customer clicks the Transfer button to submit the transfer form with an invalid amount— [ParabankPage | click | ParabankPage_btn_Transfer]
      - ParabankPage_btn_Transfer is visible and enabled and responds to click
      - Submitting the transfer form with invalid amount does not display a success confirmation element (e.g., msg_TransferComplete) and does not navigate away from the error state
   - A transfer error message is displayed and the transfer is not completed— [ParabankTransferHtmPage | expect_visible]
      - A transfer error message element (e.g., err_TransferInvalidAmount) is visible on ParabankTransferHtmPage after submission
      - Displayed account balances remain unchanged and no indication of a completed transfer is present
@scenario_unauthenticated_visitor_cannot_access_accounts_overview_or_transfer_funds
Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to Attempt to access authenticated pages without logging in so that Visitor is prevented from accessing Accounts Overview and Transfer Funds pages … having permissions Unauthenticated visitor must be blocked from Accounts Overview and Transfer Funds; only public home page is accessible
   - Visitor navigates directly to the ParaBank home page at https://parabank.parasoft.com/parabank/index.htm without logging in— [ParabankPage | navigate | data: https://parabank.parasoft.com/parabank/index.htm]
      - ParabankPage loads successfully with HTTP 200 response
      - No authenticated session indicators are present and the Customer Login panel is visible on ParabankPage
   - Visitor attempts to navigate to the Accounts Overview page at /parabank/overview.htm without authentication— [ParabankOverviewHtmPage | navigate | data: /parabank/overview.htm]
      - Direct navigation request to '/parabank/overview.htm' without a valid session does not display account balances
      - Application either redirects back to ParabankPage or shows an access-blocked state, and no authenticated content is visible
   - Visitor attempts to navigate to the Transfer Funds page at /parabank/transfer.htm without authentication— [ParabankTransferHtmPage | navigate | data: /parabank/transfer.htm]
      - Direct navigation request to '/parabank/transfer.htm' without a valid session does not allow execution of a transfer (e.g., transfer form not usable)
      - Transfer success confirmation element (e.g., msg_TransferComplete) cannot be displayed without a valid authenticated transfer flow
@scenario_logout_prevents_further_access_to_authenticated_pages
Test Scenario: Logout prevents further access to authenticated pages
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Log out from an authenticated session and attempt to access protected pages so that Customer session is terminated and access to Accounts Overview and Transfer Funds is blocked … having permissions Authenticated customer can access Transfer Funds before logout; after logout, access to Accounts Overview and Transfer Funds must be blocked
   - Customer is authenticated and currently on the Transfer Funds page at /parabank/transfer.htm— [ParabankTransferHtmPage | expect_visible]
      - Browser current URL path is '/parabank/transfer.htm' for ParabankTransferHtmPage
      - Authenticated navigation options (e.g., Accounts Overview, Transfer Funds, Log Out) are visible, confirming an active session
   - Customer clicks the Log Out link in the left navigation panel— [ParabankPage | click | ParabankPage_lnk_LogOut]
      - ParabankPage_lnk_LogOut is visible and enabled in the navigation panel
      - Clicking ParabankPage_lnk_LogOut sends a request to '/parabank/logout.htm' and initiates logout, leading to session termination
   - Customer is redirected to the ParaBank home page at /parabank/index.htm— [ParabankPage | expect_visible]
      - Browser current URL path after logout matches '/parabank/index.htm' for ParabankPage
      - Customer Login panel is visible and no authenticated session indicators are present
   - Customer attempts to navigate to the Accounts Overview page at /parabank/overview.htm after logout— [ParabankOverviewHtmPage | navigate | data: /parabank/overview.htm]
      - Navigation attempt to '/parabank/overview.htm' after logout does not display account balances or authenticated overview content
      - Application blocks or redirects access due to the terminated session, keeping the user unauthenticated
   - Customer attempts to navigate to the Transfer Funds page at /parabank/transfer.htm after logout— [ParabankTransferHtmPage | navigate | data: /parabank/transfer.htm]
      - Navigation attempt to '/parabank/transfer.htm' after logout does not allow submitting a transfer (e.g., transfer form not usable or page not accessible)
      - Transfer success confirmation element (e.g., msg_TransferComplete) cannot be reached without re-authentication
Roles (reused across scenarios):
- PARABANK_AUTHENTICATED_CUSTOMER: A logged-in ParaBank customer who can authenticate, view accounts, perform transfers, and log out, but cannot access authenticated resources or perform transfers after logout or with invalid input.
- PARABANK_UNAUTHENTICATED_VISITOR: A visitor who can access the ParaBank home page and attempt login but cannot access Accounts Overview or Transfer Funds pages or perform transfers without successful authentication.