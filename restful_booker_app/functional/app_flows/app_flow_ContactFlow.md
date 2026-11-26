```mermaid
flowchart TD

%% Nodes
START([Start])
A1(User opens hotel website)
S1[System loads homepage]
A2(User scrolls down page)
D1{Is contact section visible?}
S2[System renders contact section in viewport]
A3(User reviews contact information)
STOP([End])

%% Flow
START --> A1
A1 --> S1
S1 --> A2
A2 --> D1

D1 -- Yes --> S2
S2 --> A3
A3 --> STOP

D1 -- No --> A2
```