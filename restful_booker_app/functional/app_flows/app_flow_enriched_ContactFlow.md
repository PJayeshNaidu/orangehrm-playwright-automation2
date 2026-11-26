<!-- Enriched from navigation_locator.json + app_flow_ContactFlow.md -->

```mermaid
flowchart TD

%% Nodes
START(( Start ))
A1(User opens hotel website)
S1[System loads homepage]
A2(User scrolls down page)
D1d217902{"Is contact section visible"}
S2[System renders contact section in viewport]
A3(User reviews contact information)

%% Contact form controls on HomePage
A4(User enters name)
S3[System captures name]
A5(User enters email)
S4[System captures email]
A6(User enters phone)
S5[System captures phone]
A7(User enters subject)
S6[System captures subject]
A8(User enters message]
S7[System captures message]
A9(User submits contact form)
S8[System processes contact submission]

%% Navigation to admin from HomePage
D2d6e9c85{"Does user navigate to admin panel"}
A10(User clicks admin panel link)
S9[System loads admin page]

%% Admin login flow
A11(User enters admin username)
S10[System captures admin username]
A12(User enters admin password)
S11[System captures admin password]
A13(User clicks login]
S12[System loads admin rooms page]

%% Admin rooms and logout
A14(User reviews admin rooms]
A15(User clicks logout]
S13[System logs out user and loads homepage]

STOP(( End ))

%% Flow
START --> A1
A1 --> S1
S1 --> A2
A2 --> D1

D1 -- Yes --> S2
S2 --> A3

%% Contact form interaction on HomePage
A3 --> A4
A4 --> S3
S3 --> A5
A5 --> S4
S4 --> A6
A6 --> S5
S5 --> A7
A7 --> S6
S6 --> A8
A8 --> S7
S7 --> A9
A9 --> S8

%% Option to navigate to admin panel from HomePage
S8 --> D2
A3 --> D2

D2 -- Yes --> A10
D2 -- No --> STOP

A10 --> S9

%% Admin login sequence
S9 --> A11
A11 --> S10
S10 --> A12
A12 --> S11
S11 --> A13
A13 --> S12

%% Admin rooms and logout back to HomePage
S12 --> A14
A14 --> A15
A15 --> S13
S13 --> A2

%% Loop when contact section not visible
D1 -- No --> A2
```
