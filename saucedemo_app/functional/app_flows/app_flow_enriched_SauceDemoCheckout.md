<!-- Enriched from navigation_locator.json + app_flow_SauceDemoCheckout.md -->

```mermaid
flowchart TD

%% Nodes
STARTNODE(( Start ))
LP[Login page]
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click login button)
SP1[Validate credentials]
D1d814f2e{"Credentials valid"}
SP2[Create user session]
SP3[Redirect to inventory page]
IP[Inventory page]
FAILNODE[Login failed]
STOP(( End ))

INV_PAGE[Inventory page]
INV_ADD(Click add to cart for backpack)
INV_CART[Cart badge shows items]
NAV_CART(Click cart badge)
CART_PAGE[Cart page]
CART_CHECKOUT(Click checkout)
CART_CONTINUE(Click continue shopping)
CART_REMOVE(Click remove item)

CHK1_PAGE[Checkout step one page]
CHK1_FIRST(Enter first name)
CHK1_LAST(Enter last name)
CHK1_POSTAL(Enter postal code)
CHK1_CONTINUE(Click continue)

CHK2_PAGE[Checkout step two page]
CHK2_FINISH(Click finish)

COMPLETE_PAGE[Checkout complete page]
COMPLETE_MENU(Click open menu)
COMPLETE_LOGOUT(Click logout)

SIGNUP_PAGE[Sign up page]
SIGNUP_HOME(Click back to home)

HOME_PAGE[Home page navigation]

%% Authored login flow
STARTNODE --> LP
LP --> U1
U1 --> U2
U2 --> U3
U3 --> SP1
SP1 --> D1

D1 -->|Yes| SP2
SP2 --> SP3
SP3 --> IP
IP --> STOP

D1 -->|No| FAILNODE
FAILNODE --> STOP

%% Navigation aligned with pages
LP --> HOME_PAGE

HOME_PAGE --> INV_PAGE
HOME_PAGE --> SIGNUP_PAGE
HOME_PAGE --> COMPLETE_PAGE

SIGNUP_PAGE --> SIGNUP_HOME
SIGNUP_HOME --> HOME_PAGE

INV_PAGE --> INV_ADD
INV_ADD --> INV_CART
INV_CART --> NAV_CART
NAV_CART --> CART_PAGE

CART_PAGE --> CART_CHECKOUT
CART_CHECKOUT --> CHK1_PAGE
CART_PAGE --> CART_CONTINUE
CART_CONTINUE --> INV_PAGE
CART_PAGE --> CART_REMOVE

CHK1_PAGE --> CHK1_FIRST
CHK1_FIRST --> CHK1_LAST
CHK1_LAST --> CHK1_POSTAL
CHK1_POSTAL --> CHK1_CONTINUE
CHK1_CONTINUE --> CHK2_PAGE

CHK2_PAGE --> CHK2_FINISH
CHK2_FINISH --> COMPLETE_PAGE

COMPLETE_PAGE --> COMPLETE_MENU
COMPLETE_MENU --> COMPLETE_LOGOUT
COMPLETE_LOGOUT --> HOME_PAGE
```
