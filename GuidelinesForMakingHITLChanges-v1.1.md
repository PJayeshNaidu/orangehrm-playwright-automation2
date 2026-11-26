# HITL Guidelines – Supporting Complex UI Controls  
## (Message-Only Assertions Driven by Test Data)

This document defines **Human-in-the-Loop (HITL)** changes required to support UI controls and behaviors that **cannot be reliably inferred during Learn phase**, and prescribes **strict rules for assertions**.

Covered scenarios:

1. Login using **email only (no password)** for `devuser`
2. **Repeat fields** (Multi-Fund investment – Fund Name & Amount)
3. **Hover-based navigation** (Manage menu)
4. **Message-only assertions at end of workflow**
5. **Assertions driven entirely by test data**

---

## Core Principles (Non-Negotiable)

### 1. HITL Is Intent, Not Automation Fix
- Learn captures **what happened**
- HITL captures **why it happened**
- HITL is **deliberate and explicit**

### 2. Pages Do Actions, Workflows Own Intent
- Page Objects → UI interactions only
- Workflows → business flow + assertions

### 3. Assertions Are Business-Level Only
Assertions are allowed **ONLY** to:
- Validate success / failure messages
- Confirm business outcome

Assertions are **NOT allowed** for:
- Field visibility
- DOM structure
- Dropdown presence
- Hover state
- UI layout

> UI is volatile. Messages are stable.

---

## HITL Artifacts and Responsibilities

| Artifact | Responsibility |
|-------|----------------|
| `navigation_locator.json` | Semantic UI structure |
| Custom Page Object (PoM) | UI actions only |
| Workflow PoM | Business flow + message assertion |
| Test Data | Source of truth for expected messages |
| Gherkin Feature | Business intent (no assertions) |

---

# 1. Login – Dev User (Email Only, No Password)

## Functional Behavior

- User selects **User Type = devuser**
- Email dropdown appears
- ❌ No password field
- Login completes

---

## 1.1 HITL – `navigation_locator.json`

```json
{
  "LoginPage": {
    "userTypeDropdown": {
      "type": "dropdown",
      "locator": "#user-type",
      "options": {
        "devuser": "DEV_USER",
        "regular": "REGULAR_USER"
      }
    },
    "devEmailDropdown": {
      "type": "dropdown",
      "locator": "#dev-email",
      "visibleWhen": {
        "userTypeDropdown": "devuser"
      }
    },
    "loginBtn": {
      "type": "button",
      "locator": "#login"
    }
  }
}


---

1.2 HITL – LoginPage.ts (No Assertions)

export class LoginPage extends BasePage {

  async login(data: {
    userType: string;
    email?: string;
    username?: string;
    password?: string;
  }) {

    await this.selectOption(
      this.locators.userTypeDropdown,
      data.userType
    );

    if (data.userType === "devuser") {
      await this.selectOption(
        this.locators.devEmailDropdown,
        data.email!
      );
    } else {
      await this.fill(this.locators.username, data.username!);
      await this.fill(this.locators.password, data.password!);
    }

    await this.click(this.locators.loginBtn);
  }
}


---

1.3 HITL – LoginWorkflow.ts (Message Assertion from Test Data)

export class LoginWorkflow {

  async execute(data: any) {
    await this.loginPage.login(data);

    if (data.expectedMessage) {
      await this.assertMessage(data.expectedMessage);
    }
  }
}


---

1.4 Test Data Example

{
  "userType": "devuser",
  "email": "dev1@company.com",
  "expectedMessage": "Welcome"
}


---

1.5 Gherkin Feature

Scenario: Login as dev user
  Given user logs in with:
    | userType | email            |
    | devuser  | dev1@company.com |


---

2. Repeat Fields – Multi-Fund Investment

Functional Behavior

User enters multiple fund rows

Each row has:

Fund Name (dropdown)

Amount (input)


Submission creates a request



---

2.1 HITL – navigation_locator.json

{
  "BulkInvestmentPage": {
    "fundRows": {
      "type": "repeat",
      "rowLocator": ".fund-row",
      "fields": {
        "fundName": {
          "type": "dropdown",
          "locator": ".fund-name"
        },
        "amount": {
          "type": "input",
          "locator": ".fund-amount"
        }
      }
    },
    "submitBtn": {
      "type": "button",
      "locator": "#submit"
    }
  }
}


---

2.2 HITL – BulkInvestmentPage.ts (No Assertions)

export class BulkInvestmentPage extends BasePage {

  async addFund(rowIndex: number, fundName: string, amount: string) {
    const row = this.getRepeatRow(this.locators.fundRows, rowIndex);
    await this.selectOption(row.fundName, fundName);
    await this.fill(row.amount, amount);
  }

  async submit() {
    await this.click(this.locators.submitBtn);
  }
}


---

2.3 HITL – BulkInvestmentWorkflow.ts (Message Assertion from Test Data)

export class BulkInvestmentWorkflow {

  async execute(data: any) {

    for (let i = 0; i < data.funds.length; i++) {
      await this.page.addFund(
        i,
        data.funds[i].fundName,
        data.funds[i].amount
      );
    }

    await this.page.submit();

    if (data.expectedMessage) {
      await this.assertMessage(data.expectedMessage);
    }
  }
}


---

2.4 Test Data Example

{
  "funds": [
    { "fundName": "ICICI Equity", "amount": "10000" },
    { "fundName": "HDFC Midcap", "amount": "15000" }
  ],
  "expectedMessage": "Request created successfully"
}


---

2.5 Gherkin Feature

Scenario: Multi fund investment
  Given user adds funds:
    | fundName      | amount |
    | ICICI Equity  | 10000  |
    | HDFC Midcap   | 15000  |


---

3. Hover Navigation – Manage Menu

Functional Behavior

User hovers on Manage

Sub-menu appears

User clicks target option

Target page loads



---

3.1 HITL – navigation_locator.json

{
  "DashboardPage": {
    "manageMenu": {
      "type": "hover",
      "locator": "#menu-manage"
    },
    "transactionsLink": {
      "type": "link",
      "locator": "a[href='/transactions']",
      "parent": "manageMenu"
    }
  }
}


---

3.2 HITL – DashboardPage.ts (No Assertions)

export class DashboardPage extends BasePage {

  async navigateToTransactions() {
    await this.hover(this.locators.manageMenu);
    await this.click(this.locators.transactionsLink);
  }
}


---

3.3 HITL – NavigationWorkflow.ts (Message Assertion from Test Data)

export class NavigationWorkflow {

  async execute(data: any) {
    await this.dashboardPage.navigateToTransactions();

    if (data.expectedMessage) {
      await this.assertMessage(data.expectedMessage);
    }
  }
}


---

3.4 Test Data Example

{
  "expectedMessage": "Transactions"
}


---

3.5 Gherkin Feature

Scenario: Navigate using Manage menu
  When user navigates to Transactions using Manage


---

BasePage – Message Assertion Helper

async assertMessage(expected: string | string[]) {
  const message = this.page.locator(
    ".toast-message, .alert-message, .notification"
  );

  if (Array.isArray(expected)) {
    let matched = false;
    for (const text of expected) {
      try {
        await expect(message).toContainText(text);
        matched = true;
        break;
      } catch {}
    }
    if (!matched) {
      throw new Error("Expected message not found");
    }
  } else {
    await expect(message).toContainText(expected);
  }
}


---

Assertion Placement Rules (Summary)

Layer	Assertions Allowed

Page Object	❌ No
BasePage	❌ No
Workflow	✅ Yes (messages only)
Feature file	❌ No



---

Execution Guidance

Change Type	Re-Learn	Re-Generate	Execute

Login devuser	❌	✅	✅
Repeat fields	❌	✅	✅
Hover navigation	❌	✅	✅



---

Final Takeaway

> HITL is how intent enters the system.
Test data is how expectations enter the system.



This design:

Keeps automation stable

Makes assertions data-driven

Avoids brittle UI checks

Scales across environments and UI changes



---

End of Document

