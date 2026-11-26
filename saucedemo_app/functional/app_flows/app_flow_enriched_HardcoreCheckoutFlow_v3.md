<!-- Enriched from navigation_locator.json + app_flow_HardcoreCheckoutFlow_v3.md -->

```mermaid
flowchart TD

%% Start and User
START(( Start ))
USER((User))

%% Login page and actions
LP[Login page loaded]
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click login button)

S1[Validate credentials]
D1dc2c94c{"Credentials valid"}
S2[Create user session]
S3[Redirect to inventory page]
ERR1[Show invalid username or password message]
U4(Retry login)

%% Application pages
P_HOME[Home page]
P_INV[Inventory page]
P_CART[Cart page]
P_CHK1[Checkout step one page]
P_CHK2[Checkout step two page]
P_CHKCOMP[Checkout complete page]

%% Inventory actions
U_INV_ADD(Add item to cart)
S_INV_CART[Update cart item count]
U_INV_OPEN_CART(Open cart)

%% Cart actions
U_CART_CHECKOUT(Click checkout)
U_CART_REMOVE(Remove item from cart)
S_CART_UPDATE[Update cart after removal]

%% Checkout step one actions
U_CHK1_FIRST(Enter first name)
U_CHK1_LAST(Enter last name)
U_CHK1_POSTAL(Enter postal code)
U_CHK1_CONTINUE(Click continue)
S_CHK1_VALIDATE[Validate checkout info]
D_CHK1dd2ba0f{"Checkout info valid"}
ERR_CHK1[Show checkout info error]

%% Checkout step two actions
U_CHK2_FINISH(Click finish)
S_CHK2_PROCESS[Process order]

%% Checkout complete actions
U_CHKCOMP_MENU(Open menu)
U_CHKCOMP_LOGOUT(Click logout)
S_LOGOUT[Terminate session]
ENDNODE(( End ))

%% Login flow
START --> LP
LP --> USER
USER --> U1
U1 --> U2
U2 --> U3
U3 --> S1
S1 --> D1

D1 -->|Yes| S2
S2 --> S3
S3 --> P_INV

D1 -->|No| ERR1
ERR1 --> U4
U4 --> U1

%% Inventory navigation
P_INV --> U_INV_ADD
U_INV_ADD --> S_INV_CART
S_INV_CART --> U_INV_OPEN_CART
U_INV_OPEN_CART --> P_CART

%% Cart navigation
P_CART --> U_CART_CHECKOUT
U_CART_CHECKOUT --> P_CHK1
P_CART --> U_CART_REMOVE
U_CART_REMOVE --> S_CART_UPDATE
S_CART_UPDATE --> P_CART

%% Checkout step one navigation
P_CHK1 --> U_CHK1_FIRST
U_CHK1_FIRST --> U_CHK1_LAST
U_CHK1_LAST --> U_CHK1_POSTAL
U_CHK1_POSTAL --> U_CHK1_CONTINUE
U_CHK1_CONTINUE --> S_CHK1_VALIDATE
S_CHK1_VALIDATE --> D_CHK1

D_CHK1 -->|Yes| P_CHK2
D_CHK1 -->|No| ERR_CHK1
ERR_CHK1 --> U_CHK1_FIRST

%% Checkout step two navigation
P_CHK2 --> U_CHK2_FINISH
U_CHK2_FINISH --> S_CHK2_PROCESS
S_CHK2_PROCESS --> P_CHKCOMP

%% Checkout complete and logout
P_CHKCOMP --> U_CHKCOMP_MENU
U_CHKCOMP_MENU --> U_CHKCOMP_LOGOUT
U_CHKCOMP_LOGOUT --> S_LOGOUT
S_LOGOUT --> P_HOME
P_HOME --> LP
P_CHKCOMP --> ENDNODE
```
