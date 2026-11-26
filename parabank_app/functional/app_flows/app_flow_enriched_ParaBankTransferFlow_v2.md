<!-- Enriched from navigation_locator.json + app_flow_ParaBankTransferFlow_v2.md -->

```mermaid
flowchart TD

  %% Nodes
STARTNODE(( Start ))
  LP[Login Page]
  PARAPAGE[ParabankPage]
  OVP[Accounts Overview Page]
  OVPHTM[ParabankOverviewHtmPage]
  TFP[Transfer Funds Page]
  TFHTM[ParabankTransferHtmPage]

  U1(Enter username john)
  P1(Enter password demo)
  LBTN(Click Log In)
  LSUB[Submit login form]
  AUTHd71c906{"Login successful"}
  ERRMSG[Show login error]
  RETRY(Show login page again)

  TFNAV(Click Transfer Funds)
  AMT(Enter amount 250)
  TSUB(Click Transfer)
  TFPROC[Process transfer]
  TFRESd181787{"Transfer successful"}
  TFERR[Show transfer error]
  TFRETRY(Stay on Transfer Funds page)

  TFCOMP[Show Transfer Complete]
  LOGOUT(Click Log Out)
  LOPROC[Process logout]
  LPL[Login Page]
STOPNODE(( End ))

  %% Flow
  STARTNODE --> LP
  LP --> PARAPAGE

  PARAPAGE --> U1 --> P1 --> LBTN --> LSUB --> AUTH

  AUTH -->|Yes| OVP
  AUTH -->|No| ERRMSG --> RETRY --> LP

  OVP --> OVPHTM
  OVPHTM --> TFNAV --> TFP
  TFP --> TFHTM

  TFHTM --> AMT --> TSUB --> TFPROC --> TFRES

  TFRES -->|Yes| TFCOMP --> LOGOUT --> LOPROC --> LPL --> STOPNODE
  TFRES -->|No| TFERR --> TFRETRY --> TFP
```
