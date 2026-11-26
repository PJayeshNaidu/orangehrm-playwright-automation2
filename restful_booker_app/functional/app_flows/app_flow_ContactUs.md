```mermaid
flowchart TD

%% Nodes
START([Start])
A1(User opens hotel website)
S1[System loads homepage]
A2(User scrolls down page)
D1{Is contact section visible?}
A3(User continues scrolling)
S2[System renders contact section in viewport]
D2{Is contact section fully loaded?}
S3[System loads contact form fields]
D3{Any contact form validation errors?}
S4[System displays error messages]
A4(User reviews contact details)
STOP([End])

%% Flow
START --> A1
A1 --> S1
S1 --> A2
A2 --> D1

D1 -- Yes --> S2
D1 -- No --> A3
A3 --> D1

S2 --> D2
D2 -- Yes --> S3
D2 -- No --> S2

S3 --> D3
D3 -- Yes --> S4
D3 -- No --> A4

S4 --> A4
A4 --> STOP
```