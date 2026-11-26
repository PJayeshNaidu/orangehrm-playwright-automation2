ParaBank Customer Transfer and Logout Journey

@scenario_end_to_end_successful_login_transfer_logout
Test Scenario: End-to-end successful login, transfer, and logout
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Authenticate, perform a funds transfer, verify confirmation, and securely log out so that Customer successfully completes a transfer and terminates the session, returning to the home page
   - Given the customer navigates to the ParaBank home page at "https://parabank.parasoft.com/parabank/index.htm"
      - The page at "/parabank/index.htm" is loaded and displays the Customer Login panel
      - No authenticated session indicators are present on "/parabank/index.htm"
   - When the customer enters "john" in the Username field of the Customer Login panel
      - The Username input on "/parabank/index.htm" contains the value "john"
   - And the customer enters "demo" in the Password field of the Customer Login panel
      - The Password input on "/parabank/index.htm" contains the value "demo"
   - And the customer clicks the "Log In" button to submit the login form
      - Submitting the login form with "john" and "demo" initiates navigation away from "/parabank/index.htm"
      - The login request completes without client-side error
   - Then the customer is redirected to the Accounts Overview page after successful authentication
      - The current page path is "/parabank/overview.htm"
      - Account list and balances are visible, indicating an authenticated session
   - When the customer clicks the "Transfer Funds" navigation link on the Accounts Overview page
      - Clicking the "Transfer Funds" link initiates navigation to "/parabank/transfer.htm"
   - Then the Transfer Funds page is displayed to the authenticated customer
      - The current page path is "/parabank/transfer.htm"
      - The transferForm with Amount input is present on "/parabank/transfer.htm"
   - When the customer enters "250" in the Amount field on the Transfer Funds page
      - The Amount input on "/parabank/transfer.htm" contains the value "250"
   - And the customer clicks the "Transfer" button to submit the transferForm
      - Submitting transferForm with Amount "250" completes without client-side error
      - Form submission initiates the transfer processing flow
   - Then the customer sees the "Transfer Complete!" confirmation message indicating a successful transfer
      - The text "Transfer Complete!" is displayed on "/parabank/transfer.htm"
      - No transfer error message is visible on the page
   - When the customer clicks the "Log Out" link in the left navigation panel
      - Clicking the "Log Out" link initiates a request to "/parabank/logout.htm"
   - Then the customer is redirected back to the ParaBank home page indicating the session is terminated
      - The current page path after logout is "/parabank/index.htm"
      - Authenticated-only navigation options (e.g., Accounts Overview, Transfer Funds) are no longer accessible

@scenario_login_failure_invalid_credentials_shows_error_prevents_access
Test Scenario: Login failure with invalid credentials shows error and prevents access
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to Attempt to log in with invalid credentials so that Visitor sees a login error and remains unauthenticated without access to Accounts Overview
   - Given the visitor navigates to the ParaBank home page at "https://parabank.parasoft.com/parabank/index.htm"
      - The page at "/parabank/index.htm" is loaded and displays the Customer Login panel
   - When the visitor enters "invalid_username" in the Username field of the Customer Login panel
      - The Username input on "/parabank/index.htm" contains the value "invalid_username"
   - And the visitor enters "invalid_password" in the Password field of the Customer Login panel
      - The Password input on "/parabank/index.htm" contains the value "invalid_password"
   - And the visitor clicks the "Log In" button to submit the login form with invalid credentials
      - Submitting the login form with invalid credentials does not navigate to "/parabank/overview.htm"
   - Then a login error message is displayed and the visitor remains on the home page
      - A login error message element is visible on "/parabank/index.htm"
      - The Accounts Overview page "/parabank/overview.htm" is not accessible without successful authentication

@scenario_transfer_failure_invalid_amount_shows_error_prevents_completion
Test Scenario: Transfer failure with invalid amount shows error and prevents completion
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Attempt to execute a transfer with an invalid amount after successful login so that Customer sees a transfer error message and the transfer is not completed
   - Given the customer is authenticated and on the Accounts Overview page at "/parabank/overview.htm"
      - The current page path is "/parabank/overview.htm"
      - Account balances are visible, confirming an authenticated session
   - When the customer clicks the "Transfer Funds" navigation link on the Accounts Overview page
      - Clicking the "Transfer Funds" link initiates navigation to "/parabank/transfer.htm"
   - Then the Transfer Funds page is displayed to the authenticated customer
      - The current page path is "/parabank/transfer.htm"
   - When the customer enters "invalid_amount" in the Amount field on the Transfer Funds page
      - The Amount input on "/parabank/transfer.htm" contains the value "invalid_amount"
   - And the customer clicks the "Transfer" button to submit the transferForm with an invalid amount
      - Submitting transferForm with Amount "invalid_amount" does not display the "Transfer Complete!" message
   - Then a transfer error message is displayed and the transfer is not completed
      - A transfer error message element is visible on "/parabank/transfer.htm"
      - No changes to account balances are indicated on the page after the failed transfer

@scenario_unauthenticated_visitor_cannot_access_accounts_overview_or_transfer_funds
Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to Attempt to access authenticated pages without logging in so that Visitor is prevented from accessing Accounts Overview and Transfer Funds pages
   - Given the visitor navigates directly to the ParaBank home page at "https://parabank.parasoft.com/parabank/index.htm" without logging in
      - The page at "/parabank/index.htm" is loaded and no authenticated session indicators are present
   - When the visitor attempts to navigate to the Accounts Overview page at "/parabank/overview.htm" without authentication
      - Direct navigation to "/parabank/overview.htm" without a valid session does not display account balances
      - The application redirects or blocks access, preventing viewing of authenticated content
   - And the visitor attempts to navigate to the Transfer Funds page at "/parabank/transfer.htm" without authentication
      - Direct navigation to "/parabank/transfer.htm" without a valid session does not allow execution of a transfer
      - The "Transfer Complete!" confirmation message cannot be displayed without a valid transfer

@scenario_logout_prevents_further_access_to_authenticated_pages
Test Scenario: Logout prevents further access to authenticated pages
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to Log out from an authenticated session and attempt to access protected pages so that Customer session is terminated and access to Accounts Overview and Transfer Funds is blocked
   - Given the customer is authenticated and currently on the Transfer Funds page at "/parabank/transfer.htm"
      - The current page path is "/parabank/transfer.htm"
      - Authenticated navigation options are visible
   - When the customer clicks the "Log Out" link in the left navigation panel
      - Clicking the "Log Out" link initiates a request to "/parabank/logout.htm"
   - Then the customer is redirected to the ParaBank home page at "/parabank/index.htm"
      - The current page path after logout is "/parabank/index.htm"
      - The Customer Login panel is visible, indicating no active authenticated session
   - When the customer attempts to navigate to the Accounts Overview page at "/parabank/overview.htm" after logout
      - Navigation to "/parabank/overview.htm" after logout does not display account balances
      - The application blocks or redirects access due to the terminated session
   - And the customer attempts to navigate to the Transfer Funds page at "/parabank/transfer.htm" after logout
      - Navigation to "/parabank/transfer.htm" after logout does not allow submitting a transfer
      - The "Transfer Complete!" confirmation message cannot be reached without re-authentication
Roles (reused across scenarios):
- PARABANK_AUTHENTICATED_CUSTOMER: A logged-in ParaBank customer who can authenticate, view accounts, perform transfers, and log out, but cannot access authenticated resources or perform transfers after logout or with invalid input.
- PARABANK_UNAUTHENTICATED_VISITOR: A visitor who can access the ParaBank home page and attempt login but cannot access Accounts Overview or Transfer Funds pages or perform transfers without successful authentication.
