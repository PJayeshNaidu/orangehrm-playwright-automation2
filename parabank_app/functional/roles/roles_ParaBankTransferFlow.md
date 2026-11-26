PARABANK_AUTHENTICATED_CUSTOMER
- Can access the ParaBank home page via URL https://parabank.parasoft.com/parabank/index.htm
- Can view and interact with the Customer Login panel on the ParaBank home page
- Can enter a valid username in the Customer Login panel
- Can enter a valid password in the Customer Login panel
- Can submit login credentials using the "Log In" button on the Customer Login panel
- Can establish an authenticated customer session upon successful login
- Cannot log in with invalid or missing credentials

- Can access the Accounts Overview page after successful authentication
- Can view account list and balances on the Accounts Overview page
- Can navigate from the Accounts Overview page to the Transfer Funds page using the "Transfer Funds" navigation link
- Cannot modify account balances directly on the Accounts Overview page
- Cannot access the Accounts Overview page without being logged in

- Can access the Transfer Funds page from the Accounts Overview navigation
- Can view source and destination account selectors on the Transfer Funds page
- Can enter a transfer amount (e.g., "250") in the Amount field on the Transfer Funds page
- Can submit a funds transfer using the "Transfer" button on the Transfer Funds page
- Can trigger and view the "Transfer Complete!" confirmation message after a successful transfer
- Cannot execute a funds transfer without a valid authenticated session
- Cannot execute a funds transfer with invalid or missing amount input
- Cannot modify system-generated transfer confirmation messages

- Can view the left navigation panel within the authenticated ParaBank application
- Can safely terminate the authenticated session using the "Log Out" link in the left navigation panel
- Can return to the unauthenticated home page after logout
- Cannot access authenticated pages (Accounts Overview, Transfer Funds) after logout
- Cannot perform additional transfers after the session has been terminated

PARABANK_UNAUTHENTICATED_VISITOR
- Can access the ParaBank home page via URL https://parabank.parasoft.com/parabank/index.htm
- Can view the Customer Login panel on the ParaBank home page
- Can enter a username in the Customer Login panel
- Can enter a password in the Customer Login panel
- Can submit login credentials using the "Log In" button on the Customer Login panel
- Cannot access the Accounts Overview page without successful authentication
- Cannot access the Transfer Funds page without successful authentication
- Cannot execute any funds transfer without being logged in
- Cannot view the "Transfer Complete!" confirmation message without executing a valid transfer
- Cannot use the "Log Out" link to terminate a session when not authenticated


```json
{
  "feature_name": "ParaBank Customer Transfer and Logout Journey",
  "roles": [
    {
      "role_name": "PARABANK_AUTHENTICATED_CUSTOMER",
      "endpoints": [
        "GET https://parabank.parasoft.com/parabank/index.htm",
        "POST Customer Login (Log In button submission)",
        "GET Accounts Overview",
        "GET Transfer Funds",
        "POST Transfer Funds (Transfer button submission)",
        "GET Logout (Log Out link)"
      ],
      "pages": [
        "ParaBank Home Page",
        "Customer Login Panel",
        "Accounts Overview Page",
        "Transfer Funds Page",
        "ParaBank Application Left Navigation",
        "Post-Logout Home Page"
      ],
      "capabilities_summary": "Can authenticate via the Customer Login panel, view accounts on the Accounts Overview page, navigate to and use the Transfer Funds page to execute a funds transfer and see the 'Transfer Complete!' confirmation, and securely terminate the session using the Log Out link. Cannot access or modify authenticated resources without a valid session, cannot directly modify balances on the Accounts Overview page, and cannot perform transfers after logout."
    },
    {
      "role_name": "PARABANK_UNAUTHENTICATED_VISITOR",
      "endpoints": [
        "GET https://parabank.parasoft.com/parabank/index.htm",
        "POST Customer Login (Log In button submission)"
      ],
      "pages": [
        "ParaBank Home Page",
        "Customer Login Panel"
      ],
      "capabilities_summary": "Can access the ParaBank home page, view and use the Customer Login panel to attempt authentication. Cannot access Accounts Overview or Transfer Funds pages, cannot execute transfers, cannot view transfer confirmations, and cannot use logout functionality without an authenticated session."
    }
  ],
  "tests": [
    {
      "id": "TC-PTL-001",
      "title": "Successful customer login via Customer Login panel",
      "description": "Verify that entering valid credentials ('john'/'demo') in the Customer Login panel and clicking 'Log In' establishes an authenticated customer session and navigates to the Accounts Overview page."
    },
    {
      "id": "TC-PTL-002",
      "title": "Accounts Overview access and navigation to Transfer Funds",
      "description": "Verify that an authenticated customer can view account balances on the Accounts Overview page and use the 'Transfer Funds' navigation link to reach the Transfer Funds page."
    },
    {
      "id": "TC-PTL-003",
      "title": "Execute funds transfer and verify confirmation",
      "description": "Verify that an authenticated customer can enter '250' in the Amount field on the Transfer Funds page, click the 'Transfer' button, and see the 'Transfer Complete!' confirmation message."
    },
    {
      "id": "TC-PTL-004",
      "title": "Secure logout from ParaBank application",
      "description": "Verify that clicking the 'Log Out' link in the left navigation panel terminates the session, returns the user to the unauthenticated home page, and prevents access to Accounts Overview and Transfer Funds pages."
    },
    {
      "id": "TC-PTL-005",
      "title": "Unauthenticated access restrictions",
      "description": "Verify that an unauthenticated visitor cannot access Accounts Overview or Transfer Funds pages, cannot execute transfers, and cannot view transfer confirmations or use logout functionality."
    }
  ],
  "acceptance_criteria": [
    "Valid credentials entered in the Customer Login panel successfully authenticate the customer and display the Accounts Overview page.",
    "Authenticated customers can view account balances on the Accounts Overview page and navigate to the Transfer Funds page using the 'Transfer Funds' link.",
    "Entering a valid amount (e.g., '250') and clicking 'Transfer' on the Transfer Funds page results in a successful transfer and displays the 'Transfer Complete!' confirmation message.",
    "Clicking the 'Log Out' link terminates the session, returns the user to the unauthenticated home page, and blocks further access to authenticated pages.",
    "Unauthenticated visitors are prevented from accessing Accounts Overview and Transfer Funds pages and cannot execute transfers or see transfer confirmations."
  ],
  "priority": "High"
}
```