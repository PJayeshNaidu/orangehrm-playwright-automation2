STANDARD_USER_AUTHENTICATED
- Can authenticate to SauceDemo using username 'standard_user' and password 'secret_sauce'
- Can initiate a new authenticated session via the login page
- Cannot log in with invalid credentials or incorrect password
- Cannot access authenticated pages without successful login

STANDARD_USER_INVENTORY
- Can view the products inventory page after successful login
- Can view product details for 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' on the inventory page
- Can add 'Sauce Labs Backpack' to the shopping cart from the inventory page
- Can add 'Sauce Labs Bike Light' to the shopping cart from the inventory page
- Can view current cart item count indicator on the inventory page
- Cannot modify product definitions, names, or prices on the inventory page
- Cannot add products that are not listed on the inventory page

STANDARD_USER_CART
- Can navigate to the cart page by clicking the shopping cart icon
- Can view all items currently in the shopping cart on the cart page
- Can remove 'Sauce Labs Bike Light' from the shopping cart on the cart page
- Can verify that cart item state updates after removal (only remaining items displayed)
- Cannot modify product quantities beyond provided cart controls (e.g., no direct quantity field editing if not present)
- Cannot checkout without at least accessing the cart page

STANDARD_USER_CHECKOUT_INFO
- Can navigate from the cart page to the checkout information page by clicking the Checkout button
- Can view the checkout information form fields (First Name, Last Name, Postal Code)
- Can enter First Name 'Alex' into the checkout information form
- Can enter Last Name 'Morgan' into the checkout information form
- Can enter Postal Code '94103' into the checkout information form
- Can submit the checkout information form by clicking Continue
- Cannot proceed to the checkout overview page without providing required checkout information fields
- Cannot modify validation rules for checkout information fields

STANDARD_USER_CHECKOUT_OVERVIEW
- Can view the checkout overview page after submitting valid checkout information
- Can view the list of order items carried over from the cart on the checkout overview page
- Can verify that 'Sauce Labs Backpack' is present in the order items list
- Can verify that 'Sauce Labs Bike Light' is not present after removal from the cart
- Can complete the order by clicking the Finish button on the checkout overview page
- Cannot modify item prices, totals, or tax calculations on the checkout overview page
- Cannot finish checkout if required backend order creation fails

STANDARD_USER_ORDER_CONFIRMATION
- Can view the order confirmation page after clicking Finish
- Can view the confirmation message 'Thank you for your order!' on the confirmation page
- Can verify that the order completion state is reflected via the confirmation message
- Cannot modify the confirmation message text or order status
- Cannot access order confirmation without successfully completing checkout

STANDARD_USER_SESSION_CONTROL
- Can open the hamburger menu after login
- Can initiate logout by clicking Logout in the hamburger menu
- Can terminate the current authenticated session via logout
- Can return to the login page after logout
- Cannot perform authenticated actions after logout
- Cannot log out other user sessions or manage sessions beyond their own


```json
{
  "feature_name": "Standard User End-to-End Purchase and Logout Flow on SauceDemo",
  "roles": [
    {
      "role_name": "STANDARD_USER_AUTHENTICATED",
      "endpoints": [
        "POST /login",
        "GET /inventory"
      ],
      "pages": [
        "Login Page",
        "Inventory Page (post-login redirect)"
      ],
      "capabilities_summary": "Handles authentication with valid credentials and access to authenticated content after successful login."
    },
    {
      "role_name": "STANDARD_USER_INVENTORY",
      "endpoints": [
        "GET /inventory",
        "POST /cart/add"
      ],
      "pages": [
        "Products Inventory Page"
      ],
      "capabilities_summary": "Views available products and adds specific items (Backpack and Bike Light) to the shopping cart from the inventory page."
    },
    {
      "role_name": "STANDARD_USER_CART",
      "endpoints": [
        "GET /cart",
        "POST /cart/remove"
      ],
      "pages": [
        "Cart Page"
      ],
      "capabilities_summary": "Views cart contents, removes items (Bike Light), and verifies cart state updates before checkout."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_INFO",
      "endpoints": [
        "GET /checkout-step-one",
        "POST /checkout-step-one/continue"
      ],
      "pages": [
        "Checkout Information Page"
      ],
      "capabilities_summary": "Enters and submits required checkout information (first name, last name, postal code) to proceed to checkout overview."
    },
    {
      "role_name": "STANDARD_USER_CHECKOUT_OVERVIEW",
      "endpoints": [
        "GET /checkout-step-two",
        "POST /checkout/finish"
      ],
      "pages": [
        "Checkout Overview Page"
      ],
      "capabilities_summary": "Reviews order items, verifies cart state is reflected correctly, and completes the order via the Finish action."
    },
    {
      "role_name": "STANDARD_USER_ORDER_CONFIRMATION",
      "endpoints": [
        "GET /checkout-complete"
      ],
      "pages": [
        "Order Confirmation Page"
      ],
      "capabilities_summary": "Views and verifies the order confirmation message indicating successful order completion."
    },
    {
      "role_name": "STANDARD_USER_SESSION_CONTROL",
      "endpoints": [
        "GET /menu",
        "POST /logout"
      ],
      "pages": [
        "Hamburger Menu",
        "Post-Logout Login Page"
      ],
      "capabilities_summary": "Controls session lifecycle via the hamburger menu, including initiating logout and returning to the login state."
    }
  ],
  "tests": [
    {
      "id": "TC-001",
      "title": "Login with standard_user and navigate to inventory",
      "description": "Verify that the user can log in with username 'standard_user' and password 'secret_sauce' and is redirected to the products inventory page."
    },
    {
      "id": "TC-002",
      "title": "Add Backpack and Bike Light to cart from inventory",
      "description": "Verify that the user can add 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' to the shopping cart from the inventory page and see the cart count update."
    },
    {
      "id": "TC-003",
      "title": "View cart and remove Bike Light",
      "description": "Verify that the user can open the cart page, see both items, remove 'Sauce Labs Bike Light', and confirm the cart reflects only 'Sauce Labs Backpack'."
    },
    {
      "id": "TC-004",
      "title": "Enter checkout information and continue",
      "description": "Verify that the user can click Checkout, enter First Name 'Alex', Last Name 'Morgan', Postal Code '94103', and proceed to the checkout overview page."
    },
    {
      "id": "TC-005",
      "title": "Review order and finish checkout",
      "description": "Verify that the checkout overview page shows the correct items (only 'Sauce Labs Backpack') and that clicking Finish completes the order."
    },
    {
      "id": "TC-006",
      "title": "Verify order confirmation message",
      "description": "Verify that after finishing checkout, the order confirmation page displays the message 'Thank you for your order!'."
    },
    {
      "id": "TC-007",
      "title": "Logout via hamburger menu",
      "description": "Verify that the user can open the hamburger menu, click Logout, terminate the session, and is returned to the login page."
    }
  ],
  "acceptance_criteria": [
    "User 'standard_user' can successfully authenticate with password 'secret_sauce' and reach the inventory page.",
    "Inventory page allows adding 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' to the cart and reflects the correct cart item count.",
    "Cart page accurately displays items added from inventory and updates when 'Sauce Labs Bike Light' is removed.",
    "Checkout information page requires and accepts First Name, Last Name, and Postal Code, and allows progression only with valid data.",
    "Checkout overview page shows the correct order items based on the latest cart state and allows order completion via the Finish button.",
    "Order confirmation page displays the message 'Thank you for your order!' after successful checkout.",
    "Hamburger menu provides a functional Logout option that ends the session and prevents further authenticated actions until re-login."
  ],
  "priority": "High"
}
```