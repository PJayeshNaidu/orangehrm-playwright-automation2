<!-- Enriched from navigation_locator.json + app_flow_ContactUs.md -->

```mermaid
flowchart TD

%% Nodes
STARTNODE(( Start ))
A1(User opens hotel website)
S1[System loads homepage]
A2(User scrolls down page)
D1d291dca{"Is contact section visible"}
A3(User continues scrolling)
S2[System renders contact section in viewport]
D2d338b2f{"Is contact section fully loaded"}
S3[System loads contact form fields]
D3d3c5a82{"Any contact form validation errors"}
S4[System displays error messages]
A4(User reviews contact details)
A5(User enters name in contact form)
A6(User enters email in contact form)
A7(User enters phone in contact form)
A8(User enters subject in contact form)
A9(User enters description in contact form)
A10(User submits contact form)
D4dc3558b{"Is user navigating to admin panel"}
A11(User clicks Admin panel link)
S5[System loads admin login page]
A12(User enters admin username)
A13(User enters admin password)
A14(User submits admin login]
S6[System loads admin rooms page]
A15(User clicks logout]
S7[System returns to homepage]
STOPNODE(( End ))

%% Flow
STARTNODE --> A1
A1 --> S1
S1 --> A2
A2 --> D1

D1 -->|Yes| S2
D1 -->|No| A3
A3 --> D1

S2 --> D2
D2 -->|Yes| S3
D2 -->|No| S2

S3 --> A5
A5 --> A6
A6 --> A7
A7 --> A8
A8 --> A9
A9 --> A10

A10 --> D3
D3 -->|Yes| S4
D3 -->|No| A4

S4 --> A4
A4 --> D4

D4 -->|Yes| A11
D4 -->|No| STOPNODE

A11 --> S5
S5 --> A12
A12 --> A13
A13 --> A14
A14 --> S6
S6 --> A15
A15 --> S7
S7 --> A2
```
