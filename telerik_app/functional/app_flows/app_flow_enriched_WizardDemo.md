<!-- Enriched from navigation_locator.json + app_flow_WizardDemo.md -->

```mermaid
flowchart TD

%% Nodes
START(( Start ))
WIZPAGE[AspnetCore Wizard demo page]

U1(User opens Telerik Wizard demo)
S1[Wizard demo page loaded]

U2(User reviews account details step)
D1dcda727{"Account details valid and complete"}
S2[Show account details validation errors]
U3(User corrects account details)
U4(User clicks Next on account details step)

S3[Transition to personal information step]

U5(User enters full name aron)
U6(User enters country ger)
U7(User selects Germany from country list)
U8(User selects Female in gender group)
U9(User enters about text test)

D2d935037{"Personal information valid and complete"}
S4[Show personal information validation errors]
U10(User corrects personal information)
U11(User clicks Next on personal information step)

S5[Transition to payment and preferences step]

U12(User selects Visa payment type)
U13(User enters card number 1234 5678 9098 7654)
U14(User enters CSV number 234)
U15(User enters expiration date month slash 2222)
U16(User enters card holder name aron micheal)

D3d559e54{"Payment and preferences valid and complete"}
S5a[Show payment and preferences validation errors]
U17(User corrects payment and preferences)
U18(User clicks Done to submit wizard)

S6[Submit wizard form]
D4d069c68{"Submission successful"}
S6a[Show submission error]
U19(User reviews and retries submission)

S7[Show registration confirmation dialog]
U20(User clicks OK on confirmation dialog)

ENDNODE(( End ))

%% Navigation context nodes
NAV1[AspnetCoreWizardPage wait for Next button]
NAV2[AspnetCoreWizardPage Next button]
NAV3[AspnetCoreWizardPage Done button]
NAV4[AspnetCoreWizardPage OK button]

%% Flows
START --> U1 --> WIZPAGE --> S1 --> NAV1 --> U2 --> D1

D1 -->|Yes| U4
D1 -->|No| S2 --> U3 --> D1

U4 --> NAV2 --> S3 --> U5 --> U6 --> U7 --> U8 --> U9 --> D2

D2 -->|Yes| U11
D2 -->|No| S4 --> U10 --> D2

U11 --> S5 --> U12 --> U13 --> U14 --> U15 --> U16 --> D3

D3 -->|Yes| U18
D3 -->|No| S5a --> U17 --> D3

U18 --> NAV3 --> S6 --> D4

D4 -->|Yes| S7 --> U20 --> NAV4 --> ENDNODE
D4 -->|No| S6a --> U19 --> S6
```
