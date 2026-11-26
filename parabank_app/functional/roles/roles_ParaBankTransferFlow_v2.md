PARABANK_AUTHENTICATED_CUSTOMER
- Can access the ParaBank home page at `/parabank/index.htm`
- Can view the Customer Login panel on the home page
- Can enter username and password credentials in the Customer Login form
- Can submit the Customer Login form via the "Log In" button
- Can authenticate successfully with valid credentials and establish a customer session
- Can view the Accounts Overview page after successful login
- Can view account balances and related summary information on the Accounts Overview page
- Can navigate from the Accounts Overview page to the Transfer Funds page via the "Transfer Funds" link
- Can view the Transfer Funds page and its transfer form
- Can enter a transfer amount (e.g., "250") in the Amount field on the Transfer Funds page
- Can submit a funds transfer request via the "Transfer" button
- Can execute a funds transfer between eligible accounts within the same customer profile
- Can view the "Transfer Complete!" confirmation message after a successful transfer
- Can verify that the transfer result is reflected via the confirmation message and subsequent account views
- Can initiate a secure logout by clicking the "Log Out" link in the left navigation panel
- Can terminate the authenticated session and be redirected to a non-authenticated page after logout
- Cannot access the Accounts Overview page without first logging in
- Cannot access the Transfer Funds page without an active authenticated session
- Cannot execute a funds transfer without providing required transfer details (e.g., amount)
- Cannot execute a funds transfer after logging out or when the session is terminated
- Cannot remain authenticated or perform further account actions after clicking "Log Out"
- Cannot modify application configuration, user roles, or administrative settings as part of this journey


PARABANK_UNAUTHENTICATED_VISITOR
- Can access the ParaBank home page at `/parabank/index.htm` without logging in
- Can view the Customer Login panel and its input fields on the home page
- Can enter a username and password in the Customer Login form
- Can attempt to submit the Customer Login form via the "Log In" button
- Can become an authenticated customer only upon providing valid credentials (transitioning to PARABANK_AUTHENTICATED_CUSTOMER)
- Cannot view the Accounts Overview page without successful authentication
- Cannot view account balances or account-specific information without logging in
- Cannot access the Transfer Funds page without an authenticated session
- Cannot execute any funds transfer operation while unauthenticated
- Cannot log out in a meaningful way (no active authenticated session to terminate)


```json
{
  "feature_name": "ParaBank Customer Transfer and Logout Journey",
  "roles": [
    {
      "role_name": "PARABANK_AUTHENTICATED_CUSTOMER",
      "endpoints": [
        "/parabank/index.htm",
        "/parabank/overview.htm",
        "/parabank/transfer.htm",
        "/parabank/logout.htm"
      ],
      "pages": [
        "Home Page with Customer Login panel",
        "Accounts Overview page",
        "Transfer Funds page",
        "Post-Logout landing page"
      ],
      "capabilities_summary": "Authenticated customers can log in from the home page, view accounts overview, navigate to the Transfer Funds page, execute a funds transfer, verify the 'Transfer Complete!' confirmation, and securely log out to terminate their session. They cannot access transfer or account pages without authentication, perform transfers after logout, or modify administrative settings."
    },
    {
      "role_name": "PARABANK_UNAUTHENTICATED_VISITOR",
      "endpoints": [
        "/parabank/index.htm"
      ],
      "pages": [
        "Home Page with Customer Login panel"
      ],
      "capabilities_summary": "Unauthenticated visitors can access the home page, view and submit the login form, and become authenticated upon valid credentials. They cannot view accounts overview, access the Transfer Funds page, or execute any funds transfer while unauthenticated."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Successful login and navigation to Accounts Overview",
      "description": "Verify that a user with valid credentials ('john'/'demo') can log in from the home page and is redirected to the Accounts Overview page where account balances are visible."
    },
    {
      "id": "TC-002",
      "title": "Navigate from Accounts Overview to Transfer Funds page",
      "description": "Verify that an authenticated customer on the Accounts Overview page can click the 'Transfer Funds' navigation link and is taken to the Transfer Funds page."
    },
    {
      "id": "TC-003",
      "title": "Execute funds transfer and verify confirmation",
      "description": "Verify that an authenticated customer can enter an amount (e.g., 250) on the Transfer Funds page, click 'Transfer', and see the 'Transfer Complete!' confirmation message."
    },
    {
      "id": "TC-004",
      "title": "Secure logout from authenticated session",
      "description": "Verify that an authenticated customer can click the 'Log Out' link, that the session is terminated, and that subsequent access to Accounts Overview or Transfer Funds requires re-authentication."
    },
    {
      "id": "TC-005",
      "title": "Prevent access to transfer and accounts pages when unauthenticated",
      "description": "Verify that an unauthenticated visitor cannot directly access the Accounts Overview or Transfer Funds pages and is instead required to log in."
    }
  ],
  "acceptance_criteria": [
    "A user providing valid credentials ('john'/'demo') from the home page is authenticated and redirected to the Accounts Overview page.",
    "The Accounts Overview page displays account balances for the authenticated customer.",
    "Clicking the 'Transfer Funds' link from the Accounts Overview page opens the Transfer Funds page.",
    "On the Transfer Funds page, entering a valid amount (e.g., 250) and clicking 'Transfer' results in a successful transfer and displays the 'Transfer Complete!' confirmation message.",
    "Clicking the 'Log Out' link terminates the authenticated session and redirects the user to a non-authenticated page.",
    "After logout, attempts to access Accounts Overview or Transfer Funds pages require re-authentication.",
    "Unauthenticated visitors cannot execute funds transfers or view account balances."
  ],
  "priority": "High"
}
```