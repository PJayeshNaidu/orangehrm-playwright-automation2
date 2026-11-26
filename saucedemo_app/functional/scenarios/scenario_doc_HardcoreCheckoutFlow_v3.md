# Scenario: User logs into SauceDemo with username 'standard_user' and password 'secret_sauce'.

## Overview

This scenario describes a complete end-to-end checkout flow in the SauceDemo application using the `standard_user` account. The user logs in, adds specific products to the cart, adjusts cart contents, completes checkout with defined customer details, verifies the order confirmation, and logs out.

The scope of this scenario aligns with the **HardcoreCheckoutFlow v3** feature and focuses on validating cart state updates, checkout data entry, order completion, and session termination.

---

## High-level Steps

1. Navigate to the SauceDemo login page.
2. Log in with:
   - Username: `standard_user`
   - Password: `secret_sauce`
3. On the Products Inventory page (`/inventory.html`):
   - Add **Sauce Labs Backpack** to the cart.
   - Add **Sauce Labs Bike Light** to the cart.
   - Open the cart by clicking the shopping cart icon (showing item count `2`).
4. On the Cart page (`/cart.html`):
   - Remove **Sauce Labs Bike Light**.
   - Confirm the cart updates to reflect the remaining item(s).
   - Click **Checkout**.
5. On the Checkout: Your Information page (`/checkout-step-one.html`):
   - Enter:
     - First Name: `Alex`
     - Last Name: `Morgan`
     - Postal Code: `94103`
   - Click **Continue**.
6. On the Checkout Overview page (`/checkout-step-two.html`):
   - Verify the order items.
   - Click **Finish**.
7. On the Checkout Complete page (`/checkout-complete.html`):
   - Verify the confirmation message: **"Thank you for your order!"**.
8. Open the application menu (hamburger menu) and select **Logout** to terminate the session.

---

## Key Details / Notes

- **Authentication**
  - The scenario uses the `standard_user` account with password `secret_sauce`.
  - Successful login redirects to `/inventory.html`.

- **Cart Operations**
  - Both **Sauce Labs Backpack** and **Sauce Labs Bike Light** are added from the inventory page.
  - The cart icon displays the count `2` before navigating to `/cart.html`.
  - On `/cart.html`, the **Remove** action is applied to **Sauce Labs Bike Light** to validate cart state updates.

- **Checkout Data**
  - The checkout information page is `/checkout-step-one.html`.
  - The scenario business data specifies:
    - First Name: `Alex`
    - Last Name: `Morgan`
    - Postal Code: `94103`
  - The recorded flow shows the same postal code (`94103`) with different sample names; for this scenario, **Alex Morgan** is the canonical test identity.

- **Navigation and Form Submission**
  - Login and checkout information steps involve explicit **form submit** actions after clicking the respective submit buttons.
  - Page transitions:
    - `/inventory.html` → `/cart.html` → `/checkout-step-one.html` → `/checkout-step-two.html` → `/checkout-complete.html`.

- **Order Completion**
  - The **Finish** button on `/checkout-step-two.html` completes the order.
  - The confirmation page `/checkout-complete.html` must display the message: **"Thank you for your order!"`.

- **Session Termination**
  - The hamburger menu (**Open Menu** button) is used to access the **Logout** option.
  - Logout is required to ensure the session is cleanly terminated at the end of the flow.

---

## Relevant Excerpts

> Page: `/inventory.html`  
> 1. Click "Login" input submit  
> 2. Form submit  
> 3. Click "Add to cart" button  
> 4. Click "Add to cart" button  
> 5. Click "2" a

> Page: `/cart.html`  
> 6. Navigated to `/cart.html`  
> 7. Click "Remove" button  
> 8. Click "Checkout" button

> Page: `/checkout-step-one.html`  
> 9. Navigated to `/checkout-step-one.html`  
> 10. Enter firstName  
> 11. Enter lastName  
> 12. Enter postalCode: "94103"  
> 13. Click "Continue" input submit  
> 14. Form submit

> Page: `/checkout-step-two.html`  
> 15. Navigated to `/checkout-step-two.html`  
> 16. Click "Finish" button

> Page: `/checkout-complete.html`  
> 17. Navigated to `/checkout-complete.html`  
> 18. Click "Open Menu" button

---

## See Also

- **App Flow**:  
  `../app_flows/app_flow_HardcoreCheckoutFlow_v3.md`

- **Business Rules**:  
  `../business_rules/business_rules_HardcoreCheckoutFlow_v3.md`

- **Roles**:  
  `../roles/roles_HardcoreCheckoutFlow_v3.md`