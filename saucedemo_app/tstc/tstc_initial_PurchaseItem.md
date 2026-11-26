PurchaseItem - Standard User Backpack Checkout Flow

@scenario_standard_checkout_user_completes_backpack_purchase_end_to_end
Test Scenario: Standard checkout user completes backpack purchase end-to-end
   As a STANDARD_CHECKOUT_USER I want to Logs in, purchases Sauce Labs Backpack, verifies confirmation, and logs out so that Ensures the full purchase flow for Sauce Labs Backpack works from login to logout
   - Given the user navigates to the login page
      - User is on Login Page
      - Login form with username and password fields is displayed on Login Page
   - When the user enters "standard_user" in the username field
      - Username field on Login Page contains "standard_user"
   - And the user enters "secret_sauce" in the password field
      - Password field on Login Page contains "secret_sauce"
   - And the user clicks the Login button
      - User is navigated from Login Page to Inventory Page
   - Then the user sees the inventory page listing Sauce Labs Backpack
      - Inventory Page displays product entry for Sauce Labs Backpack
   - When the user clicks Add to cart for "Sauce Labs Backpack"
      - Cart icon on Inventory Page shows item count "1"
   - And the user clicks the Cart icon
      - User is navigated from Inventory Page to /cart.html
   - Then the user sees "Sauce Labs Backpack" listed in the cart with price "$29.99"
      - /cart.html displays a single line item for Sauce Labs Backpack with price "$29.99"
      - Cart item count indicator on /cart.html shows "1"
   - When the user clicks the Checkout button on the cart page
      - User is navigated from /cart.html to /checkout-step-one.html
   - Then the user sees the checkout information page titled "Checkout: Your Information"
      - /checkout-step-one.html displays title text "Checkout: Your Information"
   - When the user enters "John" in the First Name field
      - firstname field on /checkout-step-one.html contains "John"
   - And the user enters "Doe" in the Last Name field
      - lastname field on /checkout-step-one.html contains "Doe"
   - And the user enters "12345" in the Zip/Postal Code field
      - postalcode field on /checkout-step-one.html contains "12345"
   - And the user clicks the Continue button on the checkout information page
      - User is navigated from /checkout-step-one.html to /checkout-step-two.html
   - Then the user sees the checkout overview page titled "Checkout: Overview"
      - /checkout-step-two.html displays title text "Checkout: Overview"
   - And the user verifies "Sauce Labs Backpack" with price "$29.99" is listed in the overview
      - /checkout-step-two.html shows Sauce Labs Backpack with price "$29.99" in the order summary
   - When the user clicks the Finish button on the checkout overview page
      - User is navigated from /checkout-step-two.html to /checkout-complete.html
   - Then the user sees the order completion page titled "Checkout: Complete!"
      - /checkout-complete.html displays title text "Checkout: Complete!"
   - And the user verifies the confirmation message "Thank you for your order!" is displayed
      - /checkout-complete.html displays confirmation message "Thank you for your order!"
   - When the user clicks the Open Menu control on the order completion page
      - Application menu is opened on /checkout-complete.html
   - And the user clicks the Logout option from the menu
      - User is navigated from /checkout-complete.html to Logged Out State
   - Then the user is in the logged out state
      - Logged Out State is displayed and login option is available

@scenario_login_fails_with_invalid_credentials_and_user_retries_successfully
Test Scenario: Login fails with invalid credentials and user retries successfully
   As a STANDARD_CHECKOUT_USER I want to Attempts login with invalid credentials, sees error, corrects them, and logs in so that Ensures invalid login shows an error and allows retry with valid credentials
   - Given the user is on the login page
      - User is on Login Page
   - When the user enters "<invalid_username>" in the username field
      - Username field on Login Page contains "<invalid_username>"
   - And the user enters "<invalid_password>" in the password field
      - Password field on Login Page contains "<invalid_password>"
   - And the user clicks the Login button with invalid credentials
      - Login Page remains displayed after invalid login attempt
   - Then a login error message is displayed on the login page
      - Login Page displays an error message indicating invalid credentials
   - When the user reviews credentials and re-enters "standard_user" in the username field
      - Username field on Login Page contains "standard_user" after retry
   - And the user re-enters "secret_sauce" in the password field
      - Password field on Login Page contains "secret_sauce" after retry
   - And the user clicks the Login button with valid credentials
      - User is navigated from Login Page to Inventory Page after valid login

@scenario_checkout_info_validation_error_when_required_fields_are_missing
Test Scenario: Checkout info validation error when required fields are missing
   As a STANDARD_CHECKOUT_USER I want to Attempts to continue checkout without required information and corrects it so that Ensures checkout info page enforces required First Name, Last Name, and Zip Code
   - Given the user is on the checkout information page with an item in the cart
      - /checkout-step-one.html is displayed with firstname, lastname, and postalcode fields
   - When the user leaves the First Name field empty
      - firstname field on /checkout-step-one.html is empty
   - And the user leaves the Last Name field empty
      - lastname field on /checkout-step-one.html is empty
   - And the user leaves the Zip/Postal Code field empty
      - postalcode field on /checkout-step-one.html is empty
   - And the user clicks the Continue button with missing required fields
      - User remains on /checkout-step-one.html after clicking Continue with empty required fields
   - Then a validation error message is displayed on the checkout information page
      - /checkout-step-one.html displays an error indicating required checkout information is missing
   - When the user corrects the First Name field by entering "John"
      - firstname field on /checkout-step-one.html contains "John" after correction
   - And the user corrects the Last Name field by entering "Doe"
      - lastname field on /checkout-step-one.html contains "Doe" after correction
   - And the user corrects the Zip/Postal Code field by entering "12345"
      - postalcode field on /checkout-step-one.html contains "12345" after correction
   - And the user clicks the Continue button after correcting all required fields
      - User is navigated from /checkout-step-one.html to /checkout-step-two.html after valid info

@scenario_missing_confirmation_message_is_reported_after_finishing_checkout
Test Scenario: Missing confirmation message is reported after finishing checkout
   As a STANDARD_CHECKOUT_USER I want to Finishes checkout and verifies behavior when confirmation message is not visible so that Ensures the system detects and reports a missing confirmation message after order completion
   - Given the user has finished checkout and is on the order completion page
      - /checkout-complete.html is displayed after finishing checkout
   - When the system checks for the confirmation message "Thank you for your order!"
      - Verification step evaluates presence of "Thank you for your order!" on /checkout-complete.html
   - Then if the confirmation message is not visible, a missing confirmation is reported
      - Test framework logs or flags a missing confirmation message condition for /checkout-complete.html

@scenario_view_only_user_cannot_add_items_or_proceed_through_checkout
Test Scenario: View-only user cannot add items or proceed through checkout
   As a CHECKOUT_VIEW_ONLY_USER I want to Logs in and attempts to modify checkout flow but is restricted to view-only behavior so that Ensures view-only users cannot add items, edit checkout info, or finish checkout
   - Given the view-only user navigates to the login page
      - User is on Login Page
   - When the view-only user enters "standard_user" in the username field
      - Username field on Login Page contains "standard_user"
   - And the view-only user enters "secret_sauce" in the password field
      - Password field on Login Page contains "secret_sauce"
   - And the view-only user clicks the Login button
      - User is navigated from Login Page to Inventory Page
   - Then the view-only user sees the inventory page listing Sauce Labs Backpack
      - Inventory Page displays product entry for Sauce Labs Backpack
   - When the view-only user attempts to add "Sauce Labs Backpack" to the cart
      - Cart icon item count on Inventory Page does not increase for view-only user
   - Then the view-only user navigates to the cart page
      - User is navigated from Inventory Page to /cart.html
   - And the view-only user sees the cart contents without the ability to modify items
      - /cart.html shows cart items but no functional Add or Remove controls for view-only user
   - When the view-only user navigates to the checkout information page
      - View-only user can access /checkout-step-one.html via navigation or deep link
   - Then the view-only user sees checkout information fields as read-only
      - firstname, lastname, and postalcode fields on /checkout-step-one.html are not editable for view-only user
   - And the view-only user cannot proceed from checkout information to the overview page
      - Clicking Continue on /checkout-step-one.html does not navigate view-only user to /checkout-step-two.html
   - When the view-only user navigates to the checkout overview page
      - View-only user can access /checkout-step-two.html only in a view-only manner
   - Then the view-only user cannot click Finish to place an order
      - Finish control on /checkout-step-two.html is disabled or has no effect for view-only user
   - When the view-only user logs out from any page in the flow
      - View-only user is navigated to Logged Out State after clicking Logout
Roles (reused across scenarios):
- STANDARD_CHECKOUT_USER: Standard checkout user who can log in, add Sauce Labs Backpack to cart, complete checkout with John Doe and Zip 12345, see confirmation, and log out.
- CHECKOUT_VIEW_ONLY_USER: View-only user who can log in and view product, cart, checkout, and confirmation pages but cannot add items, edit checkout info, or finish checkout.
