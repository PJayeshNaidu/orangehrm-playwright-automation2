```mermaid
flowchart TD

%% Nodes
START([Start])
LP[Login Page loaded]
U1(Enter username standard_user)
U2(Enter password secret_sauce)
U3(Click Login button)
SP1[Validate credentials]
D1{Credentials valid?}
SP2[Create user session]
SP3[Redirect to inventory page]
IP[Inventory Page loaded]
FAILNODE([Login failed])
STOP([End])

%% Flow
START --> LP
LP --> U1
U1 --> U2
U2 --> U3
U3 --> SP1
SP1 --> D1

D1 -- Yes --> SP2
SP2 --> SP3
SP3 --> IP
IP --> STOP

D1 -- No --> FAILNODE
FAILNODE --> STOP
```