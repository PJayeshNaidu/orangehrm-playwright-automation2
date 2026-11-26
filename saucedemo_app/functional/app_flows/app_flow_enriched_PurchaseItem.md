<!-- Enriched from navigation_locator.json + app_flow_PurchaseItem.md -->

```mermaid
flowchart TD

%% Nodes
STARTNODE(( Start ))
ENDNODE(( End ))

%% Pages
HOME_PAGE[Login Page]
INVENTORY_PAGE[Inventory Page]
CART_PAGE[Cart Page]
CHECKOUT_INFO_PAGE[Checkout Info Page]
CHECKOUT_OVERVIEW_PAGE[Checkout Overview Page]
CHECKOUT_COMPLETE_PAGE[Checkout Complete Page]
LOGOUT_PAGE[Logged Out State]

%% User actions
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click Login)
U4(Review credentials and retry)

U5(Click Add to cart for Sauce Labs Backpack)
U6(Click Cart icon)

U7(Click Checkout)

U8(Enter first name John)
U9(Enter last name Doe)
U10(Enter zip code 12345)
U11(Click Continue)
U12(Correct checkout info and resubmit)

U13(Click Finish)

U14(Verify message Thank you for your order)
U15(Click Open Menu)
U16(Click Logout)

%% System processes
S1[Validate login credentials]
S2[Update cart with backpack]
S3[Validate checkout info]
S4[Process order]
S5[Render confirmation page]

%% Decisions
D1d69410b{"Login credentials valid"}
D2d9cd8a7{"Checkout info valid"}
D3d57577b{"Confirmation message visible"}

%% Errors
E1(( Show login error ))
E2(( Show checkout validation error ))
E3(( Report missing confirmation ))

%% Navigation structure pages (from locator info)
NAV_HOME[HomePage]
NAV_INVENTORY[InventoryHtmlPage]
NAV_CART[CartHtmlPage]
NAV_CHECKOUT_STEP_ONE[CheckoutStepOneHtmlPage]
NAV_CHECKOUT_STEP_TWO[CheckoutStepTwoHtmlPage]
NAV_CHECKOUT_COMPLETE[CheckoutCompleteHtmlPage]

%% Main authored flow
STARTNODE --> HOME_PAGE
HOME_PAGE --> U1 --> U2 --> U3 --> S1 --> D1

D1 -->|Yes| INVENTORY_PAGE
D1 -->|No| E1 --> U4 --> HOME_PAGE

INVENTORY_PAGE --> U5 --> S2 --> U6 --> CART_PAGE
CART_PAGE --> U7 --> CHECKOUT_INFO_PAGE

CHECKOUT_INFO_PAGE --> U8 --> U9 --> U10 --> U11 --> S3 --> D2

D2 -->|Yes| CHECKOUT_OVERVIEW_PAGE
D2 -->|No| E2 --> U12 --> CHECKOUT_INFO_PAGE

CHECKOUT_OVERVIEW_PAGE --> U13 --> S4 --> CHECKOUT_COMPLETE_PAGE
CHECKOUT_COMPLETE_PAGE --> S5 --> D3

D3 -->|Yes| U14 --> U15 --> U16 --> LOGOUT_PAGE --> ENDNODE
D3 -->|No| E3 --> ENDNODE

%% Navigation alignment with locator-based pages
HOME_PAGE --- NAV_HOME
INVENTORY_PAGE --- NAV_INVENTORY
CART_PAGE --- NAV_CART
CHECKOUT_INFO_PAGE --- NAV_CHECKOUT_STEP_ONE
CHECKOUT_OVERVIEW_PAGE --- NAV_CHECKOUT_STEP_TWO
CHECKOUT_COMPLETE_PAGE --- NAV_CHECKOUT_COMPLETE

NAV_HOME --> NAV_INVENTORY
NAV_INVENTORY --> NAV_CART
NAV_CART --> NAV_CHECKOUT_STEP_ONE
NAV_CHECKOUT_STEP_ONE --> NAV_CHECKOUT_STEP_TWO
NAV_CHECKOUT_STEP_TWO --> NAV_CHECKOUT_COMPLETE
NAV_CHECKOUT_COMPLETE --> NAV_HOME
```
