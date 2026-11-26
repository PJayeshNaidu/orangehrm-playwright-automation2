# Scenario: User logs into SauceDemo with username 'standard_user' and password 'secret_sauce'.

## Overview

This scenario describes a complete HardcoreCheckoutFlow in the SauceDemo (Swag Labs) application, starting from user login and ending with order completion and logout. It focuses on a single-item checkout path where the user initially adds two products, validates cart state by removing one item, completes checkout with basic customer information, and then terminates the session.

The scope is limited to the standard web flow using the `standard_user` account, the `secret_sauce` password, and the default product inventory view. It covers page transitions, key user actions, and visible confirmations relevant to business and technical review.

---

## High-level Steps

1. User logs into SauceDemo with:
   - Username: `standard_user`
   - Password: `secret_sauce`
2. User is navigated to the Products inventory page (`/inventory.html`).
3. User adds **Sauce Labs Backpack** to the cart.
4. User adds **Sauce Labs Bike Light** to the cart.
5. User clicks the shopping cart icon (showing quantity `2`) to open the cart.
6. On the Cart page (`/cart.html`), user removes **Sauce Labs Bike Light**.
7. User clicks **Checkout**.
8. On the Checkout: Your Information page (`/checkout-step-one.html`), user enters:
   - First Name: `Alex`
   - Last Name: `Morgan`
   - Postal Code: `94103`
9. User clicks **Continue** to proceed.
10. On the Checkout: Overview page (`/checkout-step-two.html`), user verifies order items (including **Sauce Labs Backpack**) and clicks **Finish**.
11. User is navigated to the Checkout: Complete page (`/checkout-complete.html`) and verifies the order confirmation message.
12. User opens the hamburger menu (Open Menu) and selects **Logout** to terminate the session.

---

## Key Details / Notes

- **Login Credentials**
  - User account: `standard_user`
  - Password: `secret_sauce`
  - Login is completed via the **Login** submit action and form submission.

- **Inventory Page (`/inventory.html`)**
  - Page title: **Swag Labs**; section label: **Products**.
  - Sort control: `sort_products` dropdown with options including:
    - `Name (A to Z)`
    - `Name (Z to A)`
    - `Price (low to high)`
    - `Price (high to low)`
  - Relevant product:
    - **Sauce Labs Backpack** displayed with price `$29.99` and **Add to cart** button.
  - User adds two items via separate **Add to cart** clicks before opening the cart.
  - Cart icon displays quantity `2` prior to navigating to `/cart.html`.

- **Cart Page (`/cart.html`)**
  - Page label: **Your Cart**.
  - Columns: **QTY** and **Description**.
  - Visible item details include:
    - Quantity `1`
    - **Sauce Labs Backpack**
    - Price `$29.99`
    - **Remove** action.
  - User removes **Sauce Labs Bike Light** to validate cart state update; resulting cart shows one remaining item.
  - User initiates checkout via **Checkout** button.

- **Checkout: Your Information (`/checkout-step-one.html`)**
  - Fields:
    - `firstname` (text)
    - `lastname` (text)
    - `postalcode` (text)
    - `continue` (submit)
  - Page label: **Checkout: Your Information**.
  - User enters:
    - First Name: `Alex`
    - Last Name: `Morgan`
    - Postal Code: `94103`
  - User proceeds via **Continue** submit; form submission navigates to the overview step.

- **Checkout: Overview (`/checkout-step-two.html`)**
  - Page label: **Checkout: Overview**.
  - Displays:
    - **QTY** and **Description** for items.
    - **Sauce Labs Backpack** with price `$29.99`.
    - **Payment Information:** including `SauceCard #31337`.
  - User confirms the order contents and completes the purchase via **Finish** button.

- **Checkout: Complete (`/checkout-complete.html`)**
  - Page label: **Checkout: Complete!**
  - Provides options such as **Back Home** and **Generate PDF order**.
  - Footer text includes: `© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy`.
  - User verifies that the order completion state is reached (confirmation page displayed).

- **Session Termination**
  - The hamburger menu (Open Menu) is accessible on multiple pages.
  - Menu visible text includes:
    - **Open Menu**
    - **All Items**
    - **About**
    - **Logout**
    - **Reset App State**
    - **Close Menu**
  - User clicks **Open Menu** and then **Logout** to end the session after order completion.

---

## Relevant Excerpts

> "Swag Labs"  
> "Products"  
> "Name (A to Z)Name (A to Z)Name (Z to A)Price (low to high)Price (high to low)"

> "Sauce Labs Backpack"  
> "$29.99Add to cart"  
> "$29.99"

> "Your Cart"  
> "QTY" "Description"  
> "1" "Sauce Labs Backpack" "$29.99Remove"

> "Checkout: Your Information"  
> "Cancel"  
> "© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy"

> "Checkout: Overview"  
> "QTY" "Description"  
> "Sauce Labs Backpack" "$29.99"  
> "Payment Information:" "SauceCard #31337"

> "Checkout: Complete!"  
> "Back HomeGenerate PDF order"  
> "© 2026 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy"

> "Open Menu"  
> "All ItemsDynamic CatalogAboutLogoutReset App State"  
> "Close Menu"

---

## See Also

- **App Flow – HardcoreCheckoutFlow**  
  `../app_flows/app_flow_HardcoreCheckoutFlow.md`

- **Business Rules – HardcoreCheckoutFlow**  
  `../business_rules/business_rules_HardcoreCheckoutFlow.md`

- **Roles – HardcoreCheckoutFlow**  
  `../roles/roles_HardcoreCheckoutFlow.md`