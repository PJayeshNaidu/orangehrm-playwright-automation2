<!-- Enriched from navigation_locator.json + app_flow_HardcoreCheckoutFlow.md -->

```mermaid
flowchart TD

%% Start and End
START(( Start ))
ENDNODE(( End ))

%% Login flow
LPAGE[Login page]
UINPUT(Enter username standard_user)
PINPUT(Enter password secret_sauce)
CLICKLOGIN(Click Login button)
SUBMITLOGIN[Submit login form]
AUTHda65822{"Credentials valid"}
AUTHOK[Create authenticated session]
AUTHFAIL[Show login error message]
RETRY(Review error and retry login)

%% Inventory and navigation pages
INVENTORY[Inventory page]
HOME[Home page]
CART[Cart page]
CHECKOUT1[Checkout step one page]
CHECKOUT2[Checkout step two page]
CHECKOUTCOMPLETE[Checkout complete page]

%% Inventory actions
ADD_TO_CART(Click Add to cart)
VIEW_CART(Click cart with items)

%% Cart actions
CLICK_CHECKOUT(Click Checkout button)
REMOVE_ITEM(Click Remove item)

%% Checkout step one actions
ENTER_FIRSTNAME(Enter first name)
ENTER_LASTNAME(Enter last name)
ENTER_POSTALCODE(Enter postal code)
CLICK_CONTINUE(Click Continue button)
SUBMIT_CHECKOUT1[Submit checkout step one form]

%% Checkout step two actions
CLICK_FINISH(Click Finish button)
SUBMIT_CHECKOUT2[Submit checkout step two form]

%% Checkout complete actions
OPEN_MENU(Click Open menu button)
CLICK_LOGOUT(Click Logout link)

%% Login flow
START --> LPAGE
LPAGE --> UINPUT
UINPUT --> PINPUT
PINPUT --> CLICKLOGIN
CLICKLOGIN --> SUBMITLOGIN
SUBMITLOGIN --> AUTH

AUTH -->|Yes| AUTHOK
AUTHOK --> INVENTORY

AUTH -->|No| AUTHFAIL
AUTHFAIL --> RETRY
RETRY --> UINPUT

%% Inventory to cart
INVENTORY --> ADD_TO_CART
ADD_TO_CART --> VIEW_CART
VIEW_CART --> CART

%% Cart to checkout step one
CART --> CLICK_CHECKOUT
CLICK_CHECKOUT --> CHECKOUT1

%% Optional remove item in cart
CART --> REMOVE_ITEM
REMOVE_ITEM --> CART

%% Checkout step one details
CHECKOUT1 --> ENTER_FIRSTNAME
ENTER_FIRSTNAME --> ENTER_LASTNAME
ENTER_LASTNAME --> ENTER_POSTALCODE
ENTER_POSTALCODE --> CLICK_CONTINUE
CLICK_CONTINUE --> SUBMIT_CHECKOUT1
SUBMIT_CHECKOUT1 --> CHECKOUT2

%% Checkout step two
CHECKOUT2 --> CLICK_FINISH
CLICK_FINISH --> SUBMIT_CHECKOUT2
SUBMIT_CHECKOUT2 --> CHECKOUTCOMPLETE

%% Checkout complete and logout
CHECKOUTCOMPLETE --> OPEN_MENU
OPEN_MENU --> CLICK_LOGOUT
CLICK_LOGOUT --> HOME

%% Home returns to login page
HOME --> LPAGE

%% Successful completion
CHECKOUTCOMPLETE --> ENDNODE
```
