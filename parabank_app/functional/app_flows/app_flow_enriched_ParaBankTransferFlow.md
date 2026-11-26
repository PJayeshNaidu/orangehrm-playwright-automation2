<!-- Enriched from navigation_locator.json + app_flow_ParaBankTransferFlow.md -->

```mermaid
flowchart TD

    %% Nodes
STARTNODE(( Start ))
    LP[Login Page]
    LPAPP[ParabankPage Application Shell]
    UA1(Enter username john)
    UA2(Enter password demo)
    UA3(Click Log In)
    SP1[Submit login form]
    DP1db3678a{"Login successful"}
    LPERR[Show login error message]
    UA3B(Review credentials and retry)

    OV[Accounts Overview Page]
    OVAPP[ParabankOverviewHtmPage]

    UA4(Click Transfer Funds)
    TF[Transfer Funds Page]
    TFAPP[ParabankTransferHtmPage]
    UA5(Enter transfer amount 250)
    UA6(Click Transfer)
    SP2[Submit transfer form]
    DP2d8b07f8{"Transfer successful"}
    TFERR[Show transfer error message]
    UA6B(Adjust transfer details and retry)

    TC[Transfer Complete Page]
    UA7(Click Log Out)
    SP3[Logout process]
    LP2[Login Page after logout]
ENDNODE(( End ))

    %% Start and initial navigation
    STARTNODE --> LP
    LP --> LPAPP

    %% Login flow
    LPAPP --> UA1
    UA1 --> UA2
    UA2 --> UA3
    UA3 --> SP1
    SP1 --> DP1

    DP1 -->|Yes| OV
    DP1 -->|No| LPERR

    LPERR --> UA3B
    UA3B --> UA1

    %% Overview and navigation to Transfer Funds
    OV --> OVAPP
    OVAPP --> UA4
    UA4 --> TF

    %% Transfer flow
    TF --> TFAPP
    TFAPP --> UA5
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
    LP2 --> ENDNODE
```
