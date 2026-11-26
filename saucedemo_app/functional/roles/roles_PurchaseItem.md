STANDARD_CHECKOUT_USER
- Can authenticate with username standard_user and password secret_sauce via login endpoint
- Can view the product listing page containing Sauce Labs Backpack
- Can view the product detail page for Sauce Labs Backpack
- Can add Sauce Labs Backpack to the shopping cart from the product listing or detail page
- Can view the shopping cart page and see items currently in the cart
- Can initiate checkout from the shopping cart page
- Can view and fill the checkout information page (First Name John, Last Name Doe, Zip Code 12345)
- Can submit checkout information and proceed to the order overview page
- Can view the order overview page summarizing the pending order
- Can finish the checkout flow and place the order from the order overview page
- Can view the order confirmation page and confirmation message "Thank you for your order!"
- Can log out from any page in the flow
- Cannot modify product catalog or pricing from any page in this flow
- Cannot complete checkout without providing First Name, Last Name, and Zip Code
- Cannot add items other than Sauce Labs Backpack within this scoped scenario
- Cannot modify or cancel the order after clicking finish within this scoped scenario

CHECKOUT_VIEW_ONLY_USER
- Can authenticate with username standard_user and password secret_sauce via login endpoint
- Can view the product listing page containing Sauce Labs Backpack
- Can view the product detail page for Sauce Labs Backpack
- Can view the shopping cart page and see items currently in the cart
- Can view the checkout information page and any prefilled customer data
- Can view the order overview page summarizing the pending order
- Can view the order confirmation page and confirmation message "Thank you for your order!" if an order has been completed
- Can log out from any page in the flow
- Cannot add Sauce Labs Backpack or any item to the shopping cart
- Cannot edit or submit checkout information fields (First Name, Last Name, Zip Code)
- Cannot proceed from checkout information to order overview
- Cannot finish checkout or place an order
- Cannot modify product catalog or pricing from any page in this flow

```json
{
  "feature_name": "Standard User Backpack Checkout Flow",
  "roles": [
    {
      "role_name": "STANDARD_CHECKOUT_USER",
      "endpoints": [
        "POST /login",
        "GET /inventory",
        "GET /inventory/item/{id}",
        "POST /cart/items",
        "GET /cart",
        "POST /checkout/start",
        "GET /checkout/info",
        "POST /checkout/info",
        "GET /checkout/overview",
        "POST /checkout/finish",
        "GET /checkout/complete",
        "POST /logout"
      ],
      "pages": [
        "Login Page",
        "Product Listing Page",
        "Product Detail Page (Sauce Labs Backpack)",
        "Shopping Cart Page",
        "Checkout Information Page",
        "Checkout Overview Page",
        "Order Confirmation Page",
        "Logout Destination Page"
      ],
      "capabilities_summary": "Can log in as standard_user, view products, add Sauce Labs Backpack to cart, navigate to cart, start checkout, enter First Name John, Last Name Doe, Zip Code 12345, continue to overview, finish checkout, verify 'Thank you for your order!' confirmation, and log out; cannot modify catalog, skip required checkout fields, add other items, or alter the order after finishing within this scenario."
    },
    {
      "role_name": "CHECKOUT_VIEW_ONLY_USER",
      "endpoints": [
        "POST /login",
        "GET /inventory",
        "GET /inventory/item/{id}",
        "GET /cart",
        "GET /checkout/info",
        "GET /checkout/overview",
        "GET /checkout/complete",
        "POST /logout"
      ],
      "pages": [
        "Login Page",
        "Product Listing Page",
        "Product Detail Page (Sauce Labs Backpack)",
        "Shopping Cart Page",
        "Checkout Information Page (view-only)",
        "Checkout Overview Page (view-only)",
        "Order Confirmation Page (view-only)",
        "Logout Destination Page"
      ],
      "capabilities_summary": "Can log in as standard_user, view products, cart, checkout information, overview, and confirmation pages, and log out; cannot add items to cart, edit or submit checkout information, proceed through checkout steps, or finish an order."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Standard user completes backpack checkout successfully",
      "description": "Verify that a STANDARD_CHECKOUT_USER can log in with standard_user/secret_sauce, add Sauce Labs Backpack to the cart, navigate to the cart, start checkout, enter First Name John, Last Name Doe, Zip Code 12345, continue, finish checkout, see the confirmation message 'Thank you for your order!', and log out."
    },
    {
      "id": "TC-002",
      "title": "View-only user cannot modify checkout flow",
      "description": "Verify that a CHECKOUT_VIEW_ONLY_USER can log in and view product, cart, checkout, and confirmation pages but cannot add items to the cart, edit checkout information, proceed to finish checkout, or place an order."
    }
  ],
  "acceptance_criteria": [
    "STANDARD_CHECKOUT_USER can authenticate with standard_user/secret_sauce and reach the product listing page.",
    "STANDARD_CHECKOUT_USER can add Sauce Labs Backpack to the cart and see it listed on the shopping cart page.",
    "STANDARD_CHECKOUT_USER can initiate checkout from the cart and is required to provide First Name, Last Name, and Zip Code.",
    "STANDARD_CHECKOUT_USER can proceed from checkout information to overview and then finish the order.",
    "After finishing, STANDARD_CHECKOUT_USER sees the confirmation message 'Thank you for your order!'.",
    "STANDARD_CHECKOUT_USER can log out successfully after order completion.",
    "CHECKOUT_VIEW_ONLY_USER can access and view the same pages but cannot add items, submit checkout information, or finish checkout.",
    "No role in this feature can modify product catalog or pricing within the described flow."
  ],
  "priority": "High"
}
```