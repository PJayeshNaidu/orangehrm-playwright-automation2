ParaBank Customer Transfer and Logout Journey

@scenario_end_to_end_successful_login_transfer_and_logout
Test Scenario: End-to-end successful login, transfer, and logout
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to logs in, performs a funds transfer, verifies completion, and logs out so that ensures the core transfer flow and session termination work correctly
   - Given the user navigates to the ParaBank home page at "https://parabank.parasoft.com/parabank/index.htm"
      - The browser loads /parabank/index.htm with the Customer Login panel visible
      - The page title and URL correspond to the ParaBank home page
   - When the user enters "john" in the Username field in the Customer Login panel
      - The Username field on /parabank/index.htm contains the value "john"
   - And the user enters "demo" in the Password field in the Customer Login panel
      - The Password field on /parabank/index.htm contains the value "demo"
   - When the user clicks the "Log In" button to submit the login form
      - Submitting the login form from /parabank/index.htm sends credentials "john"/"demo" to the server
      - The application begins authentication and navigates away from /parabank/index.htm
   - Then the user is redirected to the Accounts Overview page at "/parabank/overview.htm" after successful login
      - The current URL is /parabank/overview.htm
      - The Accounts Overview heading and account summary information are displayed
   - When the user clicks the "Transfer Funds" navigation link on the Accounts Overview page
      - Clicking the "Transfer Funds" link from /parabank/overview.htm navigates to /parabank/transfer.htm
   - Then the user sees the Transfer Funds page at "/parabank/transfer.htm"
      - The current URL is /parabank/transfer.htm
      - The transfer form with the Amount field and Transfer button is displayed
   - When the user enters "250" in the Amount field on the Transfer Funds page
      - The Amount field on /parabank/transfer.htm contains the value "250"
   - And the user clicks the "Transfer" button to submit the transfer form
      - Submitting the transferForm from /parabank/transfer.htm sends a transfer request with amount "250"
      - The application processes the transfer request and does not remain idle on the same state
   - Then the user sees the "Transfer Complete!" confirmation message indicating a successful transfer
      - A confirmation message "Transfer Complete!" is displayed on /parabank/transfer.htm
      - No transfer error message is shown on the Transfer Funds page
   - When the user clicks the "Log Out" link in the left navigation panel
      - Clicking the "Log Out" link triggers navigation to /parabank/logout.htm
   - Then the user is redirected back to the ParaBank home page at "/parabank/index.htm" after logout
      - After processing logout, the current URL is /parabank/index.htm
      - The Customer Login panel is visible and no authenticated account information is displayed

@scenario_failed_login_with_invalid_credentials_shows_error_and_stays_on_login_page
Test Scenario: Failed login with invalid credentials shows error and stays on login page
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to attempts to log in with invalid credentials so that ensures invalid authentication attempts do not grant access to account pages
   - Given the visitor navigates to the ParaBank home page at "https://parabank.parasoft.com/parabank/index.htm"
      - The browser loads /parabank/index.htm with the Customer Login panel visible
   - When the visitor enters "invalid_username" in the Username field
      - The Username field on /parabank/index.htm contains the value "invalid_username"
   - And the visitor enters "invalid_password" in the Password field
      - The Password field on /parabank/index.htm contains the value "invalid_password"
   - When the visitor clicks the "Log In" button with invalid credentials
      - Submitting the login form with invalid credentials does not navigate to /parabank/overview.htm
   - Then a login error message is displayed and the visitor remains on the login page
      - An authentication error message is shown on /parabank/index.htm
      - The current URL remains /parabank/index.htm and no Accounts Overview content is visible

@scenario_unauthenticated_visitor_cannot_access_accounts_overview_or_transfer_funds_pages_directly
Test Scenario: Unauthenticated visitor cannot access Accounts Overview or Transfer Funds pages directly
   As a PARABANK_UNAUTHENTICATED_VISITOR I want to tries to open protected pages without logging in so that verifies that protected resources require authentication
   - Given the visitor has not logged in and directly navigates to the Accounts Overview URL "/parabank/overview.htm"
      - Accessing /parabank/overview.htm without authentication redirects or blocks access to account details
      - The visitor is shown a login page or an unauthorized access message instead of account balances
   - When the visitor directly navigates to the Transfer Funds URL "/parabank/transfer.htm" without logging in
      - Accessing /parabank/transfer.htm without authentication does not display the transfer form
   - Then the visitor is required to authenticate before accessing transfer functionality
      - The application shows the login page at /parabank/index.htm or an equivalent authentication prompt
      - No funds transfer operation can be initiated while unauthenticated

@scenario_transfer_failure_keeps_user_on_transfer_funds_page_with_error
Test Scenario: Transfer failure keeps user on Transfer Funds page with error
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to attempts a transfer that fails validation or processing so that ensures failed transfers do not show success and remain on the transfer page
   - Given the user is authenticated and on the Transfer Funds page at "/parabank/transfer.htm"
      - The current URL is /parabank/transfer.htm and the transfer form is visible
   - When the user enters "invalid_amount" in the Amount field that will cause the transfer to fail
      - The Amount field on /parabank/transfer.htm contains the value "invalid_amount"
   - And the user clicks the "Transfer" button to submit the invalid transfer request
      - Submitting the transferForm with invalid data does not navigate away from /parabank/transfer.htm
   - Then a transfer error message is displayed and the user remains on the Transfer Funds page
      - An error message indicating transfer failure is shown on /parabank/transfer.htm
      - No "Transfer Complete!" confirmation message is displayed

@scenario_post_logout_access_to_protected_pages_requires_re_authentication
Test Scenario: Post-logout access to protected pages requires re-authentication
   As a PARABANK_AUTHENTICATED_CUSTOMER I want to logs out and then attempts to access protected pages so that ensures session termination prevents further access without login
   - Given the user has just logged out and is on the ParaBank home page at "/parabank/index.htm"
      - After logout, the current URL is /parabank/index.htm
      - No authenticated account information is visible on /parabank/index.htm
   - When the user directly navigates to the Accounts Overview URL "/parabank/overview.htm" after logout
      - Accessing /parabank/overview.htm after logout does not show account balances
   - And the user directly navigates to the Transfer Funds URL "/parabank/transfer.htm" after logout
      - Accessing /parabank/transfer.htm after logout does not show the transfer form
   - Then the user is prompted to log in again before accessing any protected content
      - The application redirects or presents the login page at /parabank/index.htm for both attempts
      - No funds transfer or account overview actions are available without re-authentication
Roles (reused across scenarios):
- PARABANK_AUTHENTICATED_CUSTOMER: A logged-in ParaBank customer who can view accounts, perform transfers, and log out, but cannot access administrative functions.
- PARABANK_UNAUTHENTICATED_VISITOR: A visitor who has not logged in and can only see the home page and login form, without access to account or transfer pages.
