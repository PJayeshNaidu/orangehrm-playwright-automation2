Standard User HardcoreCheckoutFlow End-to-End Purchase and Logout

@scenario_end_to_end_purchase_and_logout_with_valid_standard_user_credentials
Test Scenario: End-to-end purchase and logout with valid standard_user credentials
   As a STANDARD_USER_AUTHENTICATED I want to Logs in, purchases a product, verifies confirmation, and logs out so that Completes a full purchase flow and terminates the session successfully
   - Given the user navigates to the login page
      - Login page '/' is loaded with username and password fields visible
      - Page title contains 'Swag Labs'
   - When the user enters "standard_user" in the username field
      - Username field on '/' contains value "standard_user"
   - And the user enters "secret_sauce" in the password field
      - Password field on '/' contains value "secret_sauce"
   - And the user clicks the Login button
      - Login form on '/' is submitted and authentication request is triggered
   - Then the user is navigated to the inventory page
      - Current URL is '/inventory.html'
      - Inventory page label 'Products' is displayed
   - When the user clicks Add to cart for "Sauce Labs Backpack"
      - Cart icon on '/inventory.html' shows item count increased by 1
   - And the user clicks Add to cart for "Sauce Labs Bike Light"
      - Cart icon on '/inventory.html' shows item count '2'
   - When the user clicks the shopping cart icon showing quantity "2"
      - User is navigated from '/inventory.html' to '/cart.html'
   - Then the cart page displays both "Sauce Labs Backpack" and "Sauce Labs Bike Light"
      - Cart page '/cart.html' lists 'Sauce Labs Backpack' and 'Sauce Labs Bike Light'
   - When the user clicks Remove for "Sauce Labs Bike Light"
      - "Sauce Labs Bike Light" is no longer displayed in the cart items on '/cart.html'
   - Then the cart page shows only "Sauce Labs Backpack" remaining
      - Cart items list on '/cart.html' contains 'Sauce Labs Backpack' and no other products
   - When the user clicks the Checkout button
      - User is navigated from '/cart.html' to '/checkout-step-one.html'
   - Then the checkout information page is displayed
      - Current URL is '/checkout-step-one.html'
      - Page label 'Checkout: Your Information' is visible
   - When the user enters "Alex" in the First Name field
      - Field 'firstname' on '/checkout-step-one.html' contains value "Alex"
   - And the user enters "Morgan" in the Last Name field
      - Field 'lastname' on '/checkout-step-one.html' contains value "Morgan"
   - And the user enters "94103" in the Postal Code field
      - Field 'postalcode' on '/checkout-step-one.html' contains value "94103"
   - And the user clicks the Continue button
      - Valid checkout info submission navigates to '/checkout-step-two.html'
   - Then the checkout overview page is displayed
      - Current URL is '/checkout-step-two.html'
      - Page label 'Checkout: Overview' is visible
   - And the order items list shows "Sauce Labs Backpack" and does not show "Sauce Labs Bike Light"
      - Order items on '/checkout-step-two.html' include 'Sauce Labs Backpack' only
   - When the user clicks the Finish button
      - Clicking 'Finish' navigates to '/checkout-complete.html'
   - Then the order confirmation page is displayed
      - Current URL is '/checkout-complete.html'
      - Page label 'Checkout: Complete!' is visible
   - And the confirmation message "Thank you for your order!" is visible
      - Text 'Thank you for your order!' is displayed on '/checkout-complete.html'
   - When the user clicks the Open Menu hamburger button
      - Hamburger menu panel is displayed on '/checkout-complete.html'
   - And the user clicks Logout in the hamburger menu
      - User is redirected to '/' login page after logout
   - Then the user session is terminated and the login page is shown again
      - Current URL is '/' and authenticated-only elements are not visible

@scenario_login_attempt_with_invalid_credentials_shows_error_and_allows_retry
Test Scenario: Login attempt with invalid credentials shows error and allows retry
   As a STANDARD_USER_AUTHENTICATED I want to Attempts login with invalid credentials and retries with valid ones so that Verifies error handling and retry path for authentication
   - Given the user is on the login page
      - Login page '/' is loaded with username and password fields visible
   - When the user enters "standard_user" in the username field
      - Username field on '/' contains value "standard_user"
   - And the user enters an invalid password "secret_sauce_invalid" in the password field
      - Password field on '/' contains value "secret_sauce_invalid"
   - And the user clicks the Login button
      - Login form on '/' is submitted with invalid credentials
   - Then a login error message is displayed and the user remains on the login page
      - Error message element is visible on '/' and URL remains '/'
   - When the user re-enters "standard_user" in the username field
      - Username field on '/' contains value "standard_user" after retry
   - And the user enters "secret_sauce" in the password field
      - Password field on '/' contains value "secret_sauce" after retry
   - And the user clicks the Login button again
      - Login form on '/' is submitted with valid credentials
   - Then the user is navigated to the inventory page after successful retry
      - Current URL is '/inventory.html' following successful retry login
Roles (reused across scenarios):
- STANDARD_USER_AUTHENTICATED: Standard user who can authenticate with valid credentials and access authenticated content after login.
- STANDARD_USER_INVENTORY: Standard user viewing the inventory page and managing product additions to the cart.
- STANDARD_USER_CART: Standard user managing items in the shopping cart and initiating checkout.
- STANDARD_USER_CHECKOUT_INFO: Standard user entering and submitting checkout information to proceed with the order.
- STANDARD_USER_CHECKOUT_OVERVIEW: Standard user reviewing order details on the checkout overview page and finishing the order.
- STANDARD_USER_ORDER_CONFIRMATION: Standard user viewing and verifying the order confirmation page after successful checkout.
- STANDARD_USER_SESSION_CONTROL: Standard user controlling session lifecycle via the hamburger menu, including logout.
