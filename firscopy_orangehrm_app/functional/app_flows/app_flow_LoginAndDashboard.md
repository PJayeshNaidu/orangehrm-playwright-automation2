```mermaid
flowchart TD

%% Nodes
START([Start])
LOGIN_PAGE[Login Page displayed]
U1(User views login form)
S1[System verifies login form elements]
D1{Username field visible?}
D2{Password field visible?}
D3{Login button visible?}

U2(User enters username Admin)
U3(User enters password admin123)
U4(User clicks Login button)
S2[System validates credentials]
D4{Credentials valid?}

DASHBOARD_PAGE[Dashboard Page displayed]
S3[System loads dashboard content]
U5(User views dashboard]
U6(User clicks Logout]
S4[System processes logout]
LOGIN_PAGE_RETURN[Login Page displayed after logout]
STOPNODE([End])

%% Flow
START --> LOGIN_PAGE
LOGIN_PAGE --> U1
U1 --> S1

S1 --> D1
D1 -->|Yes| D2
D1 -->|No| STOPNODE

D2 -->|Yes| D3
D2 -->|No| STOPNODE

D3 -->|Yes| U2
D3 -->|No| STOPNODE

U2 --> U3
U3 --> U4
U4 --> S2

S2 --> D4
D4 -->|Yes| DASHBOARD_PAGE
D4 -->|No| LOGIN_PAGE

DASHBOARD_PAGE --> S3
S3 --> U5
U5 --> U6
U6 --> S4
S4 --> LOGIN_PAGE_RETURN
LOGIN_PAGE_RETURN --> STOPNODE
```