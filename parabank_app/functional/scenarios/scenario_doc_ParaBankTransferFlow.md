# Scenario: Scenario: ParaBank Customer Transfer and Logout Journey

## Overview

This scenario describes an end-to-end customer journey in the ParaBank web application, covering login, navigation to account information, execution of a funds transfer, confirmation of the transfer, and secure logout.  

The scope is limited to a single authenticated session using a known customer credential set, performing a one-time transfer via the “Transfer Funds” feature and then terminating the session.

---

## High-level Steps

1. Navigate to the ParaBank home page: `https://parabank.parasoft.com/parabank/index.htm`.
2. In the **Customer Login** panel, enter username `john`.
3. Enter password `demo`.
4. Click **Log In** to submit the login form.
5. On the **Accounts Overview** page (`/parabank/overview.htm`), verify account balances as needed.
6. Click the **Transfer Funds** navigation link to open the transfer page.
7. On the **Transfer Funds** page (`/parabank/transfer.htm`), enter `250` in the **Amount** field.
8. Click **Transfer** to submit the transfer form.
9. Verify that the **“Transfer Complete!”** confirmation message is displayed.
10. Click the **Log Out** link in the left navigation panel.
11. Confirm navigation back to the ParaBank home page (`/parabank/index.htm`), indicating session termination.

---

## Key Details / Notes

- **Authentication**
  - Login is performed via the **Customer Login** panel on `/parabank/index.htm`.
  - Credentials used in this scenario:  
    - Username: `john`  
    - Password: `demo`
  - Login is executed by clicking the **Log In** button, which submits the `login` form.

- **Navigation**
  - Successful login redirects the user to `/parabank/overview.htm` (Accounts Overview).
  - The **Transfer Funds** link on the Accounts Overview page navigates to `/parabank/transfer.htm`.

- **Transfer Execution**
  - The transfer is initiated on `/parabank/transfer.htm`.
  - Amount entered: `250` (in the **Amount** input field).
  - The transfer is executed by clicking the **Transfer** button, which submits the `transferForm`.
  - The scenario focuses on verifying the presence of the **“Transfer Complete!”** confirmation message after form submission.

- **Logout**
  - Logout is initiated from the **Transfer Funds** page via the **Log Out** link in the left navigation.
  - Clicking **Log Out** navigates to `/parabank/logout.htm`, followed by a redirect back to `/parabank/index.htm`.
  - Returning to `/parabank/index.htm` is used as confirmation that the session has been terminated.

- **Scope and Constraints**
  - The scenario covers a single transfer amount (`250`) and does not include:
    - Selection of source/destination accounts.
    - Error handling or validation for invalid amounts or credentials.
    - API-level details beyond the observed form submissions and page transitions.
  - All steps are executed in a single browser session without page refreshes outside the described flow.

---

## Relevant Excerpts

> Navigate to the ParaBank home page at `https://parabank.parasoft.com/parabank/index.htm`.

> In the Customer Login panel, enter "john" in the Username field and "demo" in the Password field, then click "Log In".

> On the Accounts Overview page, verify account balances and click the "Transfer Funds" navigation link.

> On the Transfer Funds page, enter "250" in the Amount field and click the "Transfer" button to execute the transfer.

> Verify the "Transfer Complete!" confirmation message appears.

> Click the "Log Out" link in the left navigation panel to safely terminate the session.

---

## See Also

- **App Flow:**  
  `../app_flows/app_flow_ParaBankTransferFlow.md`

- **Business Rules:**  
  `../business_rules/business_rules_ParaBankTransferFlow.md`

- **Roles:**  
  `../roles/roles_ParaBankTransferFlow.md`