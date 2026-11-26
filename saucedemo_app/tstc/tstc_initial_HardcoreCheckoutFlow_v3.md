Standard User Hardcore Checkout Flow on SauceDemo

@scenario_end_to_end_standard_user_checkout_with_cart_update_and_logout
Test Scenario: End-to-end standard user checkout with cart update and logout
   As a STANDARD_USER_CHECKOUT_ACTOR I want to Logs in, performs full checkout with cart modification, verifies confirmation, and logs out so that Validate complete HardcoreCheckoutFlow v3 including authentication, cart state, checkout data, order completion, and session termination
   - Given the user navigates to the login page
      - The application displays the login form on page '/'
      - Username and password input fields are present on page '/'
   - When the user enters "standard_user" in the username field
      - The username field on page '/' contains the value "standard_user"
   - And the user enters "secret_sauce" in the password field
      - The password field on page '/' contains the value "secret_sauce"
   - And the user clicks the Login button to submit credentials
      - The login form on page '/' is submitted
      - The user is redirected from '/' to '/inventory.html' on successful authentication
   - Then the user sees the products inventory page
      - The current page path is '/inventory.html'
      - A list of products is displayed on '/inventory.html'
   - When the user clicks Add to cart for "Sauce Labs Backpack"
      - The cart icon on '/inventory.html' shows an item count of at least 1
   - And the user clicks Add to cart for "Sauce Labs Bike Light"
      - The cart icon on '/inventory.html' shows an item count of 2
   - When the user clicks the shopping cart icon showing count "2"
      - The user is navigated from '/inventory.html' to '/cart.html'
   - Then the user sees both "Sauce Labs Backpack" and "Sauce Labs Bike Light" in the cart
      - "Sauce Labs Backpack" and "Sauce Labs Bike Light" are listed in the cart on '/cart.html'
   - When the user clicks Remove for "Sauce Labs Bike Light"
      - "Sauce Labs Bike Light" is no longer present in the cart items list on '/cart.html'
   - Then the cart shows only "Sauce Labs Backpack" remaining
      - Only "Sauce Labs Backpack" is listed in the cart on '/cart.html'
   - When the user clicks the Checkout button
      - The user is navigated from '/cart.html' to '/checkout-step-one.html'
   - Then the user sees the checkout information page
      - The current page path is '/checkout-step-one.html'
   - When the user enters "Alex" in the First Name field
      - The First Name field on '/checkout-step-one.html' contains the value "Alex"
   - And the user enters "Morgan" in the Last Name field
      - The Last Name field on '/checkout-step-one.html' contains the value "Morgan"
   - And the user enters "94103" in the Postal Code field
      - The Postal Code field on '/checkout-step-one.html' contains the value "94103"
   - When the user clicks the Continue button to submit checkout information
      - The checkout information form on '/checkout-step-one.html' is submitted
      - The user is navigated from '/checkout-step-one.html' to '/checkout-step-two.html'
   - Then the user sees the checkout overview page with order items
      - The current page path is '/checkout-step-two.html'
      - "Sauce Labs Backpack" is listed in the order summary on '/checkout-step-two.html'
   - When the user clicks the Finish button to complete the order
      - The order is submitted from '/checkout-step-two.html'
      - The user is navigated from '/checkout-step-two.html' to '/checkout-complete.html'
   - Then the user sees the order confirmation page
      - The current page path is '/checkout-complete.html'
   - And the user verifies the confirmation message "Thank you for your order!" is displayed
      - The text "Thank you for your order!" is visible on '/checkout-complete.html'
   - When the user clicks the Open Menu (hamburger) button
      - The side menu is displayed on '/checkout-complete.html'
   - And the user clicks the Logout option in the menu
      - The user session is terminated and the application navigates back to '/'
   - Then the user is returned to the login page and cannot access '/inventory.html' without logging in again
      - The current page path is '/' after logout
      - A direct navigation attempt to '/inventory.html' redirects back to '/' when not authenticated

@scenario_invalid_login_attempt_with_incorrect_credentials
Test Scenario: Invalid login attempt with incorrect credentials
   As a STANDARD_USER_CHECKOUT_ACTOR I want to Attempts to log in with invalid credentials and retries so that Ensure invalid credentials do not grant access and error message is shown with ability to retry
   - Given the user navigates to the login page
      - The application displays the login form on page '/'
   - When the user enters "invalid_username" in the username field
      - The username field on page '/' contains the value "invalid_username"
   - And the user enters "invalid_password" in the password field
      - The password field on page '/' contains the value "invalid_password"
   - And the user clicks the Login button with invalid credentials
      - The current page remains '/' after submitting invalid credentials
      - An error message indicating invalid username or password is displayed on '/'
   - Then the user can retry login by re-entering "standard_user" and "secret_sauce"
      - Username and password fields on '/' remain editable after an invalid login attempt

@scenario_prevent_checkout_continuation_when_required_information_is_missing
Test Scenario: Prevent checkout continuation when required information is missing
   As a STANDARD_USER_CHECKOUT_ACTOR I want to Attempts to continue checkout without providing all required fields so that Ensure checkout-step-one enforces required fields and blocks navigation to checkout-step-two
   - Given the user is authenticated and on the checkout information page
      - The current page path is '/checkout-step-one.html'
   - When the user leaves the First Name field empty and enters "Morgan" in the Last Name field and "94103" in the Postal Code field
      - The First Name field on '/checkout-step-one.html' is empty while Last Name and Postal Code contain values
   - And the user clicks the Continue button with missing required information
      - The current page remains '/checkout-step-one.html' after clicking Continue with missing required fields
      - An error message indicating required checkout information is displayed on '/checkout-step-one.html'

@scenario_observer_can_only_view_pages_without_interacting
Test Scenario: Observer can only view pages without interacting
   As a STANDARD_USER_CHECKOUT_OBSERVER I want to Views each page of the checkout flow without performing actions so that Validate that observer role is read-only and cannot modify state or advance the flow
   - Given the observer navigates to the login page
      - The observer sees the login page at '/'
   - When the actor has logged in and navigated to the inventory page, the observer views '/inventory.html'
      - The observer can see product listings on '/inventory.html'
      - The observer cannot trigger Add to cart actions on '/inventory.html'
   - And the observer views the cart page at '/cart.html' after the actor opens the cart
      - The observer can see cart items on '/cart.html'
      - The observer cannot trigger Remove or Checkout actions on '/cart.html'
   - And the observer views the checkout information page at '/checkout-step-one.html'
      - The observer can see checkout fields and entered data on '/checkout-step-one.html'
   - And the observer views the checkout overview page at '/checkout-step-two.html'
      - The observer can see order items and totals on '/checkout-step-two.html'
      - The observer cannot trigger the Finish action on '/checkout-step-two.html'
   - And the observer views the checkout complete page at '/checkout-complete.html'
      - The observer can see the confirmation message "Thank you for your order!" on '/checkout-complete.html'
      - The observer cannot open the hamburger menu or log out from '/checkout-complete.html'
Roles (reused across scenarios):
- STANDARD_USER_CHECKOUT_ACTOR: Authenticated standard user who performs the full checkout flow, including login, cart operations, checkout, and logout.
- STANDARD_USER_CHECKOUT_OBSERVER: Read-only user who can view each page in the checkout flow but cannot perform any state-changing actions.
