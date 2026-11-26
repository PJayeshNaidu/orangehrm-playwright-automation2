Standard User End-to-End Checkout with Login and Logout

@scenario_end_to_end_checkout_flow_with_valid_login_and_logout_rule_inputs_must_be_validated
Test Scenario: End-to-end checkout flow with valid login and logout (Rule: Inputs must be validated)
   As a STANDARD_USER_AUTHENTICATED I want to Logs in, completes a full checkout, navigates via menu, and logs out so that Verifies successful purchase completion and proper session termination
   - Given the user enters "standard_user" in the user_name field on the login page
      - On /, the user_name field value equals "standard_user"
   - And the user enters "secret_sauce" in the password field on the login page
      - On /, the password field value equals "secret_sauce"
   - When the user clicks the "Login" button to submit credentials
      - Submitting the login form on / triggers credential validation (Rule: Inputs must be validated)
   - Then the user is redirected to the inventory page "/inventory.html" after successful login
      - Browser current URL is /inventory.html after login
      - Inventory header text "Products" is visible on /inventory.html
   - And the user verifies the "Sauce Labs Backpack" product details are displayed on the inventory page
      - On /inventory.html, the product block for "Sauce Labs Backpack" shows name, description, price "$29.99", and "Add to cart"
   - When the user clicks "Add to cart" for three products on the inventory page
      - On /inventory.html, the cart icon badge shows count "3" after adding three items
   - And the user clicks the cart icon showing "3" to navigate to the cart page
      - Clicking the cart icon on /inventory.html navigates to /cart.html
   - Then the cart page "/cart.html" is loaded showing three items in the cart
      - On /cart.html, the header "Your Cart" is visible
      - On /cart.html, the cart list shows quantity and description rows for three items
   - When the user clicks the "Continue Shopping" button on the cart page
      - Clicking "Continue Shopping" on /cart.html navigates back to /inventory.html
   - Then the inventory page "/inventory.html" is loaded again after continuing shopping
      - Browser current URL is /inventory.html after continuing shopping
   - When the user clicks "Add to cart" for one more product on the inventory page
      - On /inventory.html, the cart icon badge updates to count "4" after adding one more item
   - And the user clicks the cart icon showing "4" to navigate to the cart page again
      - Clicking the cart icon on /inventory.html navigates to /cart.html with four items
   - Then the cart page "/cart.html" is loaded showing four items in the cart
      - On /cart.html, the cart list shows quantity and description rows for four items
   - When the user clicks the "Continue Shopping" button again on the cart page
      - Clicking "Continue Shopping" on /cart.html navigates back to /inventory.html
   - Then the inventory page "/inventory.html" is loaded and the user updates cart items by removing one item
      - On /inventory.html, clicking "Remove" decreases the cart icon badge count by one
   - And the user clicks "Add to cart" for another product to restore the cart count to four
      - On /inventory.html, the cart icon badge shows count "4" after re-adding an item
   - When the user clicks the cart icon showing "4" to navigate to the cart page for checkout
      - Clicking the cart icon on /inventory.html navigates to /cart.html with four items
   - Then the cart page "/cart.html" is loaded and the user clicks the "Checkout" button
      - Clicking "Checkout" on /cart.html navigates to /checkout-step-one.html
   - Then the checkout information page "/checkout-step-one.html" is loaded
      - On /checkout-step-one.html, the header "Checkout: Your Information" is visible
   - When the user enters "aron" in the firstname field on the checkout information page
      - On /checkout-step-one.html, the firstname field value equals "aron"
   - And the user enters "micheal" in the lastname field on the checkout information page
      - On /checkout-step-one.html, the lastname field value equals "micheal"
   - And the user enters "12345" in the postalcode field on the checkout information page
      - On /checkout-step-one.html, the postalcode field value equals "12345"
   - When the user clicks the "Continue" button to submit checkout information
      - Submitting the form on /checkout-step-one.html navigates to /checkout-step-two.html only when all required fields are populated (Rule: Inputs must be validated)
   - Then the checkout overview page "/checkout-step-two.html" is loaded showing order items and summary
      - On /checkout-step-two.html, the header "Checkout: Overview" is visible
      - On /checkout-step-two.html, at least one order item row (e.g., "Sauce Labs Bike Light") is displayed
   - And the user verifies that the items listed on the checkout overview match the items added to the cart
      - On /checkout-step-two.html, item names and quantities match those previously shown on /cart.html
   - When the user clicks the "Finish" button to finalize the order
      - Clicking "Finish" on /checkout-step-two.html navigates to /checkout-complete.html
   - Then the checkout completion page "/checkout-complete.html" is loaded showing confirmation messaging
      - On /checkout-complete.html, the header "Checkout: Complete!" is visible
      - On /checkout-complete.html, completion text indicates the order has been successfully completed
   - When the user clicks the "Open Menu" button on the checkout completion page
      - Clicking "Open Menu" on /checkout-complete.html opens the application menu
   - And the user clicks the "About" menu option to navigate to the Sauce Labs site
      - Clicking "About" from the menu on /checkout-complete.html opens the https://saucelabs.com/ URL in the browser
   - When the user clicks the "Open Menu" button again on the checkout completion page
      - Clicking "Open Menu" on /checkout-complete.html displays menu options including "Logout"
   - And the user clicks the "Logout" menu option to terminate the session
      - Clicking "Logout" from the menu on /checkout-complete.html navigates back to /
      - After logout, accessing /inventory.html redirects or blocks access due to missing session (Rule: Invalid inputs must show actionable error messages for unauthorized access)
   - Then the login page "/" is displayed again after logout
      - On /, the "Swag Labs" login view is visible and no authenticated inventory content is shown

@scenario_login_page_positive_flow_with_valid_credentials_rule_inputs_must_be_validated
Test Scenario: Login page positive flow with valid credentials (Rule: Inputs must be validated)
   As a STANDARD_USER_AUTHENTICATED I want to Submits valid login credentials so that Gains access to the inventory page after successful authentication
   - Given the login page "/" is loaded showing the Swag Labs login form
      - On /, fields user_name, password, and login_button are present
   - When the user enters "standard_user" in the user_name field
      - On /, the user_name field value equals "standard_user"
   - And the user enters "secret_sauce" in the password field
      - On /, the password field value equals "secret_sauce"
   - When the user clicks the "Login" button to submit the form
      - Submitting the login form on / with "standard_user" and "secret_sauce" results in a successful authentication event being logged with actor and timestamp (Rule: Significant actions must be logged with actor and timestamp)
   - Then the user is redirected to the inventory page "/inventory.html"
      - Browser current URL is /inventory.html after login
      - On /inventory.html, the "Products" header is visible

@scenario_login_page_negative_flow_with_invalid_credentials_rule_invalid_inputs_must_show_actionable_error_messages
Test Scenario: Login page negative flow with invalid credentials (Rule: Invalid inputs must show actionable error messages)
   As a STANDARD_USER_AUTHENTICATED I want to Attempts to log in with invalid credentials so that Is blocked from accessing inventory and sees an actionable error message
   - Given the login page "/" is loaded
      - On /, fields user_name and password are present before invalid login attempt
   - When the user enters an invalid username in the user_name field
      - On /, the user_name field value equals the entered invalid username
   - And the user enters an invalid password in the password field
      - On /, the password field value equals the entered invalid password
   - When the user clicks the "Login" button with invalid credentials
      - Submitting invalid credentials on / does not navigate to /inventory.html
      - On /, an actionable error message is displayed indicating invalid username or password (Rule: Invalid inputs must show actionable error messages)

@scenario_inventory_page_positive_flow_for_adding_items_to_cart
Test Scenario: Inventory page positive flow for adding items to cart
   As a STANDARD_USER_INVENTORY I want to Adds items to the cart from the inventory page so that Cart count reflects added items and product details remain unchanged
   - Given the inventory page "/inventory.html" is loaded after login
      - On /inventory.html, the "Products" header is visible
   - When the user verifies the "Sauce Labs Backpack" product details on the inventory page
      - On /inventory.html, the "Sauce Labs Backpack" block shows name, description, price "$29.99", and "Add to cart"
   - When the user clicks "Add to cart" for a product on the inventory page
      - On /inventory.html, the cart icon badge increments by one after clicking "Add to cart"
   - Then the user sees the updated cart count indicator in the header
      - On /inventory.html, the cart icon badge displays the correct item count

@scenario_inventory_page_negative_flow_for_removing_items_from_cart
Test Scenario: Inventory page negative flow for removing items from cart
   As a STANDARD_USER_INVENTORY I want to Removes items from the cart via inventory page controls so that Cart count decreases and no unauthorized product modifications occur
   - Given the inventory page "/inventory.html" is loaded with at least one item already in the cart
      - On /inventory.html, the cart icon badge shows a count greater than zero
   - When the user clicks the "Remove" button for a product on the inventory page
      - On /inventory.html, the cart icon badge decrements by one after clicking "Remove"
      - On /inventory.html, product name and price remain unchanged, confirming no catalog modification

@scenario_cart_page_positive_flow_for_viewing_and_continuing_shopping
Test Scenario: Cart page positive flow for viewing and continuing shopping
   As a STANDARD_USER_CART I want to Views cart contents and continues shopping so that Cart shows correct items and user can return to inventory
   - Given the cart page "/cart.html" is loaded from the inventory cart icon
      - On /cart.html, the header "Your Cart" is visible
   - Then the user verifies that item names, quantities, and prices are displayed in the cart
      - On /cart.html, each cart row shows quantity, description, and price
   - When the user clicks the "Continue Shopping" button on the cart page
      - Clicking "Continue Shopping" on /cart.html navigates back to /inventory.html

@scenario_cart_page_negative_flow_for_updating_cart_items
Test Scenario: Cart page negative flow for updating cart items
   As a STANDARD_USER_CART I want to Removes items from the cart page so that Cart updates correctly and does not allow catalog or pricing changes
   - Given the cart page "/cart.html" is loaded with at least one item present
      - On /cart.html, at least one cart item row is displayed
   - When the user clicks a "Remove" control for an item on the cart page
      - On /cart.html, the removed item row no longer appears in the cart list
      - On /cart.html, product prices remain unchanged, confirming no pricing modification

@scenario_checkout_information_page_positive_flow_with_required_fields_populated_rule_inputs_must_be_validated
Test Scenario: Checkout information page positive flow with required fields populated (Rule: Inputs must be validated)
   As a STANDARD_USER_CHECKOUT_INFO I want to Enters valid checkout information and proceeds so that Successfully navigates to checkout overview when all required fields are valid
   - Given the checkout information page "/checkout-step-one.html" is loaded from the cart page
      - On /checkout-step-one.html, the header "Checkout: Your Information" is visible
   - When the user enters "aron" in the firstname field
      - On /checkout-step-one.html, the firstname field value equals "aron"
   - And the user enters "micheal" in the lastname field
      - On /checkout-step-one.html, the lastname field value equals "micheal"
   - And the user enters "12345" in the postalcode field
      - On /checkout-step-one.html, the postalcode field value equals "12345"
   - When the user clicks the "Continue" button to submit the checkout information
      - Submitting the form on /checkout-step-one.html with all fields populated navigates to /checkout-step-two.html (Rule: Inputs must be validated)

@scenario_checkout_information_page_negative_flow_with_missing_required_fields_rule_inputs_must_be_validated
Test Scenario: Checkout information page negative flow with missing required fields (Rule: Inputs must be validated)
   As a STANDARD_USER_CHECKOUT_INFO I want to Attempts to proceed with incomplete checkout information so that Is blocked from proceeding and sees validation messaging
   - Given the checkout information page "/checkout-step-one.html" is loaded
      - On /checkout-step-one.html, the header "Checkout: Your Information" is visible before invalid submission
   - When the user leaves the firstname field empty and enters "micheal" in the lastname field
      - On /checkout-step-one.html, the lastname field value equals "micheal" while firstname is empty
   - And the user enters "12345" in the postalcode field
      - On /checkout-step-one.html, the postalcode field value equals "12345"
   - When the user clicks the "Continue" button with the firstname field missing
      - Submitting the form on /checkout-step-one.html with a missing required field does not navigate to /checkout-step-two.html
      - On /checkout-step-one.html, a validation error message is displayed indicating the missing required field (Rule: Invalid inputs must show actionable error messages)

@scenario_checkout_overview_page_positive_flow_for_verifying_items_and_finishing_order
Test Scenario: Checkout overview page positive flow for verifying items and finishing order
   As a STANDARD_USER_CHECKOUT_OVERVIEW I want to Reviews order items and finalizes the order so that Order is completed and user is taken to the confirmation page
   - Given the checkout overview page "/checkout-step-two.html" is loaded from the checkout information page
      - On /checkout-step-two.html, the header "Checkout: Overview" is visible
   - Then the user verifies that order items, quantities, and pricing summary are displayed
      - On /checkout-step-two.html, item rows such as "Sauce Labs Bike Light" and "Sauce Labs Onesie" are visible with quantities and prices
   - When the user clicks the "Finish" button on the checkout overview page
      - Clicking "Finish" on /checkout-step-two.html navigates to /checkout-complete.html

@scenario_checkout_complete_page_positive_flow_for_verifying_confirmation
Test Scenario: Checkout complete page positive flow for verifying confirmation
   As a STANDARD_USER_CHECKOUT_COMPLETE I want to Views checkout completion and confirmation details so that Confirms that the order has been successfully completed
   - Given the checkout completion page "/checkout-complete.html" is loaded after finishing the order
      - On /checkout-complete.html, the header "Checkout: Complete!" is visible
   - Then the user verifies that completion messaging and details are displayed
      - On /checkout-complete.html, text indicates the order has been dispatched or completed and no edit controls are available

@scenario_session_navigation_and_logout_via_menu_rule_significant_actions_must_be_logged_with_actor_and_timestamp
Test Scenario: Session navigation and logout via menu (Rule: Significant actions must be logged with actor and timestamp)
   As a STANDARD_USER_SESSION_NAVIGATION I want to Uses the application menu to navigate and log out so that Session is terminated and authenticated pages become inaccessible
   - Given the user is on the checkout completion page "/checkout-complete.html" with an active session
      - On /checkout-complete.html, authenticated content is visible indicating an active session
   - When the user clicks the "Open Menu" button to open the application menu
      - Clicking "Open Menu" on /checkout-complete.html displays menu options including "About" and "Logout"
   - When the user clicks the "Logout" menu option
      - Clicking "Logout" from the menu on /checkout-complete.html navigates back to /
      - A logout event is recorded with actor and timestamp (Rule: Significant actions must be logged with actor and timestamp)
   - Then the login page "/" is displayed and authenticated pages cannot be accessed without re-login
      - On /, the login form is visible and no inventory or cart content is accessible
      - Attempting to access /inventory.html after logout results in redirect to / or an unauthorized error
Roles (reused across scenarios):
- STANDARD_USER_AUTHENTICATED: Standard user responsible for submitting login credentials and gaining access to authenticated pages upon successful validation.
- STANDARD_USER_INVENTORY: Standard user interacting with the products inventory page to view product details and manage cart items.
- STANDARD_USER_CART: Standard user managing items on the cart page, including viewing contents, updating items, and initiating checkout.
- STANDARD_USER_CHECKOUT_INFO: Standard user entering required checkout information (firstname, lastname, postalcode) on the checkout information page.
- STANDARD_USER_CHECKOUT_OVERVIEW: Standard user reviewing order items and totals on the checkout overview page before finalizing the order.
- STANDARD_USER_CHECKOUT_COMPLETE: Standard user viewing the checkout completion and confirmation page after a successful order.
- STANDARD_USER_SESSION_NAVIGATION: Standard user using the global application menu to navigate between pages and log out, terminating the authenticated session.
