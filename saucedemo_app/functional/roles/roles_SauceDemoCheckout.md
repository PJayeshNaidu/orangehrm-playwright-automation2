STANDARD_USER_AUTHENTICATED
- Can submit login request with username "standard_user" and password "secret_sauce" via /login endpoint
- Can view login success state and be redirected to the products inventory page (/inventory.html)
- Cannot access authenticated pages without successful login
- Cannot log in with invalid credentials or as other usernames using this role definition

STANDARD_USER_INVENTORY
- Can view products inventory page (/inventory.html)
- Can view product details such as name, price, and description
- Can add items to the shopping cart via "Add to cart" controls on the inventory page
- Can remove items from the shopping cart via "Remove" controls on the inventory page
- Can view cart item count indicator in the header
- Cannot modify product definitions, prices, or inventory metadata
- Cannot access admin or configuration pages from inventory

STANDARD_USER_CART
- Can navigate to the cart page (/cart.html) by clicking the cart icon
- Can view items currently in the shopping cart, including names, quantities, and prices
- Can update cart items by removing items from the cart page
- Can continue shopping by clicking "Continue Shopping" to return to the products inventory page
- Can initiate checkout by clicking the "Checkout" button on the cart page
- Cannot modify product catalog or pricing from the cart page
- Cannot apply discounts, coupons, or promotions from the cart page

STANDARD_USER_CHECKOUT_INFO
- Can view checkout information page (/checkout-step-one.html)
- Can enter First Name "aron" into the first name field
- Can enter Last Name "micheal" into the last name field
- Can enter Postal Code "12345" into the postal code field
- Can submit checkout information by clicking "Continue" to proceed to the checkout overview page
- Cannot proceed without required checkout information fields being populated
- Cannot modify system validation rules for checkout information

STANDARD_USER_CHECKOUT_OVERVIEW
- Can view checkout overview page (/checkout-step-two.html)
- Can view order items, quantities, and pricing summary before finalizing
- Can verify that the items in the overview match the items added to the cart
- Can finalize the order by clicking the "Finish" button
- Cannot modify item prices, taxes, or totals on the overview page
- Cannot add or remove items directly from the overview page

STANDARD_USER_CHECKOUT_COMPLETE
- Can view checkout completion and confirmation page (/checkout-complete.html)
- Can verify that the order has been successfully completed
- Can view confirmation messaging and any completion details presented
- Cannot modify order status or historical order records from the confirmation page
- Cannot reopen or edit the completed order from the confirmation page

STANDARD_USER_SESSION_NAVIGATION
- Can open the application menu (e.g., burger menu) from any accessible page
- Can navigate to allowed pages via menu options (e.g., inventory, about, logout where applicable)
- Can log out of SauceDemo by selecting the "Logout" option in the menu
- Can terminate the authenticated session and return to the login page after logout
- Cannot access authenticated pages after logout
- Cannot modify menu configuration or available navigation options

```json
{
  "feature_name": "Standard User Checkout Flow with Login and Logout",
  "roles": [
    {
      "role_name": "STANDARD_USER_AUTHENTICATED",
      "endpoints": [
        "/",
        "/login",
        "/inventory.html"
      ],
      "pages": [
        "Login Page",
        "Products Inventory Page (post-login redirect)"
      ],
      "capabilities_summary": "Handles authentication for standard_user using secret_sauce and grants access to inventory upon successful login."
    },
    {
      "role_name": "STANDARD_USER_INVENTORY",
      "endpoints": [
        "/inventory.html"
      ],
      "pages": [
        "Products Inventory Page"
      ],
      "capabilities_summary": "Allows viewing product inventory and managing cart items from the inventory page without modifying product catalog."
    },
    {
      "role_name": "STANDARD_USER_CART",
      "endpoints": [
        "/cart.html"
      ],
      "pages": [
        "Shopping Cart Page"
      ],
      "capabilities_summary": "Enables viewing and updating cart contents, continuing shopping, and initiating checkout from the cart page."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_INFO",
      "endpoints": [
        "/checkout-step-one.html"
      ],
      "pages": [
        "Checkout Information Page"
      ],
      "capabilities_summary": "Supports entering and submitting customer information (first name, last name, postal code) required to proceed with checkout."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_OVERVIEW",
      "endpoints": [
        "/checkout-step-two.html"
      ],
      "pages": [
        "Checkout Overview Page"
      ],
      "capabilities_summary": "Allows reviewing order items and totals and finalizing the order via the Finish action without altering pricing."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_COMPLETE",
      "endpoints": [
        "/checkout-complete.html"
      ],
      "pages": [
        "Checkout Complete / Confirmation Page"
      ],
      "capabilities_summary": "Provides visibility into order completion and confirmation details without permitting changes to the completed order."
    },
    {
      "role_name": "STANDARD_USER_SESSION_NAVIGATION",
      "endpoints": [
        "/inventory.html",
        "/cart.html",
        "/checkout-step-one.html",
        "/checkout-step-two.html",
        "/checkout-complete.html",
        "/logout"
      ],
      "pages": [
        "Global Application Menu",
        "Login Page (post-logout)"
      ],
      "capabilities_summary": "Controls navigation via the application menu and supports logging out to terminate the session and return to the login page."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Successful login with standard_user and redirect to inventory",
      "description": "Verify that entering username 'standard_user' and password 'secret_sauce' logs the user in and redirects to the products inventory page."
    },
    {
      "id": "TC-002",
      "title": "Add and update items in cart from inventory and cart pages",
      "description": "Verify that the user can add items to the cart from the inventory page, view them in the cart page, remove items, and continue shopping."
    },
    {
      "id": "TC-003",
      "title": "Complete checkout with valid customer information",
      "description": "Verify that the user can proceed from cart to checkout information, enter First Name 'aron', Last Name 'micheal', Postal Code '12345', continue to overview, verify items, finish checkout, and see confirmation."
    },
    {
      "id": "TC-004",
      "title": "Logout via menu and session termination",
      "description": "Verify that the user can open the menu, select logout, be returned to the login page, and is prevented from accessing authenticated pages afterward."
    }
  ],
  "acceptance_criteria": [
    "User logging in with username 'standard_user' and password 'secret_sauce' is successfully authenticated and redirected to the products inventory page.",
    "User can add items to the cart from the inventory page, see accurate cart counts, and update cart contents from the cart page.",
    "User can navigate from cart to checkout information, enter required fields (First Name 'aron', Last Name 'micheal', Postal Code '12345'), and proceed only when all required fields are valid.",
    "User can review order details on the checkout overview page and complete the order by clicking Finish, resulting in a visible checkout completion confirmation.",
    "After logout via the menu, the user is returned to the login page and cannot access inventory, cart, or checkout pages without re-authenticating."
  ],
  "priority": "High"
}
```