<!-- Enriched from navigation_locator.json + app_flow_AddEmployee.md -->

```mermaid
flowchart TD

%% Nodes
STARTNODE(( Start ))

LP[Login Page]
UA_Login(Renter admin login)
SP_Auth[Authenticate user]

DP_Dashboard[Dashboard]
UA_SearchDashboard(Renseigner dashboard search field)
UA_GotoMyInfo(Go to My Info)
PD_MyDetails[My Details]
UA_BackToDashboard(Back to Dashboard)

UA_GotoPIM(Go to PIM)
EL_Page[Employee List]
UA_ClickAdd(Add employee)

AE_Page[Add Employee]
UA_EnterFirstName(Enter first name Sarah)
UA_EnterMiddleName(Enter middle name Jane)
UA_EnterLastName(Enter last name Conor)
UA_ClickSave(Save new employee)
SP_CreateEmployee[Create employee record]

PD_NewEmployee[New employee details]
UA_GotoEmployeeList(Go to Employee List)

EL_SearchPage[Employee List after add]
UA_EnterSearch(Enter search Sarah Conor)
UA_ClickSearch(Search employees)
SP_SearchEmployee[Search employee list]
DEC_EmployeeFoundd44e6b1{"Employee found in list"}
SP_ShowResults[Display employee in search results]
SP_ShowNoResults[Display no results or message]

UA_ClickLogout(Logout)
LO_Page[Login Page after logout]

%% Technical navigation pages
NAV_LoginPage[WebPhpLoginPage]
NAV_DashboardPage[WebPhpDashboardPage]
NAV_DashboardIndex[WebIndexPhpDashboardIndexPage]
NAV_PersonalDetailsPage[WebPhpPimViewPersonalDetailsEmpNumberPage]
NAV_PersonalDetailsIndex[WebIndexPhpPimViewpersonaldetailsEmpnumberPage]
NAV_EmployeeListPage[WebPhpPimViewEmployeeListPage]
NAV_AddEmployeePage[WebPhpPimAddEmployeePage]
NAV_EmployeeListIndex[WebIndexPhpPimViewemployeelistPage]

STOPNODE(( End ))

%% Auth and entry
STARTNODE --> LP
LP --> NAV_LoginPage
NAV_LoginPage --> UA_Login
UA_Login --> SP_Auth

SP_Auth -->|Success| DP_Dashboard
SP_Auth -->|Failure| LP

%% Dashboard and My Info
DP_Dashboard --> NAV_DashboardPage
NAV_DashboardPage --> DP_Dashboard

DP_Dashboard --> UA_SearchDashboard
UA_SearchDashboard --> UA_GotoMyInfo
UA_GotoMyInfo --> PD_MyDetails
PD_MyDetails --> NAV_PersonalDetailsPage
NAV_PersonalDetailsPage --> PD_MyDetails

PD_MyDetails --> UA_BackToDashboard
UA_BackToDashboard --> DP_Dashboard

%% Navigate to PIM and employee list
DP_Dashboard --> UA_GotoPIM
UA_GotoPIM --> EL_Page
EL_Page --> NAV_EmployeeListPage
NAV_EmployeeListPage --> EL_Page

%% Add employee
EL_Page --> UA_ClickAdd
UA_ClickAdd --> AE_Page
AE_Page --> NAV_AddEmployeePage
NAV_AddEmployeePage --> AE_Page

AE_Page --> UA_EnterFirstName
UA_EnterFirstName --> UA_EnterMiddleName
UA_EnterMiddleName --> UA_EnterLastName
UA_EnterLastName --> UA_ClickSave
UA_ClickSave --> SP_CreateEmployee

SP_CreateEmployee --> PD_NewEmployee
PD_NewEmployee --> NAV_PersonalDetailsPage
NAV_PersonalDetailsPage --> PD_NewEmployee

%% Return to employee list after add
PD_NewEmployee --> UA_GotoEmployeeList
UA_GotoEmployeeList --> EL_SearchPage
EL_SearchPage --> NAV_EmployeeListPage
NAV_EmployeeListPage --> EL_SearchPage

%% Search for newly added employee
EL_SearchPage --> UA_EnterSearch
UA_EnterSearch --> UA_ClickSearch
UA_ClickSearch --> SP_SearchEmployee
SP_SearchEmployee --> DEC_EmployeeFound

DEC_EmployeeFound -->|Yes| SP_ShowResults
DEC_EmployeeFound -->|No| SP_ShowNoResults

%% Logout paths
SP_ShowResults --> UA_ClickLogout
SP_ShowNoResults --> UA_ClickLogout

UA_ClickLogout --> LO_Page
LO_Page --> NAV_LoginPage
NAV_LoginPage --> LO_Page
LO_Page --> STOPNODE
```
