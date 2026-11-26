Standard User End-to-End Checkout with Login and Logout
@scenario_end_to_end_checkout_flow_with_valid_login_and_logout_rule_inputs_must_be_validated
Test Scenario: End-to-end checkout flow with valid login and logout (Rule: Inputs must be validated)
   As a STANDARD_USER_AUTHENTICATED I want to Logs in, completes a full checkout, navigates via menu, and logs out so that Verifies successful purchase completion and proper session termination … having permissions Authenticated access to inventory, cart, checkout, and session navigation
   - Enter valid username on the login page— [HomePage | fill | HomePage_txt_UserName | data: user_name]
      - HomePage_txt_UserName is visible and enabled on HomePage
      - After input, HomePage_txt_UserName value equals test data key user_name
   - Enter valid password on the login page— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password is visible and enabled on HomePage
      - After input, HomePage_txt_Password value equals test data key password and remains masked
   - Click the Login button to submit credentials— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled on HomePage
      - Clicking HomePage_btn_Login submits the login form and does not show client-side validation errors for populated fields
   - Verify redirection to the inventory page after successful login— [InventoryHtmlPage | expect_visible]
      - Browser current URL equals /inventory.html after login submission
      - Inventory header indicating Products is visible on InventoryHtmlPage
   - Verify Sauce Labs Backpack product details are displayed on the inventory page— [InventoryHtmlPage | expect_visible]
      - On InventoryHtmlPage, a product block for Sauce Labs Backpack is visible with name, description, price 29.99, and an Add to cart control
      - Sauce Labs Backpack product details remain unchanged during verification (no dynamic modification of name or price)
   - Click Add to cart for three products on the inventory page— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart | data: <three_products>]
      - InventoryHtmlPage_btn_AddToCart is visible and enabled for each of the three target products
      - After adding three items, the cart icon badge on InventoryHtmlPage shows count 3
   - Click the cart icon showing 3 to navigate to the cart page— [InventoryHtmlPage | click | InventoryHtmlPage_lnk_Cart3Items]
      - InventoryHtmlPage_lnk_Cart3Items is visible and enabled with badge value 3
      - Clicking InventoryHtmlPage_lnk_Cart3Items navigates to /cart.html
   - Verify the cart page is loaded showing three items in the cart— [CartHtmlPage | expect_visible]
      - Browser current URL equals /cart.html after navigation from InventoryHtmlPage
      - On CartHtmlPage, the Your Cart header is visible and the cart list shows three item rows with quantity and description
   - Click the Continue Shopping button on the cart page— [CartHtmlPage | click | CartHtmlPage_btn_ContinueShopping]
      - CartHtmlPage_btn_ContinueShopping is visible and enabled on CartHtmlPage
      - Clicking CartHtmlPage_btn_ContinueShopping navigates back to /inventory.html
   - Verify the inventory page is loaded again after continuing shopping— [InventoryHtmlPage | expect_visible]
      - Browser current URL equals /inventory.html after clicking Continue Shopping
      - InventoryHtmlPage content loads without error and Products header is visible
   - Click Add to cart for one more product on the inventory page— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart | data: <one_product>]
      - InventoryHtmlPage_btn_AddToCart is visible and enabled for the selected additional product
      - After adding one more item, the cart icon badge on InventoryHtmlPage updates to count 4
   - Click the cart icon showing 4 to navigate to the cart page again— [InventoryHtmlPage | click | InventoryHtmlPage_lnk_Cart4Items]
      - InventoryHtmlPage_lnk_Cart4Items is visible and enabled with badge value 4
      - Clicking InventoryHtmlPage_lnk_Cart4Items navigates to /cart.html with four items present
   - Verify the cart page is loaded showing four items in the cart— [CartHtmlPage | expect_visible]
      - Browser current URL equals /cart.html after navigation from InventoryHtmlPage with four items
      - On CartHtmlPage, the cart list shows four item rows with quantity and description
   - Click the Continue Shopping button again on the cart page— [CartHtmlPage | click | CartHtmlPage_btn_ContinueShopping]
      - CartHtmlPage_btn_ContinueShopping remains visible and enabled on CartHtmlPage
      - Clicking CartHtmlPage_btn_ContinueShopping again navigates back to /inventory.html
   - On the inventory page, remove one item from the cart to decrease the cart count— [InventoryHtmlPage | click | InventoryHtmlPage_btn_Remove | data: <target_product>]
      - InventoryHtmlPage_btn_Remove is visible and enabled for at least one product currently in the cart
      - Clicking InventoryHtmlPage_btn_Remove decreases the cart icon badge count by one without altering product name or price
   - Click Add to cart for another product to restore the cart count to four— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart | data: <another_product>]
      - InventoryHtmlPage_btn_AddToCart is visible and enabled for the chosen product
      - After re-adding an item, the cart icon badge on InventoryHtmlPage shows count 4
   - Click the cart icon showing 4 to navigate to the cart page for checkout— [InventoryHtmlPage | click | InventoryHtmlPage_lnk_Cart4Items]
      - InventoryHtmlPage_lnk_Cart4Items is visible and enabled with badge value 4
      - Clicking InventoryHtmlPage_lnk_Cart4Items navigates to /cart.html with four items listed
   - On the cart page, click the Checkout button— [CartHtmlPage | click | CartHtmlPage_btn_Checkout]
      - CartHtmlPage_btn_Checkout is visible and enabled on CartHtmlPage
      - Clicking CartHtmlPage_btn_Checkout navigates to /checkout-step-one.html
   - Verify the checkout information page is loaded— [CheckoutStepOneHtmlPage | expect_visible]
      - Browser current URL equals /checkout-step-one.html after clicking Checkout
      - On CheckoutStepOneHtmlPage, the Checkout: Your Information header is visible
   - Enter firstname on the checkout information page— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Firstname | data: firstname]
      - CheckoutStepOneHtmlPage_txt_Firstname is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Firstname value equals test data key firstname
   - Enter lastname on the checkout information page— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname | data: lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Lastname value equals test data key lastname
   - Enter postal code on the checkout information page— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode | data: postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Postalcode value equals test data key postalcode and accepts numeric characters
   - Click the Continue button to submit checkout information— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled on CheckoutStepOneHtmlPage
      - Submitting the form via CheckoutStepOneHtmlPage_btn_Continue navigates to /checkout-step-two.html only when all required fields are populated
   - Verify the checkout overview page is loaded showing order items and summary— [CheckoutStepTwoHtmlPage | expect_visible]
      - Browser current URL equals /checkout-step-two.html after successful Continue action
      - On CheckoutStepTwoHtmlPage, the Checkout: Overview header is visible and at least one order item row is displayed
   - Verify that the items listed on the checkout overview match the items added to the cart— [CheckoutStepTwoHtmlPage | expect_visible]
      - On CheckoutStepTwoHtmlPage, item names and quantities correspond to those previously shown on CartHtmlPage
      - No unexpected items appear on CheckoutStepTwoHtmlPage compared to the cart contents
   - Click the Finish button to finalize the order— [CheckoutStepTwoHtmlPage | click | CheckoutStepTwoHtmlPage_btn_Finish]
      - CheckoutStepTwoHtmlPage_btn_Finish is visible and enabled on CheckoutStepTwoHtmlPage
      - Clicking CheckoutStepTwoHtmlPage_btn_Finish navigates to /checkout-complete.html
   - Verify the checkout completion page is loaded showing confirmation messaging— [CheckoutCompleteHtmlPage | expect_visible]
      - Browser current URL equals /checkout-complete.html after clicking Finish
      - On CheckoutCompleteHtmlPage, the Checkout: Complete! header and completion text indicating successful order are visible
   - Click the Open Menu button on the checkout completion page— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_btn_OpenMenu]
      - CheckoutCompleteHtmlPage_btn_OpenMenu is visible and enabled on CheckoutCompleteHtmlPage
      - Clicking CheckoutCompleteHtmlPage_btn_OpenMenu opens the application menu and displays options including About
   - Click the About menu option to navigate to the Sauce Labs site— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_lnk_About]
      - CheckoutCompleteHtmlPage_lnk_About is visible and enabled in the opened menu
      - Clicking CheckoutCompleteHtmlPage_lnk_About opens the https://saucelabs.com/ URL in the browser
   - Click the Open Menu button again on the checkout completion page— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_btn_OpenMenu]
      - CheckoutCompleteHtmlPage_btn_OpenMenu remains visible and enabled on CheckoutCompleteHtmlPage
      - Clicking CheckoutCompleteHtmlPage_btn_OpenMenu again displays menu options including Logout
   - Click the Logout menu option to terminate the session— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_lnk_Logout]
      - CheckoutCompleteHtmlPage_lnk_Logout is visible and enabled in the opened menu
      - Clicking CheckoutCompleteHtmlPage_lnk_Logout navigates back to / and subsequent access to /inventory.html is blocked or redirected due to missing session
   - Verify the login page is displayed again after logout— [HomePage | expect_visible]
      - Browser current URL equals / after logout
      - On HomePage, the Swag Labs login view is visible and no authenticated inventory content is shown
@scenario_login_page_positive_flow_with_valid_credentials_rule_inputs_must_be_validated
Test Scenario: Login page positive flow with valid credentials (Rule: Inputs must be validated)
   As a STANDARD_USER_AUTHENTICATED I want to Submits valid login credentials so that Gains access to the inventory page after successful authentication … having permissions Permission to authenticate and access inventory
   - Verify the login page is loaded showing the Swag Labs login form— [HomePage | expect_visible]
      - Browser current URL equals / when the login page is loaded
      - On HomePage, HomePage_txt_UserName, HomePage_txt_Password, and HomePage_btn_Login are visible
   - Enter valid username in the user_name field— [HomePage | fill | HomePage_txt_UserName | data: user_name]
      - HomePage_txt_UserName is visible and enabled on HomePage
      - After input, HomePage_txt_UserName value equals test data key user_name
   - Enter valid password in the password field— [HomePage | fill | HomePage_txt_Password | data: password]
      - HomePage_txt_Password is visible and enabled on HomePage
      - After input, HomePage_txt_Password value equals test data key password and remains masked
   - Click the Login button to submit the form— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled on HomePage
      - Submitting the login form with user_name and password results in a successful authentication event being logged with actor and timestamp
   - Verify redirection to the inventory page after login— [InventoryHtmlPage | expect_visible]
      - Browser current URL equals /inventory.html after successful login
      - On InventoryHtmlPage, the Products header is visible
@scenario_login_page_negative_flow_with_invalid_credentials_rule_invalid_inputs_must_show_actionable_error_messages
Test Scenario: Login page negative flow with invalid credentials (Rule: Invalid inputs must show actionable error messages)
   As a STANDARD_USER_AUTHENTICATED I want to Attempts to log in with invalid credentials so that Is blocked from accessing inventory and sees an actionable error message … having permissions Permission to attempt authentication without gaining access
   - Verify the login page is loaded before invalid login attempt— [HomePage | expect_visible]
      - Browser current URL equals / when the login page is loaded
      - On HomePage, HomePage_txt_UserName and HomePage_txt_Password are visible before invalid login attempt
   - Enter an invalid username in the user_name field— [HomePage | fill | HomePage_txt_UserName | data: <invalid_user_name>]
      - HomePage_txt_UserName is visible and enabled on HomePage
      - After input, HomePage_txt_UserName value equals the entered invalid username
   - Enter an invalid password in the password field— [HomePage | fill | HomePage_txt_Password | data: <invalid_password>]
      - HomePage_txt_Password is visible and enabled on HomePage
      - After input, HomePage_txt_Password value equals the entered invalid password and remains masked
   - Click the Login button with invalid credentials— [HomePage | click | HomePage_btn_Login]
      - HomePage_btn_Login is visible and enabled on HomePage
      - Submitting invalid credentials does not navigate to /inventory.html and an actionable error message is displayed indicating invalid username or password
@scenario_inventory_page_positive_flow_for_adding_items_to_cart
Test Scenario: Inventory page positive flow for adding items to cart
   As a STANDARD_USER_INVENTORY I want to Adds items to the cart from the inventory page so that Cart count reflects added items and product details remain unchanged … having permissions Authenticated access to inventory and cart operations
   - Verify the inventory page is loaded after login— [InventoryHtmlPage | expect_visible]
      - Browser current URL equals /inventory.html after login
      - On InventoryHtmlPage, the Products header is visible
   - Verify Sauce Labs Backpack product details on the inventory page— [InventoryHtmlPage | expect_visible]
      - On InventoryHtmlPage, the Sauce Labs Backpack block shows name, description, price 29.99, and an Add to cart control
      - Sauce Labs Backpack product details remain unchanged during verification (no catalog modification)
   - Click Add to cart for a product on the inventory page— [InventoryHtmlPage | click | InventoryHtmlPage_btn_AddToCart | data: <target_product>]
      - InventoryHtmlPage_btn_AddToCart is visible and enabled for the selected product
      - After clicking InventoryHtmlPage_btn_AddToCart, the cart icon badge increments by one on InventoryHtmlPage
   - Verify the updated cart count indicator in the header— [InventoryHtmlPage | expect_visible | InventoryHtmlPage_lnk_Cart3Items]
      - On InventoryHtmlPage, the cart icon badge is visible in the header
      - The cart icon badge displays the correct item count corresponding to the number of added items
@scenario_inventory_page_negative_flow_for_removing_items_from_cart
Test Scenario: Inventory page negative flow for removing items from cart
   As a STANDARD_USER_INVENTORY I want to Removes items from the cart via inventory page controls so that Cart count decreases and no unauthorized product modifications occur … having permissions Authenticated access to inventory and cart operations
   - Verify the inventory page is loaded with at least one item already in the cart— [InventoryHtmlPage | expect_visible | InventoryHtmlPage_lnk_Cart3Items]
      - Browser current URL equals /inventory.html with an active session
      - On InventoryHtmlPage, the cart icon badge shows a count greater than zero
   - Click the Remove button for a product on the inventory page— [InventoryHtmlPage | click | InventoryHtmlPage_btn_Remove | data: <target_product>]
      - InventoryHtmlPage_btn_Remove is visible and enabled for at least one product currently in the cart
      - Clicking InventoryHtmlPage_btn_Remove decrements the cart icon badge by one and product name and price remain unchanged
@scenario_cart_page_positive_flow_for_viewing_and_continuing_shopping
Test Scenario: Cart page positive flow for viewing and continuing shopping
   As a STANDARD_USER_CART I want to Views cart contents and continues shopping so that Cart shows correct items and user can return to inventory … having permissions Authenticated access to cart and inventory
   - Verify the cart page is loaded from the inventory cart icon— [CartHtmlPage | expect_visible]
      - Browser current URL equals /cart.html after navigation from InventoryHtmlPage
      - On CartHtmlPage, the Your Cart header is visible
   - Verify that item names, quantities, and prices are displayed in the cart— [CartHtmlPage | expect_visible]
      - On CartHtmlPage, each cart row shows quantity, description, and price
      - No cart row is missing required information (name, quantity, or price)
   - Click the Continue Shopping button on the cart page— [CartHtmlPage | click | CartHtmlPage_btn_ContinueShopping]
      - CartHtmlPage_btn_ContinueShopping is visible and enabled on CartHtmlPage
      - Clicking CartHtmlPage_btn_ContinueShopping navigates back to /inventory.html
@scenario_cart_page_negative_flow_for_updating_cart_items
Test Scenario: Cart page negative flow for updating cart items
   As a STANDARD_USER_CART I want to Removes items from the cart page so that Cart updates correctly and does not allow catalog or pricing changes … having permissions Authenticated access to cart operations
   - Verify the cart page is loaded with at least one item present— [CartHtmlPage | expect_visible]
      - Browser current URL equals /cart.html with an active session
      - On CartHtmlPage, at least one cart item row is displayed
   - Click a Remove control for an item on the cart page— [CartHtmlPage | click | CartHtmlPage_btn_Remove | data: <target_cart_item>]
      - CartHtmlPage_btn_Remove is visible and enabled for the selected cart item row
      - After clicking CartHtmlPage_btn_Remove, the removed item row no longer appears in the cart list and product prices remain unchanged
@scenario_checkout_information_page_positive_flow_with_required_fields_populated_rule_inputs_must_be_validated
Test Scenario: Checkout information page positive flow with required fields populated (Rule: Inputs must be validated)
   As a STANDARD_USER_CHECKOUT_INFO I want to Enters valid checkout information and proceeds so that Successfully navigates to checkout overview when all required fields are valid … having permissions Authenticated access to checkout information and overview pages
   - Verify the checkout information page is loaded from the cart page— [CheckoutStepOneHtmlPage | expect_visible]
      - Browser current URL equals /checkout-step-one.html after clicking Checkout on CartHtmlPage
      - On CheckoutStepOneHtmlPage, the Checkout: Your Information header is visible
   - Enter firstname in the checkout information firstname field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Firstname | data: firstname]
      - CheckoutStepOneHtmlPage_txt_Firstname is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Firstname value equals test data key firstname
   - Enter lastname in the checkout information lastname field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname | data: lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Lastname value equals test data key lastname
   - Enter postal code in the checkout information postalcode field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode | data: postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Postalcode value equals test data key postalcode and accepts numeric characters
   - Click the Continue button to submit the checkout information— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled on CheckoutStepOneHtmlPage
      - Submitting the form on CheckoutStepOneHtmlPage with all fields populated navigates to /checkout-step-two.html
@scenario_checkout_information_page_negative_flow_with_missing_required_fields_rule_inputs_must_be_validated
Test Scenario: Checkout information page negative flow with missing required fields (Rule: Inputs must be validated)
   As a STANDARD_USER_CHECKOUT_INFO I want to Attempts to proceed with incomplete checkout information so that Is blocked from proceeding and sees validation messaging … having permissions Authenticated access to checkout information page
   - Verify the checkout information page is loaded before invalid submission— [CheckoutStepOneHtmlPage | expect_visible]
      - Browser current URL equals /checkout-step-one.html when the checkout information page is loaded
      - On CheckoutStepOneHtmlPage, the Checkout: Your Information header is visible before invalid submission
   - Leave firstname empty and enter lastname in the lastname field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Lastname | data: lastname]
      - CheckoutStepOneHtmlPage_txt_Lastname is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Lastname value equals test data key lastname while firstname field remains empty
   - Enter postal code in the postalcode field— [CheckoutStepOneHtmlPage | fill | CheckoutStepOneHtmlPage_txt_Postalcode | data: postalcode]
      - CheckoutStepOneHtmlPage_txt_Postalcode is visible and enabled on CheckoutStepOneHtmlPage
      - After input, CheckoutStepOneHtmlPage_txt_Postalcode value equals test data key postalcode
   - Click the Continue button with the firstname field missing— [CheckoutStepOneHtmlPage | click | CheckoutStepOneHtmlPage_btn_Continue]
      - CheckoutStepOneHtmlPage_btn_Continue is visible and enabled on CheckoutStepOneHtmlPage
      - Submitting the form with a missing required firstname field does not navigate to /checkout-step-two.html and a validation error message is displayed indicating the missing required field
@scenario_checkout_overview_page_positive_flow_for_verifying_items_and_finishing_order
Test Scenario: Checkout overview page positive flow for verifying items and finishing order
   As a STANDARD_USER_CHECKOUT_OVERVIEW I want to Reviews order items and finalizes the order so that Order is completed and user is taken to the confirmation page … having permissions Authenticated access to checkout overview and completion pages
   - Verify the checkout overview page is loaded from the checkout information page— [CheckoutStepTwoHtmlPage | expect_visible]
      - Browser current URL equals /checkout-step-two.html after successful submission of checkout information
      - On CheckoutStepTwoHtmlPage, the Checkout: Overview header is visible
   - Verify that order items, quantities, and pricing summary are displayed— [CheckoutStepTwoHtmlPage | expect_visible]
      - On CheckoutStepTwoHtmlPage, item rows such as Sauce Labs Bike Light and Sauce Labs Onesie are visible with quantities and prices
      - An order summary section is visible showing totals and tax where applicable
   - Click the Finish button on the checkout overview page— [CheckoutStepTwoHtmlPage | click | CheckoutStepTwoHtmlPage_btn_Finish]
      - CheckoutStepTwoHtmlPage_btn_Finish is visible and enabled on CheckoutStepTwoHtmlPage
      - Clicking CheckoutStepTwoHtmlPage_btn_Finish navigates to /checkout-complete.html
@scenario_checkout_complete_page_positive_flow_for_verifying_confirmation
Test Scenario: Checkout complete page positive flow for verifying confirmation
   As a STANDARD_USER_CHECKOUT_COMPLETE I want to Views checkout completion and confirmation details so that Confirms that the order has been successfully completed … having permissions Authenticated access to checkout completion page
   - Verify the checkout completion page is loaded after finishing the order— [CheckoutCompleteHtmlPage | expect_visible]
      - Browser current URL equals /checkout-complete.html after clicking Finish
      - On CheckoutCompleteHtmlPage, the Checkout: Complete! header is visible
   - Verify that completion messaging and details are displayed— [CheckoutCompleteHtmlPage | expect_visible]
      - On CheckoutCompleteHtmlPage, completion text indicates the order has been dispatched or completed
      - No edit controls (such as Add to cart or Remove) are available on CheckoutCompleteHtmlPage, confirming the order is finalized
@scenario_session_navigation_and_logout_via_menu_rule_significant_actions_must_be_logged_with_actor_and_timestamp
Test Scenario: Session navigation and logout via menu (Rule: Significant actions must be logged with actor and timestamp)
   As a STANDARD_USER_SESSION_NAVIGATION I want to Uses the application menu to navigate and log out so that Session is terminated and authenticated pages become inaccessible … having permissions Authenticated access to session navigation and logout functionality
   - Verify the user is on the checkout completion page with an active session— [CheckoutCompleteHtmlPage | expect_visible]
      - Browser current URL equals /checkout-complete.html with authenticated content visible
      - On CheckoutCompleteHtmlPage, order completion details are visible indicating an active session
   - Click the Open Menu button to open the application menu— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_btn_OpenMenu]
      - CheckoutCompleteHtmlPage_btn_OpenMenu is visible and enabled on CheckoutCompleteHtmlPage
      - Clicking CheckoutCompleteHtmlPage_btn_OpenMenu displays menu options including About and Logout
   - Click the Logout menu option— [CheckoutCompleteHtmlPage | click | CheckoutCompleteHtmlPage_lnk_Logout]
      - CheckoutCompleteHtmlPage_lnk_Logout is visible and enabled in the opened menu
      - Clicking CheckoutCompleteHtmlPage_lnk_Logout navigates back to / and a logout event is recorded with actor and timestamp
   - Verify the login page is displayed and authenticated pages cannot be accessed without re-login— [HomePage | expect_visible]
      - Browser current URL equals / after logout and HomePage login form is visible
      - Attempting to access /inventory.html after logout results in redirect to / or an unauthorized error, confirming authenticated pages are inaccessible
Roles (reused across scenarios):
- STANDARD_USER_AUTHENTICATED: Standard user responsible for submitting login credentials and gaining access to authenticated pages upon successful validation.
- STANDARD_USER_CART: Standard user managing items on the cart page, including viewing contents, updating items, and initiating checkout.
- STANDARD_USER_CHECKOUT_COMPLETE: Standard user viewing the checkout completion and confirmation page after a successful order.
- STANDARD_USER_CHECKOUT_INFO: Standard user entering required checkout information (firstname, lastname, postalcode) on the checkout information page.
- STANDARD_USER_CHECKOUT_OVERVIEW: Standard user reviewing order items and totals on the checkout overview page before finalizing the order.
- STANDARD_USER_INVENTORY: Standard user interacting with the products inventory page to view product details and manage cart items.
- STANDARD_USER_SESSION_NAVIGATION: Standard user using the global application menu to navigate between pages and log out, terminating the authenticated session.