STANDARD_USER_CHECKOUT_ACTOR
- Can log into SauceDemo using username 'standard_user' and password 'secret_sauce' via / (login page)
- Can view products inventory page at /inventory.html after successful login
- Can add 'Sauce Labs Backpack' to cart from /inventory.html
- Can add 'Sauce Labs Bike Light' to cart from /inventory.html
- Can view cart page at /cart.html by clicking the shopping cart icon
- Can remove 'Sauce Labs Bike Light' from cart on /cart.html to update cart item state
- Can initiate checkout from /cart.html by clicking the Checkout button to navigate to /checkout-step-one.html
- Can enter checkout information (First Name 'Alex', Last Name 'Morgan', Postal Code '94103') on /checkout-step-one.html
- Can continue checkout flow from /checkout-step-one.html to /checkout-step-two.html by clicking Continue
- Can view checkout overview page at /checkout-step-two.html including order items and totals
- Can complete order by clicking Finish on /checkout-step-two.html to navigate to /checkout-complete.html
- Can view order confirmation page at /checkout-complete.html
- Can view confirmation message 'Thank you for your order!' on /checkout-complete.html
- Can open hamburger menu from any authenticated page
- Can log out from the hamburger menu to terminate the session and return to the login page
- Cannot access inventory, cart, or checkout pages before logging in
- Cannot complete checkout without providing required checkout information fields on /checkout-step-one.html
- Cannot modify product catalog (names, prices, or availability) on /inventory.html
- Cannot modify order confirmation content or message on /checkout-complete.html
- Cannot perform administrative actions such as user management, configuration changes, or backend data edits

STANDARD_USER_CHECKOUT_OBSERVER
- Can view login page at /
- Can view products inventory page at /inventory.html after the actor logs in (read-only observation)
- Can view cart page at /cart.html and observe cart item state updates (read-only)
- Can view checkout information page at /checkout-step-one.html and observe entered data (read-only)
- Can view checkout overview page at /checkout-step-two.html and observe order items and totals (read-only)
- Can view checkout complete page at /checkout-complete.html and observe confirmation message 'Thank you for your order!'
- Cannot log in or submit credentials
- Cannot add or remove items from the cart
- Cannot enter or modify checkout information
- Cannot click Continue or Finish to advance checkout steps
- Cannot log out or open the hamburger menu
- Cannot modify any page content, order data, or product data

```json
{
  "feature_name": "Standard User Checkout Flow on SauceDemo",
  "roles": [
    {
      "role_name": "STANDARD_USER_CHECKOUT_ACTOR",
      "endpoints": [
        "/",
        "/inventory.html",
        "/cart.html",
        "/checkout-step-one.html",
        "/checkout-step-two.html",
        "/checkout-complete.html"
      ],
      "pages": [
        "Login Page",
        "Products Inventory Page",
        "Shopping Cart Page",
        "Checkout Information Page",
        "Checkout Overview Page",
        "Checkout Complete Page"
      ],
      "capabilities_summary": "Can log in as 'standard_user', add specific products to cart, manage cart contents, complete checkout with provided customer data, verify confirmation message, and log out; cannot access protected pages before login, alter catalog or confirmation content, or perform administrative actions."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_OBSERVER",
      "endpoints": [
        "/",
        "/inventory.html",
        "/cart.html",
        "/checkout-step-one.html",
        "/checkout-step-two.html",
        "/checkout-complete.html"
      ],
      "pages": [
        "Login Page",
        "Products Inventory Page (view-only)",
        "Shopping Cart Page (view-only)",
        "Checkout Information Page (view-only)",
        "Checkout Overview Page (view-only)",
        "Checkout Complete Page (view-only)"
      ],
      "capabilities_summary": "Can view all pages in the standard user checkout flow in a read-only manner, observing cart state, checkout data, and confirmation message; cannot log in, modify cart or checkout data, advance the flow, or log out."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Standard user successful login and inventory access",
      "description": "Verify that logging in with username 'standard_user' and password 'secret_sauce' redirects the user to /inventory.html and displays the products inventory page."
    },
    {
      "id": "TC-002",
      "title": "Add items to cart from inventory page",
      "description": "Verify that the standard user can add 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' to the cart from /inventory.html and that the cart icon reflects the correct item count."
    },
    {
      "id": "TC-003",
      "title": "View cart and remove an item",
      "description": "Verify that the standard user can navigate to /cart.html, see both added items, remove 'Sauce Labs Bike Light', and observe the cart updating to show only 'Sauce Labs Backpack'."
    },
    {
      "id": "TC-004",
      "title": "Checkout information entry and continuation",
      "description": "Verify that from /cart.html the standard user can click Checkout, land on /checkout-step-one.html, enter First Name 'Alex', Last Name 'Morgan', Postal Code '94103', and proceed to /checkout-step-two.html by clicking Continue."
    },
    {
      "id": "TC-005",
      "title": "Checkout overview and order completion",
      "description": "Verify that on /checkout-step-two.html the standard user sees the correct order items and can click Finish to complete the order and navigate to /checkout-complete.html."
    },
    {
      "id": "TC-006",
      "title": "Order confirmation message display",
      "description": "Verify that /checkout-complete.html displays the confirmation message 'Thank you for your order!' after the order is finished."
    },
    {
      "id": "TC-007",
      "title": "Logout from hamburger menu",
      "description": "Verify that the standard user can open the hamburger menu from an authenticated page, click Logout, terminate the session, and be returned to the login page."
    }
  ],
  "acceptance_criteria": [
    "Logging in with 'standard_user' and 'secret_sauce' consistently redirects to the products inventory page at /inventory.html.",
    "From /inventory.html, the user can add 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' to the cart and see the cart icon count update accordingly.",
    "The cart page at /cart.html reflects the correct items added from inventory and updates immediately when 'Sauce Labs Bike Light' is removed.",
    "Clicking Checkout on /cart.html navigates to /checkout-step-one.html where First Name, Last Name, and Postal Code fields are required to proceed.",
    "Entering First Name 'Alex', Last Name 'Morgan', and Postal Code '94103' and clicking Continue navigates to /checkout-step-two.html without errors.",
    "The checkout overview page at /checkout-step-two.html lists the correct remaining item(s) and allows the user to complete the order by clicking Finish.",
    "After clicking Finish, the user is navigated to /checkout-complete.html and the message 'Thank you for your order!' is clearly displayed.",
    "The hamburger menu is available on authenticated pages and selecting Logout ends the session and returns the user to the login page, preventing access to inventory, cart, or checkout pages without re-authentication."
  ],
  "priority": "High"
}
```