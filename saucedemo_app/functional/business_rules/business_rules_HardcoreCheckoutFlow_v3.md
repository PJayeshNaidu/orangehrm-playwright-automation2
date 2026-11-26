# Business Rules Document  
**Feature:** HardcoreCheckoutFlow v3  
**Scenario:** User logs into SauceDemo with username `standard_user` and password `secret_sauce`, completes a purchase, and logs out.

---

## 1. Authentication & Session Management

### 1.1 User Authentication Requirement  
**Rule 1 – Authentication Required**  
- **Rule ID:** AUTH-001  
- **Description:** The user must be authenticated with valid credentials before accessing the inventory page or initiating the checkout flow.  
- **Validation Logic / Conditions:**  
  - Login form requires:
    - Username: `standard_user`
    - Password: `secret_sauce`
  - Authentication succeeds only when:
    - Username field is not empty AND
    - Password field is not empty AND
    - Credentials match a valid user record (e.g., `standard_user` / `secret_sauce`).  
  - On successful authentication, user is redirected to `/inventory.html`.  
  - On failed authentication, user remains on the login page and an error message is displayed.  
- **Impact on User Experience:**  
  - Users cannot access the inventory, cart, or checkout pages without logging in.
  - Incorrect or missing credentials result in a clear error message and no navigation away from the login page.

---

### 1.2 Session Validity Throughout Flow  
**Rule 2 – Session Must Remain Valid**  
- **Rule ID:** SESS-001  
- **Description:** The authenticated session must remain valid from login through order completion and logout.  
- **Validation Logic / Conditions:**  
  - Once authenticated, the session is established and associated with the logged-in user.  
  - Session must remain active and valid across the following pages:
    - `/inventory.html`
    - `/cart.html`
    - `/checkout-step-one.html`
    - `/checkout-step-two.html`
    - `/checkout-complete.html`
  - If the session becomes invalid (e.g., timeout, explicit termination), access to these pages must be blocked and the user must be redirected to the login page.  
- **Impact on User Experience:**  
  - Users experience a continuous, uninterrupted flow from login to order confirmation.
  - If the session expires or is invalidated, users are forced to log in again before continuing.

---

### 1.3 Logout and Session Termination  
**Rule 3 – Explicit Logout Ends Session**  
- **Rule ID:** SESS-002  
- **Description:** When the user selects Logout from the menu, the current session must be terminated.  
- **Validation Logic / Conditions:**  
  - From `/checkout-complete.html`, user clicks the hamburger menu (Open Menu) and selects Logout.  
  - System invalidates the current session and clears any session-related state.  
  - User is redirected to the login page.  
  - After logout, accessing authenticated pages (inventory, cart, checkout) must not be possible without logging in again.  
- **Impact on User Experience:**  
  - Users have a clear way to end their session and protect their account.
  - Attempting to revisit authenticated pages after logout requires re-authentication.

---

## 2. Input Validation & Error Handling

### 2.1 Login Form Input Validation  
**Rule 4 – Login Fields Required**  
- **Rule ID:** VAL-LOGIN-001  
- **Description:** Username and password fields on the login page must be provided and validated before authentication is attempted.  
- **Validation Logic / Conditions:**  
  - Username field:
    - Must not be empty.
  - Password field:
    - Must not be empty.
  - If either field is empty:
    - Authentication is not attempted.
    - An actionable error message is displayed (e.g., indicating missing username or password).  
- **Impact on User Experience:**  
  - Users receive immediate feedback when required login fields are missing.
  - Reduces confusion by clearly indicating what needs to be corrected.

---

### 2.2 Checkout Information Input Validation  
**Rule 5 – Checkout Information Fields Required**  
- **Rule ID:** VAL-CHK-001  
- **Description:** First Name, Last Name, and Postal Code are mandatory on the checkout information page before proceeding.  
- **Validation Logic / Conditions:**  
  - On `/checkout-step-one.html`, the following fields must be validated when the user clicks Continue:
    - First Name: must not be empty.
    - Last Name: must not be empty.
    - Postal Code: must not be empty.
  - If any required field is empty:
    - Form submission is blocked.
    - User remains on `/checkout-step-one.html`.
    - An actionable error message is displayed indicating which information is missing.  
- **Impact on User Experience:**  
  - Users are prevented from continuing with incomplete checkout information.
  - Clear guidance is provided to correct missing or incomplete fields.

---

### 2.3 Actionable Error Messages  
**Rule 6 – Error Messages Must Be Actionable**  
- **Rule ID:** ERR-001  
- **Description:** When invalid or missing inputs are detected, the system must display clear, actionable error messages.  
- **Validation Logic / Conditions:**  
  - For login:
    - Invalid credentials or missing fields trigger an error message that explains the issue (e.g., incorrect username/password or missing field).  
  - For checkout information:
    - Missing First Name, Last Name, or Postal Code triggers an error message indicating which field(s) need to be completed.  
  - Error messages must:
    - Be visible near the relevant form or field.
    - Use user-friendly language that indicates what needs to be corrected.  
- **Impact on User Experience:**  
  - Users understand why an action failed and how to fix it.
  - Reduces friction and support needs by providing self-explanatory guidance.

---

## 3. Shopping Cart & Item Management

### 3.1 Adding Items to Cart  
**Rule 7 – Add to Cart from Inventory**  
- **Rule ID:** CART-ADD-001  
- **Description:** Authenticated users can add products to the cart from the inventory page.  
- **Validation Logic / Conditions:**  
  - On `/inventory.html`, when the user clicks “Add to cart” for:
    - `Sauce Labs Backpack`
    - `Sauce Labs Bike Light`
  - The system must:
    - Add the selected item to the user’s cart.
    - Update the cart icon badge to reflect the total number of items (e.g., “2” after adding both items).  
  - Adding the same item multiple times must follow the defined cart behavior (e.g., either increment quantity or prevent duplicates, as per product rules; for this scenario, at least one instance of each selected item must appear in the cart).  
- **Impact on User Experience:**  
  - Users receive immediate visual confirmation (cart badge update) that items have been added.
  - The cart accurately reflects the selected items when navigating to the cart page.

---

### 3.2 Viewing Cart Contents  
**Rule 8 – Cart Page Reflects Current Items**  
- **Rule ID:** CART-VIEW-001  
- **Description:** The cart page must display all items currently in the user’s cart.  
- **Validation Logic / Conditions:**  
  - When the user clicks the cart icon from `/inventory.html`, the system navigates to `/cart.html`.  
  - `/cart.html` must list:
    - `Sauce Labs Backpack`
    - `Sauce Labs Bike Light` (before removal)  
  - Item details (e.g., name, quantity, price) must be consistent with the inventory selections.  
- **Impact on User Experience:**  
  - Users can verify which items are in their cart before proceeding to checkout.
  - Ensures transparency and reduces ordering mistakes.

---

### 3.3 Removing Items from Cart  
**Rule 9 – Remove Item Updates Cart State**  
- **Rule ID:** CART-REM-001  
- **Description:** Removing an item from the cart must immediately update the cart’s contents and state.  
- **Validation Logic / Conditions:**  
  - On `/cart.html`, when the user clicks “Remove” for `Sauce Labs Bike Light`:
    - The item must be removed from the cart.
    - The cart page must refresh or update to show that `Sauce Labs Bike Light` is no longer present.
    - The cart icon badge (if visible) must reflect the updated item count (e.g., reduced from 2 to 1).  
  - Remaining items (e.g., `Sauce Labs Backpack`) must remain unaffected.  
- **Impact on User Experience:**  
  - Users can confidently manage their cart contents and see immediate results of removal actions.
  - Reduces risk of accidentally purchasing unwanted items.

---

### 3.4 Proceeding to Checkout from Cart  
**Rule 10 – Checkout Requires Cart Access**  
- **Rule ID:** CART-CHK-001  
- **Description:** Users must initiate checkout from the cart page, and only authenticated users can proceed.  
- **Validation Logic / Conditions:**  
  - On `/cart.html`, clicking the “Checkout” button:
    - Requires an active authenticated session (per Rule 2).
    - Navigates the user to `/checkout-step-one.html`.  
  - If the session is invalid at this point:
    - User must be redirected to the login page and cannot proceed to checkout.  
- **Impact on User Experience:**  
  - Provides a clear, structured path from cart to checkout.
  - Ensures only authenticated users can proceed with order placement.

---

## 4. Checkout Flow & Order Completion

### 4.1 Checkout Step One – Customer Information  
**Rule 11 – Customer Information Captured Before Order Review**  
- **Rule ID:** CHK-STEP1-001  
- **Description:** The system must collect First Name, Last Name, and Postal Code before allowing the user to review the order.  
- **Validation Logic / Conditions:**  
  - On `/checkout-step-one.html`, user enters:
    - First Name (e.g., “Alex” or “Aron”)
    - Last Name (e.g., “Morgan” or “Mike”)
    - Postal Code (e.g., “94103”)  
  - On clicking Continue:
    - All required fields must pass validation (per Rule 5).
    - On success, user is navigated to `/checkout-step-two.html`.  
- **Impact on User Experience:**  
  - Users provide necessary information once before reviewing their order.
  - Prevents progression with incomplete or missing customer details.

---

### 4.2 Checkout Step Two – Order Overview  
**Rule 12 – Order Overview Must Reflect Final Cart**  
- **Rule ID:** CHK-STEP2-001  
- **Description:** The checkout overview page must display the final set of items and order details before completion.  
- **Validation Logic / Conditions:**  
  - On `/checkout-step-two.html`, the system must:
    - Display the items remaining in the cart after any removals (e.g., `Sauce Labs Backpack` only, since `Sauce Labs Bike Light` was removed).
    - Ensure item details (names, quantities, prices) match the current cart state.  
  - User must be able to verify order items before clicking Finish.  
- **Impact on User Experience:**  
  - Users can confirm that only desired items are included in the order.
  - Reduces errors and increases trust in the checkout process.

---

### 4.3 Order Completion  
**Rule 13 – Finish Completes Order**  
- **Rule ID:** CHK-FINISH-001  
- **Description:** Clicking the Finish button on the overview page completes the order and transitions to the confirmation page.  
- **Validation Logic / Conditions:**  
  - On `/checkout-step-two.html`, when the user clicks “Finish”:
    - The system finalizes the order based on the current cart and customer information.
    - User is navigated to `/checkout-complete.html`.  
  - Any required preconditions (valid session, valid customer info, non-empty order) must be satisfied; otherwise, the order must not be completed.  
- **Impact on User Experience:**  
  - Provides a clear final action to place the order.
  - Users receive immediate transition to a confirmation state upon successful completion.

---

### 4.4 Order Confirmation Message  
**Rule 14 – Confirmation Message Displayed**  
- **Rule ID:** CHK-CONF-001  
- **Description:** After order completion, a confirmation message must be displayed to the user.  
- **Validation Logic / Conditions:**  
  - On `/checkout-complete.html`, the system must display:
    - Confirmation text: `Thank you for your order!`  
  - The message must be visible without additional user actions.  
- **Impact on User Experience:**  
  - Users receive clear confirmation that their order has been successfully placed.
  - Provides closure to the checkout flow and reinforces trust.

---

## 5. Logging & Auditability

### 5.1 Logging Significant Actions  
**Rule 15 – Significant Actions Logged with Actor and Timestamp**  
- **Rule ID:** LOG-001  
- **Description:** Significant user actions in the HardcoreCheckoutFlow v3 must be logged with the acting user and a timestamp.  
- **Validation Logic / Conditions:**  
  - At minimum, the following actions must be logged:
    - Successful login (user `standard_user`).
    - Adding items to cart (e.g., `Sauce Labs Backpack`, `Sauce Labs Bike Light`).
    - Removing items from cart (e.g., `Sauce Labs Bike Light` removed).
    - Initiating checkout (clicking Checkout on `/cart.html`).
    - Submitting checkout information (Continue on `/checkout-step-one.html`).
    - Completing the order (Finish on `/checkout-step-two.html`).
    - Logging out (from `/checkout-complete.html`).  
  - Each log entry must include:
    - Actor identifier (e.g., `standard_user`).
    - Timestamp of the action.
    - Action type and relevant context (e.g., item name for cart actions).  
- **Impact on User Experience:**  
  - No direct UI impact, but supports troubleshooting, compliance, and audit trails.
  - Enables support teams to trace user journeys and resolve issues more effectively.

---

## 6. Overall Flow Integrity

### 6.1 End-to-End Flow Consistency  
**Rule 16 – Sequential Navigation Enforcement**  
- **Rule ID:** FLOW-001  
- **Description:** The user must follow the defined sequence of pages for the HardcoreCheckoutFlow v3, and each step depends on the successful completion of the previous step.  
- **Validation Logic / Conditions:**  
  - Valid sequence:
    1. Login → `/inventory.html`
    2. Add items → view cart (`/cart.html`)
    3. Modify cart (optional) → Checkout
    4. `/checkout-step-one.html` → enter required info → Continue
    5. `/checkout-step-two.html` → review → Finish
    6. `/checkout-complete.html` → Logout  
  - Direct access to later steps (e.g., `/checkout-step-two.html` or `/checkout-complete.html`) without completing prior steps must be prevented or redirected appropriately (e.g., back to login or the correct prior step).  
- **Impact on User Experience:**  
  - Ensures a predictable, guided checkout experience.
  - Prevents confusion from accessing pages out of order or with incomplete context.

---

This document defines the business rules governing the login, cart management, checkout, confirmation, and logout behavior for the HardcoreCheckoutFlow v3 scenario where the user logs into SauceDemo with `standard_user` / `secret_sauce`.