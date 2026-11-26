# HardcoreCheckoutFlow – Business Rules Document  
**Scenario:** User logs into SauceDemo with username `standard_user` and password `secret_sauce`, completes a checkout for selected products, and logs out.

---

## 1. Authentication & Session Management

### 1.1 User Authentication Requirement  
**Rule 1 – Auth-Login-Required**  
- **Description**  
  The user must be successfully authenticated with valid credentials (`standard_user` / `secret_sauce`) before accessing the products inventory page and initiating the HardcoreCheckoutFlow.  
- **Validation Logic / Conditions**  
  - Condition:  
    - Username input equals `standard_user`.  
    - Password input equals `secret_sauce`.  
  - If both match the expected values, authentication is successful and the user is redirected to `/inventory.html`.  
  - If either value is incorrect, authentication fails and the user remains on the login page.  
- **Impact on User Experience**  
  - Successful login transitions the user to the inventory page where products can be viewed and added to the cart.  
  - Failed login prevents access to the inventory and checkout flow, ensuring only authorized users can proceed.

---

### 1.2 Session Validity During Flow  
**Rule 2 – Session-Continuity-Required**  
- **Description**  
  The user’s authenticated session must remain valid and active throughout the entire HardcoreCheckoutFlow, from login through order completion and logout.  
- **Validation Logic / Conditions**  
  - Session is established upon successful login.  
  - Session must remain unexpired and not invalidated until:  
    - The user completes checkout and optionally logs out, or  
    - The user explicitly logs out via the menu.  
  - If the session becomes invalid (e.g., timeout or explicit termination), access to inventory, cart, and checkout pages must be restricted and require re-authentication.  
- **Impact on User Experience**  
  - Ensures a seamless flow from login to order completion without unexpected interruptions.  
  - Protects user data by preventing access to cart and checkout pages when the session is no longer valid.

---

### 1.3 Logout and Session Termination  
**Rule 3 – Logout-Termination**  
- **Description**  
  The user must be able to terminate the session by using the Logout option from the hamburger menu after completing the order.  
- **Validation Logic / Conditions**  
  - Condition: User clicks the hamburger menu (“Open Menu”) and selects “Logout”.  
  - Result:  
    - Current session is invalidated.  
    - User is redirected away from authenticated pages (typically back to the login page).  
  - Post-condition:  
    - Access to `/inventory.html`, `/cart.html`, and checkout pages requires re-authentication.  
- **Impact on User Experience**  
  - Provides a clear and controlled way to end the session.  
  - Enhances security by ensuring that subsequent users of the same device cannot access the previous user’s cart or order information.

---

## 2. Input Validation & Error Handling

### 2.1 Login Input Validation  
**Rule 4 – Login-Inputs-Validation**  
- **Description**  
  Username and password inputs must be validated before authentication is attempted.  
- **Validation Logic / Conditions**  
  - Both username and password fields must be present and submitted.  
  - Conditions:  
    - If username or password is missing (empty), the login attempt is rejected.  
    - If username or password does not match the expected values (`standard_user` / `secret_sauce`), the login attempt is rejected.  
  - Error Handling:  
    - On invalid or missing credentials, an actionable error message must be displayed indicating that the credentials are invalid or required.  
- **Impact on User Experience**  
  - Prevents incomplete or malformed login attempts.  
  - Provides clear feedback when login fails, guiding the user to correct the username or password.

---

### 2.2 Checkout Information Input Validation  
**Rule 5 – Checkout-Info-Required-Fields**  
- **Description**  
  On the checkout information page (`/checkout-step-one.html`), the user must provide valid values for First Name, Last Name, and Postal Code before proceeding.  
- **Validation Logic / Conditions**  
  - Fields:  
    - `firstname` (text) – required.  
    - `lastname` (text) – required.  
    - `postalcode` (text) – required.  
  - Conditions:  
    - If any of the three fields is empty, the form submission (Continue) is rejected.  
    - If all three fields are non-empty, the form submission is accepted and the user is navigated to `/checkout-step-two.html`.  
  - Error Handling:  
    - When any required field is missing, an actionable error message must be displayed indicating which information is required (e.g., missing first name, last name, or postal code).  
- **Impact on User Experience**  
  - Ensures that the order has sufficient customer information to proceed.  
  - Prevents the user from advancing with incomplete checkout details and clearly indicates what needs to be corrected.

---

### 2.3 General Input Validation Principles  
**Rule 6 – Inputs-Validation-Consistency**  
- **Description**  
  All user inputs in this flow (login and checkout information) must be validated for presence and basic correctness before the system proceeds to the next step.  
- **Validation Logic / Conditions**  
  - For each form submission (login, checkout step one):  
    - Required fields must not be empty.  
    - Submissions with missing or invalid values must be blocked.  
  - Error Handling:  
    - Error messages must be specific enough to guide the user to the exact field(s) needing correction.  
- **Impact on User Experience**  
  - Reduces user confusion by preventing silent failures or ambiguous errors.  
  - Improves data quality and reliability of the checkout process.

---

## 3. Cart & Checkout Flow Rules

### 3.1 Product Selection and Cart State  
**Rule 7 – Cart-Add-Items**  
- **Description**  
  The user must be able to add specific products to the cart from the inventory page as part of the HardcoreCheckoutFlow.  
- **Validation Logic / Conditions**  
  - From `/inventory.html`, the user selects:  
    - `Sauce Labs Backpack` – added to cart.  
    - `Sauce Labs Bike Light` – added to cart.  
  - Condition: Clicking “Add to cart” for each product increases the cart item count and reflects the selected items in the cart.  
- **Impact on User Experience**  
  - Provides clear feedback that items have been added (cart count increases, items appear in the cart).  
  - Ensures the user can build the intended order before checkout.

---

**Rule 8 – Cart-View-Contents**  
- **Description**  
  The user must be able to view the current cart contents before proceeding to checkout.  
- **Validation Logic / Conditions**  
  - Condition: User clicks the cart icon (showing the item count, e.g., “2”).  
  - Result: User is navigated to `/cart.html` displaying:  
    - Quantity (QTY) per item.  
    - Item description (e.g., `Sauce Labs Backpack`).  
    - Price per item.  
  - The cart must reflect the items previously added from the inventory page.  
- **Impact on User Experience**  
  - Allows the user to verify selected items and quantities before committing to checkout.  
  - Reduces errors by enabling review and adjustment of the cart.

---

### 3.2 Cart Item Removal and State Update  
**Rule 9 – Cart-Remove-Item**  
- **Description**  
  The user must be able to remove an item from the cart and see the cart state update accordingly.  
- **Validation Logic / Conditions**  
  - Condition: On `/cart.html`, the user clicks “Remove” for `Sauce Labs Bike Light`.  
  - Result:  
    - `Sauce Labs Bike Light` is removed from the cart.  
    - Cart item count is decremented.  
    - Remaining items (e.g., `Sauce Labs Backpack`) remain in the cart.  
  - The cart view must immediately reflect the updated list of items.  
- **Impact on User Experience**  
  - Provides control over the final order contents.  
  - Confirms that removal actions are effective and accurately reflected, increasing trust in the system.

---

### 3.3 Checkout Initiation  
**Rule 10 – Checkout-Start-From-Cart**  
- **Description**  
  The user must initiate checkout from the cart page once the cart contents are finalized.  
- **Validation Logic / Conditions**  
  - Condition: On `/cart.html`, the user clicks the “Checkout” button.  
  - Result: User is navigated to `/checkout-step-one.html` (Checkout: Your Information).  
  - Precondition:  
    - User is authenticated and session is valid.  
    - Cart contains at least one item (e.g., `Sauce Labs Backpack`).  
- **Impact on User Experience**  
  - Provides a clear, linear progression from cart review to entering checkout information.  
  - Ensures that checkout is only started when there is something to purchase.

---

### 3.4 Checkout Information Submission  
**Rule 11 – Checkout-Info-Submission**  
- **Description**  
  The user must submit valid checkout information to proceed to the overview page.  
- **Validation Logic / Conditions**  
  - On `/checkout-step-one.html`, the user enters:  
    - First Name: `Alex`  
    - Last Name: `Morgan`  
    - Postal Code: `94103`  
  - Condition: User clicks “Continue” to submit the form.  
  - If all required fields are valid (non-empty), the system:  
    - Accepts the submission.  
    - Navigates the user to `/checkout-step-two.html` (Checkout: Overview).  
  - If any field is invalid or missing, the system:  
    - Rejects the submission.  
    - Displays an actionable error message.  
- **Impact on User Experience**  
  - Ensures the user clearly understands that personal information is required to proceed.  
  - Provides a predictable transition from information entry to order overview.

---

### 3.5 Order Overview and Confirmation  
**Rule 12 – Order-Overview-Verification**  
- **Description**  
  The user must be able to review order details on the checkout overview page before finalizing the purchase.  
- **Validation Logic / Conditions**  
  - On `/checkout-step-two.html`, the page must display:  
    - Items included in the order (e.g., `Sauce Labs Backpack`).  
    - Item price (e.g., `$29.99`).  
    - Payment information summary (e.g., “SauceCard #31337”).  
  - Condition: User verifies the order items and then clicks the “Finish” button.  
- **Impact on User Experience**  
  - Provides transparency into what is being purchased and the associated costs.  
  - Reduces the risk of accidental or incorrect orders by allowing final review.

---

**Rule 13 – Order-Completion-Confirmation**  
- **Description**  
  After finishing the checkout, the user must receive a clear confirmation that the order has been successfully placed.  
- **Validation Logic / Conditions**  
  - Condition: On `/checkout-step-two.html`, user clicks “Finish”.  
  - Result:  
    - User is navigated to `/checkout-complete.html` (Checkout: Complete!).  
    - A confirmation message is displayed, including the text: `Thank you for your order!`.  
  - Post-condition:  
    - The order is considered complete.  
- **Impact on User Experience**  
  - Provides assurance that the transaction has been successfully processed.  
  - Serves as a clear end-point to the checkout flow, reducing uncertainty.

---

## 4. Logging & Auditability

### 4.1 Logging of Significant Actions  
**Rule 14 – Logging-Significant-Actions**  
- **Description**  
  Significant user actions within the HardcoreCheckoutFlow must be logged with the actor and timestamp for audit and traceability.  
- **Validation Logic / Conditions**  
  - Actions to be logged include, at minimum:  
    - Successful login by `standard_user`.  
    - Adding items to the cart (e.g., `Sauce Labs Backpack`, `Sauce Labs Bike Light`).  
    - Removing items from the cart (e.g., `Sauce Labs Bike Light`).  
    - Initiating checkout from the cart.  
    - Submitting checkout information (first name, last name, postal code).  
    - Completing the order (clicking “Finish”).  
    - Logging out via the hamburger menu.  
  - Each log entry must include:  
    - Actor identifier (e.g., `standard_user`).  
    - Timestamp of the action.  
    - Action type and relevant context (e.g., item name for add/remove, page for navigation).  
- **Impact on User Experience**  
  - Logging is transparent to the user and does not alter the visible flow.  
  - Supports customer support, troubleshooting, and compliance by enabling reconstruction of the user’s journey if needed.

---

### 4.2 Error Logging  
**Rule 15 – Logging-Errors-And-Validation-Failures**  
- **Description**  
  Validation failures and critical errors encountered during the HardcoreCheckoutFlow must be logged for diagnostic purposes.  
- **Validation Logic / Conditions**  
  - Events to log include:  
    - Failed login attempts (invalid username/password).  
    - Checkout information submission failures due to missing required fields.  
  - Each error log entry must include:  
    - Actor identifier when available (e.g., `standard_user` for authenticated users).  
    - Timestamp.  
    - Error type and context (e.g., “missing postal code on checkout-step-one”).  
- **Impact on User Experience**  
  - Users see only the actionable error messages, not the internal logs.  
  - Improved reliability over time as logged errors inform fixes and enhancements.

---

## 5. Error Messaging & User Feedback

### 5.1 Actionable Error Messages  
**Rule 16 – Error-Messages-Actionable**  
- **Description**  
  All error messages presented to the user during this flow must be actionable, clearly indicating what went wrong and how to correct it.  
- **Validation Logic / Conditions**  
  - For login:  
    - On invalid credentials or missing fields, the message must indicate that the username and/or password is incorrect or required.  
  - For checkout information:  
    - On missing first name, last name, or postal code, the message must indicate which field(s) must be completed.  
  - Messages must avoid ambiguous language and must be displayed in a visible location on the relevant page.  
- **Impact on User Experience**  
  - Reduces frustration by making it clear how to resolve issues.  
  - Encourages successful completion of the flow by guiding the user step-by-step.

---

## 6. Navigation & Page Access Rules

### 6.1 Page Access Control  
**Rule 17 – Page-Access-Control**  
- **Description**  
  Access to inventory, cart, and checkout pages must be restricted to authenticated sessions and follow the defined flow order.  
- **Validation Logic / Conditions**  
  - `/inventory.html` is accessible only after successful login.  
  - `/cart.html` is accessible only when the user is authenticated and has navigated from the inventory or other valid entry points.  
  - `/checkout-step-one.html` and `/checkout-step-two.html` are accessible only when:  
    - The user is authenticated.  
    - The user has a valid cart context (at least one item).  
  - `/checkout-complete.html` is accessible only after a successful completion of the checkout overview step (Finish).  
- **Impact on User Experience**  
  - Prevents users from jumping into mid-flow pages without context (e.g., going directly to checkout without a cart).  
  - Ensures a coherent, guided experience through the HardcoreCheckoutFlow.

---

### 6.2 Back Navigation and Flow Integrity  
**Rule 18 – Flow-Integrity**  
- **Description**  
  The flow must maintain integrity such that critical steps (login, cart review, checkout information, overview, completion) occur in a logical sequence.  
- **Validation Logic / Conditions**  
  - Users should not be able to bypass:  
    - Login before accessing inventory.  
    - Checkout information before overview.  
    - Overview before completion.  
  - If the user attempts to access a later step without completing prior steps, the system must redirect or block access and require completion of the prerequisite step(s).  
- **Impact on User Experience**  
  - Ensures the user follows a predictable, linear path.  
  - Reduces confusion and potential errors from partial or out-of-order actions.

---

## 7. Summary of Rule IDs

1. **Auth-Login-Required** – User must be authenticated to access inventory and start the flow.  
2. **Session-Continuity-Required** – Session must remain valid throughout the flow.  
3. **Logout-Termination** – Logout must terminate the session and restrict access.  
4. **Login-Inputs-Validation** – Login inputs must be validated and errors shown for invalid credentials.  
5. **Checkout-Info-Required-Fields** – First Name, Last Name, Postal Code required on checkout information page.  
6. **Inputs-Validation-Consistency** – Consistent validation for all required inputs.  
7. **Cart-Add-Items** – Ability to add specified items to the cart from inventory.  
8. **Cart-View-Contents** – Ability to view cart contents before checkout.  
9. **Cart-Remove-Item** – Ability to remove items and see cart state update.  
10. **Checkout-Start-From-Cart** – Checkout must be initiated from the cart page.  
11. **Checkout-Info-Submission** – Valid checkout info required to proceed to overview.  
12. **Order-Overview-Verification** – User must review order details on overview page.  
13. **Order-Completion-Confirmation** – Display confirmation message “Thank you for your order!” on completion.  
14. **Logging-Significant-Actions** – Log significant actions with actor and timestamp.  
15. **Logging-Errors-And-Validation-Failures** – Log validation failures and critical errors.  
16. **Error-Messages-Actionable** – Error messages must be clear and actionable.  
17. **Page-Access-Control** – Restrict page access based on authentication and flow order.  
18. **Flow-Integrity** – Maintain logical sequence of steps in the HardcoreCheckoutFlow.