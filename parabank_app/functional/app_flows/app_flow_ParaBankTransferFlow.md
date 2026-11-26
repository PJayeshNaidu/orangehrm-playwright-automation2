```mermaid
flowchart TD

    %% Nodes
    START([Start])
    LP[Login Page]
    UA1(Enter username john)
    UA2(Enter password demo)
    UA3(Click Log In)
    SP1[Form submit login]
    DP1{Login successful?}
    LPERR[Login error message]
    UA3B(Review credentials and retry)
    OV[Accounts Overview Page]
    UA4(Click Transfer Funds)
    TF[Transfer Funds Page]
    UA5(Enter amount 250)
    UA6(Click Transfer)
    SP2[Form submit transferForm]
    DP2{Transfer successful?}
    TFERR[Transfer error message]
    UA6B(Adjust transfer details and retry)
    TC[Transfer Complete Page]
    UA7(Click Log Out)
    SP3[Logout process]
    LP2[Login Page]
    STOPNODE([End])

    %% Flow
    START --> LP

    %% Login flow
    LP --> UA1
    UA1 --> UA2
    UA2 --> UA3
    UA3 --> SP1
    SP1 --> DP1

    DP1 -->|Yes| OV
    DP1 -->|No| LPERR

    LPERR --> UA3B
    UA3B --> UA1

    %% Navigate to Transfer Funds
    OV --> UA4
    UA4 --> TF

    %% Transfer flow
    TF --> UA5
    UA5 --> UA6
    UA6 --> SP2
    SP2 --> DP2

    DP2 -->|Yes| TC
    DP2 -->|No| TFERR

    TFERR --> UA6B
    UA6B --> UA5

    %% Logout flow
    TC --> UA7
    UA7 --> SP3
    SP3 --> LP2
    LP2 --> STOPNODE
```