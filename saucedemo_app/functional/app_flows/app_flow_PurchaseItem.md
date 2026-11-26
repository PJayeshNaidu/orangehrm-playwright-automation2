```mermaid
flowchart TD

%% Nodes
START([Start])
LOGIN_PAGE[Login Page]
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click Login)
S1[Validate credentials]
D1{Credentials valid?}
E1([Show login error])
U4(Review credentials and retry)
INVENTORY_PAGE[Inventory Page]
U5(Click Add to cart for Sauce Labs Backpack)
S2[Update cart with backpack]
U6(Click Cart icon)
CART_PAGE[Cart Page]
U7(Click Checkout)
CHECKOUT_INFO_PAGE[Checkout Info Page]
U8(Enter First Name John)
U9(Enter Last Name Doe)
U10(Enter Zip Code 12345)
U11(Click Continue)
S3[Validate checkout info]
D2{Checkout info valid?}
E2([Show validation error])
U12(Correct info and resubmit)
CHECKOUT_OVERVIEW_PAGE[Checkout Overview Page]
U13(Click Finish)
S4[Process order]
CHECKOUT_COMPLETE_PAGE[Checkout Complete Page]
S5[Render confirmation page]
D3{Confirmation message visible?}
E3([Report missing confirmation])
U14(Verify message Thank you for your order!)
U15(Click Open Menu)
U16(Click Logout)
LOGOUT_PAGE[Logged Out State]
STOPNODE([End])

%% Flows
START --> LOGIN_PAGE
LOGIN_PAGE --> U1 --> U2 --> U3 --> S1
S1 --> D1

D1 -- Yes --> INVENTORY_PAGE
D1 -- No --> E1 --> U4 --> LOGIN_PAGE

INVENTORY_PAGE --> U5 --> S2 --> U6 --> CART_PAGE
CART_PAGE --> U7 --> CHECKOUT_INFO_PAGE

CHECKOUT_INFO_PAGE --> U8 --> U9 --> U10 --> U11 --> S3
S3 --> D2

D2 -- Yes --> CHECKOUT_OVERVIEW_PAGE
D2 -- No --> E2 --> U12 --> CHECKOUT_INFO_PAGE

CHECKOUT_OVERVIEW_PAGE --> U13 --> S4 --> CHECKOUT_COMPLETE_PAGE
CHECKOUT_COMPLETE_PAGE --> S5 --> D3

D3 -- Yes --> U14 --> U15 --> U16 --> LOGOUT_PAGE --> STOPNODE
D3 -- No --> E3 --> STOPNODE
```