```mermaid
flowchart TD

%% Nodes
START([Start])
LP[Login Page Loaded]

UA1((User))
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click Login button)

S1[Validate credentials]
D1{Credentials valid?}

S2[Create user session]
S3[Redirect to Inventory page]

ERR1[Show error message invalid username or password]
U4(Allow user to retry login)

STOPNODE([End])

%% Flow
START --> LP
LP --> UA1
UA1 --> U1
U1 --> U2
U2 --> U3
U3 --> S1
S1 --> D1

D1 -->|Yes| S2
S2 --> S3
S3 --> STOPNODE

D1 -->|No| ERR1
ERR1 --> U4
U4 --> U1
```