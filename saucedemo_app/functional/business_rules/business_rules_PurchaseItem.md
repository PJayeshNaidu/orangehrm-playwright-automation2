# Business Rules Document  
**Feature:** PurchaseItem – Single Item Checkout (Sauce Labs Backpack)  
**Scenario:** User logs in with `standard_user` / `secret_sauce`, adds Sauce Labs Backpack to the cart, proceeds through checkout with First Name `John`, Last Name `Doe`, Zip Code `12345`, completes the order, verifies the confirmation message “Thank you for your order!”, and logs out.  
**Global Constraint:** Significant actions must be logged with actor and timestamp.

---

## 1. Authentication & Session Management

### 1. User Login Credentials

**Rule 1**  
**Rule ID:** AUTH-001  
**Description:** The user must authenticate using the username `standard_user` and password `secret_sauce` to access the purchase flow.  
**Validation Logic / Conditions:**
- Input fields:
  - Username: required, non-empty.
  - Password: required, non-empty.
- Authentication succeeds only when:
  - `username == "standard_user"` AND  
  - `password == "secret_sauce"`.
- On failed authentication:
  - Access to product listing and cart is denied.
  - User remains on or is returned to the login page with an appropriate error message (e.g., invalid credentials).  
**Impact on User Experience:**
- Ensures only authorized users can initiate a purchase.
- Incorrect credentials prevent progress to product selection and checkout.

---

**Rule 2**  
**Rule ID:** AUTH-002  
**Description:** A valid authenticated session must exist before the user can add items to the cart or access the cart and checkout pages.  
**Validation Logic / Conditions:**
- Before accessing:
  - Product listing page,
  - Cart page (`/cart.html`),
  - Checkout pages (`/checkout-step-one.html`, `/checkout-step-two.html`, `/checkout-complete.html`),
  the system verifies that:
  - A current session is active, and
  - The session is associated with `standard_user`.
- If no valid session:
  - User is redirected to the login page.
  - No cart or checkout operations are allowed.  
**Impact on User Experience:**
- Prevents unauthorized access to cart and checkout.
- Users may be redirected to login if their session expires or is invalid.

---

**Rule 3**  
**Rule ID:** AUTH-003  
**Description:** The user must be able to log out, terminating the authenticated session and preventing further actions without re-authentication.  
**Validation Logic / Conditions:**
- Logout action:
  - Invalidates the current session.
  - Clears user-specific state (e.g., session-bound cart visibility).
- After logout:
  - Access to cart and checkout pages requires re-login.
  - User is redirected to a non-authenticated page (e.g., login).  
**Impact on User Experience:**
- Provides a clear end to the session.
- Protects user account and purchase history from unauthorized use after logout.

---

## 2. Product Selection & Cart Management

### 2. Adding Sauce Labs Backpack to Cart

**Rule 4**  
**Rule ID:** CART-001  
**Description:** The user must be able to add the “Sauce Labs Backpack” product to the shopping cart while authenticated as `standard_user`.  
**Validation Logic / Conditions:**
- Preconditions:
  - User is logged in as `standard_user`.
  - Product “Sauce Labs Backpack” is available and visible in the product listing.
- When the user selects “Add to cart” for Sauce Labs Backpack:
  - The item is added to the user’s cart.
  - The cart item count increments by 1.
- Postconditions:
  - Cart icon displays quantity `1`.
  - Cart page (`/cart.html`) lists “Sauce Labs Backpack” with:
    - QTY: 1
    - Description: “Sauce Labs Backpack”
    - Price: `$29.99` (as displayed in the scenario).  
**Impact on User Experience:**
- Confirms visually that the item is added via the cart count and cart listing.
- Ensures the user knows exactly which item and quantity will be purchased.

---

**Rule 5**  
**Rule ID:** CART-002  
**Description:** The cart page must accurately display the items and quantities currently in the cart, including Sauce Labs Backpack.  
**Validation Logic / Conditions:**
- When navigating to `/cart.html`:
  - The cart shows:
    - Header: “Your Cart”.
    - Columns: “QTY” and “Description”.
    - Item row for “Sauce Labs Backpack” with:
      - QTY: 1
      - Price: `$29.99`.
- If the cart is empty:
  - No items are listed.
  - Checkout action should be disabled or not available.  
**Impact on User Experience:**
- Provides transparency about what will be purchased.
- Reduces risk of accidental or incorrect orders.

---

**Rule 6**  
**Rule ID:** CART-003  
**Description:** The user must be able to navigate from the cart page to the checkout process via the “Checkout” action.  
**Validation Logic / Conditions:**
- On `/cart.html`, when the user clicks “Checkout”:
  - System validates that:
    - At least one item exists in the cart (e.g., Sauce Labs Backpack).
  - If valid:
    - User is navigated to `/checkout-step-one.html`.
  - If no items:
    - Navigation to checkout is blocked or an error message is displayed.  
**Impact on User Experience:**
- Ensures users cannot start checkout with an empty cart.
- Provides a clear, single entry point into the checkout flow.

---

## 3. Checkout – Customer Information (Step One)

### 3. Customer Information Form

**Rule 7**  
**Rule ID:** CHK1-001  
**Description:** The checkout information form (First Name, Last Name, Zip/Postal Code) must be presented on `/checkout-step-one.html` before proceeding.  
**Validation Logic / Conditions:**
- On navigation to `/checkout-step-one.html`:
  - Page displays:
    - Title: “Checkout: Your Information”.
    - Input fields:
      - `firstname` (text)
      - `lastname` (text)
      - `postalcode` (text)
    - Actions:
      - “Continue” (submit)
      - “Cancel” (optional navigation back to cart or previous page).  
**Impact on User Experience:**
- Provides a clear step for entering required customer information.
- Sets expectations that this information is needed to complete the order.

---

**Rule 8**  
**Rule ID:** CHK1-002  
**Description:** First Name is a required text field and must be provided before the user can continue.  
**Validation Logic / Conditions:**
- Field: `firstname`
  - Required: must not be empty.
  - Type: text (accepts alphabetic characters; scenario uses “John”).
- On “Continue”:
  - If `firstname` is empty:
    - Form submission fails.
    - User remains on `/checkout-step-one.html`.
    - An error message is displayed indicating First Name is required.
  - If `firstname` is non-empty:
    - Validation passes for this field.  
**Impact on User Experience:**
- Prevents incomplete customer records.
- User receives immediate feedback if First Name is missing.

---

**Rule 9**  
**Rule ID:** CHK1-003  
**Description:** Last Name is a required text field and must be provided before the user can continue.  
**Validation Logic / Conditions:**
- Field: `lastname`
  - Required: must not be empty.
  - Type: text (scenario uses “Doe”).
- On “Continue”:
  - If `lastname` is empty:
    - Form submission fails.
    - User remains on `/checkout-step-one.html`.
    - An error message is displayed indicating Last Name is required.
  - If `lastname` is non-empty:
    - Validation passes for this field.  
**Impact on User Experience:**
- Ensures customer identity is sufficiently captured.
- Reduces errors in order records and downstream processes.

---

**Rule 10**  
**Rule ID:** CHK1-004  
**Description:** Zip/Postal Code is a required field and must be provided before the user can continue.  
**Validation Logic / Conditions:**
- Field: `postalcode`
  - Required: must not be empty.
  - Type: text (scenario uses “12345”).
- On “Continue”:
  - If `postalcode` is empty:
    - Form submission fails.
    - User remains on `/checkout-step-one.html`.
    - An error message is displayed indicating Zip/Postal Code is required.
  - If `postalcode` is non-empty:
    - Validation passes for this field.
- Optional (inferred) constraints:
  - Basic format validation may be applied (e.g., numeric characters only), but scenario confirms acceptance of “12345”.  
**Impact on User Experience:**
- Ensures location-related information is captured for the order.
- Prevents progression with incomplete address data.

---

**Rule 11**  
**Rule ID:** CHK1-005  
**Description:** The “Continue” action submits the customer information form and, upon successful validation, advances the user to the checkout overview.  
**Validation Logic / Conditions:**
- On clicking “Continue”:
  - System validates:
    - `firstname` is non-empty.
    - `lastname` is non-empty.
    - `postalcode` is non-empty (and optionally correctly formatted).
  - If all validations pass:
    - Form is submitted.
    - User is navigated to `/checkout-step-two.html`.
  - If any validation fails:
    - User remains on `/checkout-step-one.html`.
    - Relevant error messages are displayed.  
**Impact on User Experience:**
- Provides a clear progression from information entry to order review.
- Prevents users from reaching the overview with incomplete data.

---

## 4. Checkout – Order Overview (Step Two)

### 4. Order Review & Confirmation

**Rule 12**  
**Rule ID:** CHK2-001  
**Description:** The checkout overview page must display a summary of the order, including the Sauce Labs Backpack item and payment information, before the user can finish the purchase.  
**Validation Logic / Conditions:**
- On navigation to `/checkout-step-two.html`:
  - Page displays:
    - Title: “Checkout: Overview”.
    - Cart summary:
      - QTY: 1
      - Description: “Sauce Labs Backpack”
      - Price: `$29.99`.
    - Payment information section:
      - Label: “Payment Information:”
      - Example value: “SauceCard #31337” (as shown in scenario).
- If no items are present (unexpected state):
  - System should prevent completion and may redirect back to cart or show an error.  
**Impact on User Experience:**
- Allows the user to verify item, quantity, and price before finalizing.
- Reduces risk of incorrect or unintended purchases.

---

**Rule 13**  
**Rule ID:** CHK2-002  
**Description:** The “Finish” action finalizes the order only when a valid order overview is present.  
**Validation Logic / Conditions:**
- Preconditions:
  - User is on `/checkout-step-two.html`.
  - At least one item (Sauce Labs Backpack) is present in the order summary.
- On clicking “Finish”:
  - System confirms:
    - Order data is complete (customer info, items, payment info).
  - If valid:
    - Order is finalized.
    - User is navigated to `/checkout-complete.html`.
  - If invalid (e.g., missing order data):
    - Completion is blocked.
    - User is informed of the issue and may be redirected to the appropriate step.  
**Impact on User Experience:**
- Provides a clear final action to complete the purchase.
- Ensures that only coherent, complete orders are processed.

---

## 5. Order Completion & Confirmation

### 5. Confirmation Page & Message

**Rule 14**  
**Rule ID:** CONF-001  
**Description:** After a successful order completion, the user must be redirected to the order completion page.  
**Validation Logic / Conditions:**
- On successful execution of “Finish”:
  - User is navigated to `/checkout-complete.html`.
  - Page displays:
    - Title: “Checkout: Complete!”.
    - Additional actions such as “Back Home” or “Generate PDF order” (as visible in the scenario).  
**Impact on User Experience:**
- Provides a clear indication that the checkout process has concluded.
- Offers post-purchase navigation options (e.g., back to home).

---

**Rule 15**  
**Rule ID:** CONF-002  
**Description:** The system must display a confirmation message indicating that the order has been successfully placed, and the user must be able to verify this message.  
**Validation Logic / Conditions:**
- On `/checkout-complete.html`:
  - A confirmation message is present and must include the text:
    - “Thank you for your order!”
  - Verification:
    - The user (or automated test) checks that this exact message is visible.
- If the message is not present:
  - The order completion state is ambiguous.
  - The system should treat this as a failure in confirmation display and may log an error.  
**Impact on User Experience:**
- Provides explicit reassurance that the order was successfully placed.
- Serves as a key verification point for both users and automated tests.

---

## 6. Navigation & Flow Integrity

### 6. Flow Sequence & Page Access

**Rule 16**  
**Rule ID:** FLOW-001  
**Description:** The checkout flow must follow the defined sequence: Cart → Checkout Step One → Checkout Step Two → Checkout Complete.  
**Validation Logic / Conditions:**
- Valid sequence:
  1. `/cart.html`
  2. `/checkout-step-one.html`
  3. `/checkout-step-two.html`
  4. `/checkout-complete.html`
- Direct access to later steps without completing prior steps should be prevented:
  - Accessing `/checkout-step-one.html` requires:
    - Authenticated session.
    - Non-empty cart.
  - Accessing `/checkout-step-two.html` requires:
    - Successful submission of customer information.
  - Accessing `/checkout-complete.html` requires:
    - Successful completion of “Finish” on the overview page.  
**Impact on User Experience:**
- Ensures a consistent, predictable checkout journey.
- Prevents confusing states where users see later steps without having completed earlier ones.

---

**Rule 17**  
**Rule ID:** FLOW-002  
**Description:** The user must be able to open the main navigation menu (“Open Menu”) from the cart, checkout, and completion pages to access actions such as logout.  
**Validation Logic / Conditions:**
- On `/cart.html`, `/checkout-step-one.html`, `/checkout-step-two.html`, and `/checkout-complete.html`:
  - An “Open Menu” control is visible.
  - Clicking “Open Menu” reveals navigation options, including logout.
- On `/checkout-complete.html`:
  - Clicking “Open Menu” is a valid action and should not disrupt the completed order state.  
**Impact on User Experience:**
- Provides consistent navigation across all stages of the purchase.
- Allows users to log out or navigate away at any point.

---

## 7. Logging & Audit Requirements

### 7. Logging Significant Actions

**Rule 18**  
**Rule ID:** LOG-001  
**Description:** All significant actions in the purchase flow must be logged with actor and timestamp.  
**Validation Logic / Conditions:**
- For each significant action, the system records:
  - Actor: `standard_user` (or the authenticated username).
  - Timestamp: date and time of the action.
  - Action type and relevant context (e.g., page, item, outcome).
- Significant actions include at minimum:
  1. Successful login.
  2. Adding “Sauce Labs Backpack” to the cart.
  3. Navigating to `/cart.html`.
  4. Initiating checkout (clicking “Checkout”).
  5. Submitting customer information (clicking “Continue” on `/checkout-step-one.html`).
  6. Navigating to `/checkout-step-two.html`.
  7. Finalizing the order (clicking “Finish”).
  8. Navigating to `/checkout-complete.html`.
  9. Displaying/confirming the message “Thank you for your order!”.
  10. Logout action.  
**Impact on User Experience:**
- Logging is transparent to the user (no additional steps required).
- Supports auditability, troubleshooting, and compliance without altering the visible flow.

---

**Rule 19**  
**Rule ID:** LOG-002  
**Description:** Failed or blocked actions in the purchase flow must also be logged with actor and timestamp.  
**Validation Logic / Conditions:**
- For any failed or blocked action (e.g., invalid login, missing required fields, attempt to access checkout without items):
  - Log entry includes:
    - Actor (if known; otherwise, anonymous or session identifier).
    - Timestamp.
    - Reason for failure (e.g., “missing postalcode”, “empty cart at checkout attempt”).
- Logging must not expose sensitive data (e.g., full payment details).  
**Impact on User Experience:**
- Users may see error messages, but logging itself is invisible.
- Improves system reliability and support by providing traceability for issues.

---

## 8. User Experience & Consistency

### 8. Visual and Content Consistency

**Rule 20**  
**Rule ID:** UX-001  
**Description:** Key page titles and labels must remain consistent throughout the flow to avoid user confusion.  
**Validation Logic / Conditions:**
- `/cart.html`:
  - Displays “Your Cart”.
- `/checkout-step-one.html`:
  - Displays “Checkout: Your Information”.
- `/checkout-step-two.html`:
  - Displays “Checkout: Overview”.
- `/checkout-complete.html`:
  - Displays “Checkout: Complete!”.  
**Impact on User Experience:**
- Reinforces the user’s understanding of their current step.
- Reduces cognitive load and navigation errors.

---

**Rule 21**  
**Rule ID:** UX-002  
**Description:** The cart item count indicator must accurately reflect the number of items in the cart across all relevant pages.  
**Validation Logic / Conditions:**
- After adding Sauce Labs Backpack:
  - Cart indicator shows `1` on:
    - Product listing page.
    - `/cart.html`.
    - `/checkout-step-one.html`.
    - `/checkout-step-two.html`.
    - `/checkout-complete.html` (if displayed).
- If items are removed (not in this scenario), the count updates accordingly.  
**Impact on User Experience:**
- Provides a quick, consistent visual confirmation of cart contents.
- Helps users maintain confidence in the system’s accuracy.

---

## 9. Scenario-Specific Acceptance Criteria

### 9. End-to-End Flow for the Given Scenario

**Rule 22**  
**Rule ID:** SCEN-001  
**Description:** For the specific scenario, the system must support the complete end-to-end flow from login to logout with the exact data provided.  
**Validation Logic / Conditions:**
- Given:
  - Username: `standard_user`
  - Password: `secret_sauce`
  - Item: “Sauce Labs Backpack”
  - First Name: `John`
  - Last Name: `Doe`
  - Zip Code: `12345`
- When:
  1. User logs in.
  2. Adds Sauce Labs Backpack to the cart.
  3. Navigates to `/cart.html`.
  4. Clicks “Checkout”.
  5. On `/checkout-step-one.html`, enters:
     - First Name: John
     - Last Name: Doe
     - Zip Code: 12345
     and clicks “Continue”.
  6. On `/checkout-step-two.html`, clicks “Finish”.
  7. On `/checkout-complete.html`, verifies the confirmation message “Thank you for your order!”.
  8. Opens the menu and logs out.
- Then:
  - Each step completes successfully without error.
  - The confirmation message is displayed as specified.
  - All significant actions are logged with actor and timestamp.  
**Impact on User Experience:**
- Provides a smooth, error-free purchase experience for the described scenario.
- Serves as a baseline acceptance test for the PurchaseItem feature.