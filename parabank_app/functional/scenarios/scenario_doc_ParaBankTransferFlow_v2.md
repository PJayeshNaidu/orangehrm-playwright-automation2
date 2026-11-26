# Scenario: Scenario: ParaBank Customer Transfer and Logout Journey

## Overview

This scenario describes an end-to-end customer journey in the ParaBank web application, covering login, navigation to account information, execution of a funds transfer, confirmation of completion, and secure logout.  

The scope is limited to a single authenticated session using a known test user, focusing on the core transfer flow and session termination behavior.

---

## High-level Steps

1. Open the ParaBank home page at `https://parabank.parasoft.com/parabank/index.htm`.
2. In the Customer Login panel, enter username `john`.
3. Enter password `demo`.
4. Click the **Log In** button to submit the login form.
5. On the **Accounts Overview** page (`/parabank/overview.htm`), review account information.
6. Click the **Transfer Funds** navigation link to go to `/parabank/transfer.htm`.
7. On the **Transfer Funds** page, enter the transfer amount (e.g., `50` or `250`) in the **Amount** field.
8. Click the **Transfer** button to submit the transfer form (`transferForm`).
9. Verify that a transfer completion confirmation is displayed (e.g., “Transfer Complete!”).
10. Click the **Log Out** link in the left navigation to end the session and return to the home page (`/parabank/index.htm`).

---

## Key Details / Notes

- **Authentication**
  - Login is performed via the Customer Login form on `/parabank/index.htm`.
  - Credentials used in this scenario:  
    - Username: `john`  
    - Password: `demo`
  - The login action triggers a form submission (`form: login`) and redirects to `/parabank/overview.htm`.

- **Navigation**
  - Post-login landing page: **Accounts Overview** (`/parabank/overview.htm`).
  - The **Transfer Funds** link navigates to `/parabank/transfer.htm`.
  - The **Log Out** link navigates to `/parabank/logout.htm`, after which the user is redirected back to `/parabank/index.htm`.

- **Transfer Execution**
  - The transfer is initiated from `/parabank/transfer.htm`.
  - The transfer amount is entered into the **Amount** input field (example value observed: `50`; scenario description references `250`).
  - The **Transfer** button submits the `transferForm`.
  - A successful transfer is indicated by a confirmation message such as **“Transfer Complete!”**.

- **Session Termination**
  - Logout is explicitly performed via the **Log Out** link in the left navigation.
  - After logout, the application returns the user to the ParaBank home page (`/parabank/index.htm`), indicating the session has ended.

- **Scope Clarifications**
  - The scenario focuses on a single transfer action; it does not cover:
    - Selection of specific source/destination accounts.
    - Error handling, validation failures, or insufficient funds conditions.
    - Multi-step or scheduled transfers.
  - All steps are executed within a single browser session without page refresh anomalies or alternate flows.

---

## Relevant Excerpts

> Navigate to the ParaBank home page at https://parabank.parasoft.com/parabank/index.htm.

> In the Customer Login panel, enter "john" in the Username field. Enter "demo" in the Password field. Click the "Log In" button.

> Navigated to /parabank/overview.htm

> Click "Transfer Funds" a → transfer.htm

> On the Transfer Funds page, enter "250" in the Amount field. Click the "Transfer" button to execute the transfer.

> Enter input: "50" … Form submit (form: transferForm)

> Verify the "Transfer Complete!" confirmation message appears.

> Click the "Log Out" link in the left navigation panel to safely terminate the session.

> Click "Log Out" a → logout.htm … Navigated to /parabank/index.htm

---

## See Also

- App Flow: [ParaBankTransferFlow v2](../app_flows/app_flow_ParaBankTransferFlow_v2.md)
- Business Rules: [ParaBankTransferFlow v2](../business_rules/business_rules_ParaBankTransferFlow_v2.md)
- Roles: [ParaBankTransferFlow v2](../roles/roles_ParaBankTransferFlow_v2.md)