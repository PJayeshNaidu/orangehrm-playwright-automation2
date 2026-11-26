```mermaid
flowchart TD

    %% Nodes
    START([Start])
    LP[Login Page]
    U1(Enter username john)
    P1(Enter password demo)
    LBTN(Click Log In)
    LSUB[Submit login form]
    AUTH{Login successful?}
    ERRMSG[Show login error]
    RETRY(Show login page again)

    OVP[Accounts Overview Page]
    TFNAV(Click Transfer Funds)
    TFP[Transfer Funds Page]
    AMT(Enter amount 250)
    TSUB(Click Transfer)
    TFPROC[Process transfer]
    TFRES{Transfer successful?}
    TFERR[Show transfer error]
    TFRETRY(Stay on Transfer Funds page)

    TFCOMP[Show Transfer Complete]
    LOGOUT(Click Log Out)
    LOPROC[Process logout]
    LPL[Login Page]
    STOPNODE([End])

    %% Flow
    START --> LP
    LP --> U1 --> P1 --> LBTN --> LSUB --> AUTH

    AUTH -->|Yes| OVP
    AUTH -->|No| ERRMSG --> RETRY --> LP

    OVP --> TFNAV --> TFP
    TFP --> AMT --> TSUB --> TFPROC --> TFRES

    TFRES -->|Yes| TFCOMP --> LOGOUT --> LOPROC --> LPL --> STOPNODE
    TFRES -->|No| TFERR --> TFRETRY --> TFP
```