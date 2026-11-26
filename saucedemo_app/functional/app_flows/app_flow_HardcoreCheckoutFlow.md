```mermaid
flowchart TD

%% Nodes
START([Start])
LPAGE[Login page loaded]
UINPUT(Enter username standard_user)
PINPUT(Enter password secret_sauce)
CLICKLOGIN(Click Login button)
SUBMITLOGIN[Submit login form]
AUTH{Credentials valid?}
AUTHOK[Create authenticated session]
AUTHFAIL[Show login error message]
RETRY(Review error and retry login)
INVENTORY[Inventory page displayed]
STOP([End])

%% Flow
START --> LPAGE
LPAGE --> UINPUT
UINPUT --> PINPUT
PINPUT --> CLICKLOGIN
CLICKLOGIN --> SUBMITLOGIN
SUBMITLOGIN --> AUTH

AUTH -->|Yes| AUTHOK
AUTHOK --> INVENTORY
INVENTORY --> STOP

AUTH -->|No| AUTHFAIL
AUTHFAIL --> RETRY
RETRY --> UINPUT
```