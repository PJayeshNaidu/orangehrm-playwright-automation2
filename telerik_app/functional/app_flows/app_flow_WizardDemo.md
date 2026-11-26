```mermaid
flowchart TD

%% Nodes
START([Start])
N1(User opens Telerik Wizard demo)
P1[Wizard demo page loaded]

A1(User reviews initial account details step)
D1{Account details valid and complete?}
E1[Display validation errors for account details]
A2(User corrects account details)
A3(User clicks Next on account details step)

P2[Transition to personal information step]

A4(User enters full name aron)
A5(User enters country ger)
A6(User selects Germany from country list)
A7(User selects Female in gender group)
A8(User enters about text test)

D2{Personal information valid and complete?}
E2[Display validation errors for personal information]
A9(User corrects personal information)
A10(User clicks Next on personal information step)

P3[Transition to payment and preferences step]

A11(User selects Visa in payment type group)
A12(User enters card number 1234-5678-9098-7654)
A13(User enters CSV number 234)
A14(User enters expiration date month slash 2222)
A15(User enters card holder name aron micheal)

D3{Payment and preferences valid and complete?}
E3[Display validation errors for payment and preferences]
A16(User corrects payment and preferences)
A17(User clicks Done to submit wizard)

P4[Submit wizard form]
D4{Submission successful?}
E4[Display submission error]
A18(User reviews and retries submission)

P5[Show registration confirmation dialog]
A19(User clicks OK on confirmation dialog)

ENDNODE([End])

%% Flows
START --> N1 --> P1 --> A1 --> D1

D1 -- Yes --> A3
D1 -- No --> E1 --> A2 --> D1

A3 --> P2 --> A4 --> A5 --> A6 --> A7 --> A8 --> D2

D2 -- Yes --> A10
D2 -- No --> E2 --> A9 --> D2

A10 --> P3 --> A11 --> A12 --> A13 --> A14 --> A15 --> D3

D3 -- Yes --> A17
D3 -- No --> E3 --> A16 --> D3

A17 --> P4 --> D4

D4 -- Yes --> P5 --> A19 --> ENDNODE
D4 -- No --> E4 --> A18 --> P4
```