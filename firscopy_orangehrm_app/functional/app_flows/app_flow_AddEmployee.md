```mermaid
flowchart TD

%% Nodes
START([Start])

LP[Login Page]
UA_Login(Renter Admin credentials)
SP_Auth[Authenticate user]
DP_Dashboard[Dashboard Page]

UA_SearchDashboard(Renseigner dashboard search field)
UA_GotoMyInfo(Relier vers Mes Infos)
PD_MyDetails[My Details Page]
UA_BackToDashboard(Relier vers Dashboard)

UA_GotoPIM(Relier vers PIM module)
EL_Page[Employee List Page]
UA_ClickAdd(Relier vers Add employee)

AE_Page[Add Employee Page]
UA_EnterFirstName(Renseigner first name Sarah)
UA_EnterMiddleName(Renseigner middle name Jane)
UA_EnterLastName(Renseigner last name Conor)
UA_ClickSave(Relier vers Save)
SP_CreateEmployee[Create employee record]

PD_NewEmployee[New employee details page]
UA_GotoEmployeeList(Relier vers Employee List)

EL_SearchPage[Employee List Page after add]
UA_EnterSearch(Renseigner search Sarah Conor)
UA_ClickSearch(Relier vers Rechercher)
SP_SearchEmployee[Search employee list]
DEC_EmployeeFound{Employee found in list?}
SP_ShowResults[Display employee in search results]
SP_ShowNoResults[Display no results or message]

UA_ClickLogout(Relier vers Deconnexion)
LO_Page[Login Page after logout]

STOPNODE([End])

%% Flow
START --> LP

LP --> UA_Login
UA_Login --> SP_Auth

SP_Auth -->|Success| DP_Dashboard
SP_Auth -->|Failure| LP

DP_Dashboard --> UA_SearchDashboard
UA_SearchDashboard --> UA_GotoMyInfo
UA_GotoMyInfo --> PD_MyDetails

PD_MyDetails --> UA_BackToDashboard
UA_BackToDashboard --> DP_Dashboard

DP_Dashboard --> UA_GotoPIM
UA_GotoPIM --> EL_Page

EL_Page --> UA_ClickAdd
UA_ClickAdd --> AE_Page

AE_Page --> UA_EnterFirstName
UA_EnterFirstName --> UA_EnterMiddleName
UA_EnterMiddleName --> UA_EnterLastName
UA_EnterLastName --> UA_ClickSave
UA_ClickSave --> SP_CreateEmployee

SP_CreateEmployee --> PD_NewEmployee

PD_NewEmployee --> UA_GotoEmployeeList
UA_GotoEmployeeList --> EL_SearchPage

EL_SearchPage --> UA_EnterSearch
UA_EnterSearch --> UA_ClickSearch
UA_ClickSearch --> SP_SearchEmployee

SP_SearchEmployee --> DEC_EmployeeFound
DEC_EmployeeFound -->|Yes| SP_ShowResults
DEC_EmployeeFound -->|No| SP_ShowNoResults

SP_ShowResults --> UA_ClickLogout
SP_ShowNoResults --> UA_ClickLogout

UA_ClickLogout --> LO_Page
LO_Page --> STOPNODE
```