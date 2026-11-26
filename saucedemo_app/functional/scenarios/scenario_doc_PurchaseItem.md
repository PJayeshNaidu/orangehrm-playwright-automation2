# Scenario: User logs in with standard_user and secret_sauce, adds Sauce Labs Backpack to the shopping cart, navigates to the cart, clicks checkout, fills First Name John, Last Name Doe, Zip Code 12345, clicks continue, clicks finish, verifies confirmation message Thank you for your order!, and logs out.

## Overview

This scenario describes a complete purchase flow for the Feature: **PurchaseItem**, focusing on a single product (Sauce Labs Backpack) from login through order completion and logout. It covers the user’s journey from authentication, item selection, cart review, checkout information entry, order confirmation, and final logout.

The scope is limited to the standard user credentials (`standard_user` / `secret_sauce`), a single item in the cart, and the standard checkout steps across `/cart.html`, `/checkout-step-one.html`, `/checkout-step-two.html`, and `/checkout-complete.html`.

## High-level Steps

1. Log in using username `standard_user` and password `secret_sauce`.
2. Add **Sauce Labs Backpack** to the shopping cart.
3. Navigate to the cart page (`/cart.html`) and confirm the item is present.
4. Click **Checkout** on the cart page.
5. On `/checkout-step-one.html`, enter:
   - First Name: `John`
   - Last Name: `Doe`
   - Zip/Postal Code: `12345`
6. Click **Continue** to submit the checkout information form.
7. On `/checkout-step-two.html`, review the order overview and click **Finish**.
8. On `/checkout-complete.html`, verify the order completion state and confirmation message: `Thank you for your order!`.
9. Open the menu and log out from the application.

## Key Details / Notes

- **User credentials**
  - Username: `standard_user`
  - Password: `secret_sauce`
- **Product**
  - Item: **Sauce Labs Backpack**
  - Price displayed in cart and overview: `$29.99`
- **Cart page (`/cart.html`)**
  - Shows a cart item count indicator (`"1"`).
  - Displays columns: `QTY`, `Description`.
  - Displays item line: `Sauce Labs Backpack`, `$29.99`, and `Remove`.
  - Primary actions: **Continue Shopping**, **Checkout**.
- **Checkout Step One (`/checkout-step-one.html`)**
  - Page title text: `Checkout: Your Information`.
  - Input fields:
    - `firstname` (text)
    - `lastname` (text)
    - `postalcode` (text)
  - Primary action: `continue` (submit).
  - Additional control: `Cancel`.
- **Form submission**
  - After entering `John`, `Doe`, `12345`, the user clicks **Continue**.
  - The form is submitted and the user is navigated to `/checkout-step-two.html`.
- **Checkout Step Two (`/checkout-step-two.html`)**
  - Page title text: `Checkout: Overview`.
  - Displays:
    - Cart item count indicator (`"1"`).
    - `QTY`, `Description`.
    - `Sauce Labs Backpack`, `$29.99`.
    - `Payment Information:`, `SauceCard #31337`.
  - Primary action: **Finish**.
- **Order completion (`/checkout-complete.html`)**
  - Page title text: `Checkout: Complete!`.
  - Provides actions such as **Back Home** and `Generate PDF order`.
  - Confirmation message to verify: `Thank you for your order!`.
- **Logout**
  - The user clicks **Open Menu** on `/checkout-complete.html`.
  - Logout is performed from the menu (menu-level logout behavior is assumed as standard for this flow).
- **Branding / footer**
  - Footer text appears on checkout pages:
    - `© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy`.

## Relevant Excerpts

> Page: `/cart.html`  
> Visible text: `"Your Cart"`, `"QTY"`, `"Description"`, `"Sauce Labs Backpack"`, `"$29.99Remove"`, `"Continue ShoppingCheckout"`

> Page: `/checkout-step-one.html`  
> Visible text: `"Checkout: Your Information"`, `"Cancel"`, `© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy`

> Fields: `firstname` (text), `lastname` (text), `postalcode` (text), `continue` (submit)  
> Steps:  
> `Enter firstName: "John"`  
> `Enter lastName: "Doe"`  
> `Enter postalCode: "12345"`  
> `Click "Continue" input submit`  
> `Form submit`

> Page: `/checkout-step-two.html`  
> Visible text: `"Checkout: Overview"`, `"QTY"`, `"Description"`, `"Sauce Labs Backpack"`, `"$29.99"`, `"Payment Information:"`, `"SauceCard #31337"`

> Page: `/checkout-complete.html`  
> Visible text: `"Checkout: Complete!"`, `"Back HomeGenerate PDF order"`, `© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy`

> Scenario confirmation: verify confirmation message `Thank you for your order!`.

## See Also

- **App Flow**: [PurchaseItem App Flow](../app_flows/app_flow_PurchaseItem.md)
- **Business Rules**: [PurchaseItem Business Rules](../business_rules/business_rules_PurchaseItem.md)
- **Roles**: [PurchaseItem Roles](../roles/roles_PurchaseItem.md)