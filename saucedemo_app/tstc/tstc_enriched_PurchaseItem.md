PurchaseItem - Standard User Backpack Checkout Flow
@scenario_standard_checkout_user_completes_backpack_purchase_end_to_end
Test Scenario: Standard checkout user completes backpack purchase end-to-end
   As a STANDARD_CHECKOUT_USER I want to Logs in, purchases Sauce Labs Backpack, verifies confirmation, and logs out so that Ensures the full purchase flow for Sauce Labs Backpack works from login to logout … having permissions Standard checkout permissions with full purchase and logout capabilities
   - User navigates to the login page and sees the login form with username and password fields— [HomePage | navigate]
      - HomePage_ctrl_auto is present and the current URL corresponds to the login page
      - HomePage_txt_UserName and HomePage_txt_Password controls are visible and enabled for input
   - User enters standard_user in the username field— [HomePage | fill | HomePage_txt_UserName | data: user_name]
      - HomePage_txt_UserName is visible and enabled before input
      - HomePage_txt_UserName value equals the bound test data user_name after typing
   - User enters secret_sauce in the password field— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password is visible and enabled before input
      - HomePage_txt_Password value equals the bound test data password after typing (masking allowed)
   - User clicks the Login button— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled at the time of click
      - After click, HomePage is no longer displayed and InventoryHtmlPage_ctrl_auto is present, indicating navigation to the inventory page
   - User sees the inventory page listing Sauce Labs Backpack— [InventoryHtmlPage | expect_visible | InventoryHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees the inventory page listing Sauce Labs Backpack">>
      - InventoryHtmlPage_ctrl_auto is present and the current URL corresponds to the inventory page
      - The product entry for Sauce Labs Backpack is visible in the inventory list (verified via product-specific locator or row content)
   - User clicks Add to cart for Sauce Labs Backpack— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart]
      - InventoryHtmlPage_btn_AddToCart for Sauce Labs Backpack is visible and enabled before click
      - After click, the Add to cart button changes state (e.g., to Remove) and the cart badge shows an item count of 1
   - User clicks the Cart icon— [InventoryHtmlPage | click | InventoryHtmlPage_lnk_Cart1Items]
      - InventoryHtmlPage_lnk_Cart1Items (shopping cart link) is visible before click
      - After click, CartHtmlPage_ctrl_auto is present and the current URL corresponds to /cart.html
   - User sees Sauce Labs Backpack listed in the cart with price 29.99 and item count 1— [CartHtmlPage | expect_visible | CartHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees Sauce Labs Backpack listed in the cart with price 29.99 and item count 1">>
      - CartHtmlPage_ctrl_auto is present and the cart page content is rendered
      - Exactly one line item for Sauce Labs Backpack is visible with price 29.99 and the cart item count indicator shows 1
   - User clicks the Checkout button on the cart page— [CartHtmlPage | click | CartHtmlPage_btn_Checkout]
      - CartHtmlPage_btn_Checkout is visible and enabled before click
      - After click, CheckoutStepOneHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-one.html
   - User sees the checkout information page titled Checkout: Your Information— [CheckoutStepOneHtmlPage | expect_visible | CheckoutStepOneHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees the checkout information page titled Checkout: Your Information">>
      - CheckoutStepOneHtmlPage_ctrl_auto is present and the checkout information form is rendered
      - The page header or title element displays the expected checkout information title (verified via title locator or heading role)
   - User enters John in the First Name field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Firstname | data: firstname]
      - CheckoutStepOneHtmlPage_txt_Firstname is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Firstname value equals the bound test data firstname after typing
   - User enters Doe in the Last Name field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname | data: lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Lastname value equals the bound test data lastname after typing
   - User enters 12345 in the Zip/Postal Code field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode | data: postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Postalcode value equals the bound test data postalcode after typing
   - User clicks the Continue button on the checkout information page— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled before click
      - After click with all required fields populated, CheckoutStepTwoHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-two.html
   - User sees the checkout overview page titled Checkout: Overview— [CheckoutStepTwoHtmlPage | expect_visible | CheckoutStepTwoHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees the checkout overview page titled Checkout: Overview">>
      - CheckoutStepTwoHtmlPage_ctrl_auto is present and the checkout overview content is rendered
      - The page header or title element displays the expected checkout overview title (verified via title locator or heading role)
   - User verifies Sauce Labs Backpack with price 29.99 is listed in the overview— [CheckoutStepTwoHtmlPage | expect_visible | CheckoutStepTwoHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies Sauce Labs Backpack with price 29.99 is listed in the overview">>
      - The order summary section is visible on CheckoutStepTwoHtmlPage
      - Within the order summary, Sauce Labs Backpack appears with price 29.99 and quantity 1
   - User clicks the Finish button on the checkout overview page— [CheckoutStepTwoHtmlPage | click | CheckoutStepTwoHtmlPage_btn_Finish]
      - CheckoutStepTwoHtmlPage_btn_Finish is visible and enabled before click
      - After click, CheckoutCompleteHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-complete.html
   - User sees the order completion page titled Checkout: Complete!— [CheckoutCompleteHtmlPage | expect_visible | CheckoutCompleteHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User sees the order completion page titled Checkout: Complete!">>
      - CheckoutCompleteHtmlPage_ctrl_auto is present and the order completion content is rendered
      - The page header or title element displays the expected completion title (verified via title locator or heading role)
   - User verifies the confirmation message Thank you for your order! is displayed— [CheckoutCompleteHtmlPage | assert_text | CheckoutCompleteHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User verifies the confirmation message Thank you for your order! is displayed">>
      - The confirmation message region is visible on CheckoutCompleteHtmlPage
      - The confirmation message region contains the expected confirmation text indicating successful order completion
   - User clicks the Open Menu control on the order completion page— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_btn_OpenMenu]
      - CheckoutCompleteHtmlPage_btn_OpenMenu is visible and enabled before click
      - After click, the application side menu is visible and menu items including CheckoutCompleteHtmlPage_lnk_Logout are displayed
   - User clicks the Logout option from the menu— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_lnk_Logout]
      - CheckoutCompleteHtmlPage_lnk_Logout is visible within the open menu before click
      - After click, HomePage_ctrl_auto is present and the login page is displayed, indicating the user has been logged out
   - User is in the logged out state with login option available— [HomePage | expect_visible | HomePage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is in the logged out state with login option available">>
      - HomePage_ctrl_auto is present and the current URL corresponds to the login page
      - HomePage_txt_UserName, HomePage_txt_Password, and HomePage_btn_Login are visible and enabled, and no authenticated user-specific content is displayed
@scenario_login_fails_with_invalid_credentials_and_user_retries_successfully
Test Scenario: Login fails with invalid credentials and user retries successfully
   As a STANDARD_CHECKOUT_USER I want to Attempts login with invalid credentials, sees error, corrects them, and logs in so that Ensures invalid login shows an error and allows retry with valid credentials … having permissions Standard checkout permissions with ability to authenticate and access inventory
   - User is on the login page— [HomePage | navigate]
      - HomePage_ctrl_auto is present and the current URL corresponds to the login page
      - HomePage_txt_UserName and HomePage_txt_Password controls are visible and enabled for input
   - User enters an invalid username in the username field— [HomePage | fill | HomePage_txt_UserName | data: invalid_username]
      - HomePage_txt_UserName is visible and enabled before input
      - HomePage_txt_UserName value equals the bound test data invalid_username after typing
   - User enters an invalid password in the password field— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password is visible and enabled before input
      - HomePage_txt_Password value equals the bound test data invalid_password after typing (masking allowed)
   - User clicks the Login button with invalid credentials— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled at the time of click
      - After click, HomePage remains displayed (HomePage_ctrl_auto still present) and no navigation to InventoryHtmlPage occurs
   - A login error message is displayed on the login page— [HomePage | expect_visible]
      - An error message region associated with the login form is visible on HomePage
      - The error message content indicates invalid credentials without exposing sensitive information
   - User reviews credentials and re-enters standard_user in the username field— [HomePage | fill | HomePage_txt_UserName | data: user_name]
      - HomePage_txt_UserName remains visible and enabled after the failed attempt
      - HomePage_txt_UserName value is updated to the bound test data user_name after typing, replacing the previous invalid value
   - User re-enters secret_sauce in the password field— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password remains visible and enabled after the failed attempt
      - HomePage_txt_Password value is updated to the bound test data password after typing, replacing the previous invalid value
   - User clicks the Login button with valid credentials— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled at the time of click
      - After click, InventoryHtmlPage_ctrl_auto is present and the current URL corresponds to the inventory page, indicating successful login
@scenario_checkout_info_validation_error_when_required_fields_are_missing
Test Scenario: Checkout info validation error when required fields are missing
   As a STANDARD_CHECKOUT_USER I want to Attempts to continue checkout without required information and corrects it so that Ensures checkout info page enforces required First Name, Last Name, and Zip Code … having permissions Standard checkout permissions with ability to access checkout information page
   - User is on the checkout information page with an item in the cart— [CheckoutStepOneHtmlPage | navigate | CheckoutStepOneHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User is on the checkout information page with an item in the cart">>
      - CheckoutStepOneHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-one.html
      - CheckoutStepOneHtmlPage_txt_Firstname, CheckoutStepOneHtmlPage_txt_Lastname, and CheckoutStepOneHtmlPage_txt_Postalcode controls are visible
   - User leaves the First Name field empty— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Firstname]
      - CheckoutStepOneHtmlPage_txt_Firstname is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Firstname value is an empty string after the action
   - User leaves the Last Name field empty— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Lastname value is an empty string after the action
   - User leaves the Zip/Postal Code field empty— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode is visible and enabled before input
      - CheckoutStepOneHtmlPage_txt_Postalcode value is an empty string after the action
   - User clicks the Continue button with missing required fields— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled before click
      - After click with empty required fields, CheckoutStepOneHtmlPage_ctrl_auto remains present and no navigation to CheckoutStepTwoHtmlPage occurs
   - A validation error message is displayed on the checkout information page— [CheckoutStepOneHtmlPage | expect_visible]
      - An error message region associated with the checkout information form is visible on CheckoutStepOneHtmlPage
      - The error message content indicates that required checkout information is missing without referencing internal codes
   - User corrects the First Name field by entering John— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Firstname | data: firstname]
      - CheckoutStepOneHtmlPage_txt_Firstname remains visible and enabled after the validation error
      - CheckoutStepOneHtmlPage_txt_Firstname value equals the bound test data firstname after typing
   - User corrects the Last Name field by entering Doe— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname | data: lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname remains visible and enabled after the validation error
      - CheckoutStepOneHtmlPage_txt_Lastname value equals the bound test data lastname after typing
   - User corrects the Zip/Postal Code field by entering 12345— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode | data: postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode remains visible and enabled after the validation error
      - CheckoutStepOneHtmlPage_txt_Postalcode value equals the bound test data postalcode after typing
   - User clicks the Continue button after correcting all required fields— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled before click
      - After click with all required fields populated, CheckoutStepTwoHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-two.html
@scenario_missing_confirmation_message_is_reported_after_finishing_checkout
Test Scenario: Missing confirmation message is reported after finishing checkout
   As a STANDARD_CHECKOUT_USER I want to Finishes checkout and verifies behavior when confirmation message is not visible so that Ensures the system detects and reports a missing confirmation message after order completion … having permissions Standard checkout permissions with ability to reach order completion page
   - User has finished checkout and is on the order completion page— [CheckoutCompleteHtmlPage | navigate | CheckoutCompleteHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "User has finished checkout and is on the order completion page">>
      - CheckoutCompleteHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-complete.html
      - Order completion content (e.g., summary container) is rendered on the page
   - System checks for the confirmation message Thank you for your order!— [CheckoutCompleteHtmlPage | assert_text | CheckoutCompleteHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "System checks for the confirmation message Thank you for your order!">>
      - The test framework queries the confirmation message region on CheckoutCompleteHtmlPage
      - The check explicitly evaluates whether the expected confirmation text is present or absent without causing navigation
   - If the confirmation message is not visible, a missing confirmation is reported— [CheckoutCompleteHtmlPage | expect_visible]
      - When the confirmation message region does not contain the expected text, the test framework records a failure or warning indicating missing confirmation
      - The reported result includes association to CheckoutCompleteHtmlPage and the specific confirmation check for traceability
@scenario_view_only_user_cannot_add_items_or_proceed_through_checkout
Test Scenario: View-only user cannot add items or proceed through checkout
   As a CHECKOUT_VIEW_ONLY_USER I want to Logs in and attempts to modify checkout flow but is restricted to view-only behavior so that Ensures view-only users cannot add items, edit checkout info, or finish checkout … having permissions View-only checkout permissions with read-only access to product, cart, and checkout pages
   - View-only user navigates to the login page— [HomePage | navigate]
      - HomePage_ctrl_auto is present and the current URL corresponds to the login page
      - HomePage_txt_UserName and HomePage_txt_Password controls are visible and enabled for input
   - View-only user enters standard_user in the username field— [HomePage | fill | HomePage_txt_UserName | data: user_name]
      - HomePage_txt_UserName is visible and enabled before input
      - HomePage_txt_UserName value equals the bound test data user_name after typing for the view-only user
   - View-only user enters secret_sauce in the password field— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password is visible and enabled before input
      - HomePage_txt_Password value equals the bound test data password after typing for the view-only user
   - View-only user clicks the Login button— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled at the time of click
      - After click, InventoryHtmlPage_ctrl_auto is present and the current URL corresponds to the inventory page for the view-only user
   - View-only user sees the inventory page listing Sauce Labs Backpack— [InventoryHtmlPage | expect_visible | InventoryHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "View-only user sees the inventory page listing Sauce Labs Backpack">>
      - InventoryHtmlPage_ctrl_auto is present and the inventory page content is rendered
      - The product entry for Sauce Labs Backpack is visible in the inventory list for the view-only user
   - View-only user attempts to add Sauce Labs Backpack to the cart— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart]
      - InventoryHtmlPage_btn_AddToCart is visible to the view-only user (or absent if fully restricted) at the time of attempt
      - After the attempt, the cart badge item count does not increase (remains unchanged or zero), confirming no item was added for the view-only user
   - View-only user navigates to the cart page— [InventoryHtmlPage | click | InventoryHtmlPage_lnk_Cart1Items]
      - A cart navigation control (e.g., InventoryHtmlPage_lnk_Cart1Items or equivalent cart link) is visible before click
      - After click, CartHtmlPage_ctrl_auto is present and the current URL corresponds to /cart.html for the view-only user
   - View-only user sees the cart contents without the ability to modify items— [CartHtmlPage | expect_visible | CartHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "View-only user sees the cart contents without the ability to modify items">>
      - CartHtmlPage_ctrl_auto is present and cart contents (if any) are visible
      - Add or Remove item controls are either not rendered or are disabled/non-functional for the view-only user
   - View-only user navigates to the checkout information page— [CartHtmlPage | click | CartHtmlPage_btn_Checkout]
      - CartHtmlPage_btn_Checkout is visible (or accessible via deep link) to the view-only user at the time of navigation attempt
      - After navigation, CheckoutStepOneHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-one.html for the view-only user
   - View-only user sees checkout information fields as read-only— [CheckoutStepOneHtmlPage | expect_visible | CheckoutStepOneHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "View-only user sees checkout information fields as read-only">>
      - CheckoutStepOneHtmlPage_txt_Firstname, CheckoutStepOneHtmlPage_txt_Lastname, and CheckoutStepOneHtmlPage_txt_Postalcode are visible to the view-only user
      - Attempts to modify these fields (e.g., typing) either have no effect or the controls are disabled/read-only as indicated by their attributes
   - View-only user cannot proceed from checkout information to the overview page— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is either disabled or, if clickable, does not cause navigation for the view-only user
      - After the attempt, CheckoutStepOneHtmlPage_ctrl_auto remains present and CheckoutStepTwoHtmlPage_ctrl_auto is not loaded
   - View-only user navigates to the checkout overview page in a view-only manner— [CheckoutStepTwoHtmlPage | navigate | CheckoutStepTwoHtmlPage_ctrl_auto]
      <<UNRESOLVED: missing control for "View-only user navigates to the checkout overview page in a view-only manner">>
      - CheckoutStepTwoHtmlPage_ctrl_auto is present and the current URL corresponds to /checkout-step-two.html for the view-only user
      - The overview content is visible but no controls allow modifying the order details
   - View-only user cannot click Finish to place an order— [CheckoutStepTwoHtmlPage | click | CheckoutStepTwoHtmlPage_btn_Finish]
      - CheckoutStepTwoHtmlPage_btn_Finish is either disabled or, if clickable, does not complete the order for the view-only user
      - After the attempt, CheckoutCompleteHtmlPage_ctrl_auto is not loaded and no new order completion state is created
   - View-only user logs out from a page in the flow— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_lnk_Logout]
      - A logout control (e.g., CheckoutCompleteHtmlPage_btn_OpenMenu followed by CheckoutCompleteHtmlPage_lnk_Logout or equivalent) is accessible from the current page
      - After logout, HomePage_ctrl_auto is present and the login page is displayed, indicating the view-only user has been logged out
Roles (reused across scenarios):
- CHECKOUT_VIEW_ONLY_USER: View-only user who can log in and view product, cart, checkout, and confirmation pages but cannot add items, edit checkout info, or finish checkout.
- STANDARD_CHECKOUT_USER: Standard checkout user who can log in, add Sauce Labs Backpack to cart, complete checkout with John Doe and Zip 12345, see confirmation, and log out.