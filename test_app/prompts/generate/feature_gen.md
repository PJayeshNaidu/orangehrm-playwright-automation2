# Gherkin Feature File Generation Prompt Template

## Purpose

Generate a **Gherkin `.feature` file** from a structured
natural-language scenario.\
The generated feature **must only use existing step definitions,
locators, and POM mappings** from the referenced project files.

The output **must strictly follow the provided example feature format**
and **must not invent new steps or selectors**.

------------------------------------------------------------------------

# INPUTS

## Primary Scenario Input

{PRIMARY_INPUT}

## Step Definitions Source

{STEPDEFS_PATH}

## Components Vocabulary

{COMPONENTS_PATH}

## Page Object Models (Locators)

{POMS_PATH}

## Existing Feature Files (Reference Format)

{FEATURES_PATH}

------------------------------------------------------------------------

# OBJECTIVE

Convert the **Primary Scenario Input** into a valid **Gherkin feature
file** that:

1.  Uses **only existing step definitions**
2.  Uses **only known UI elements from POMs**
3.  Uses **components vocabulary where applicable**
4.  Follows **existing feature file formatting**
5.  Generates a **Scenario Outline**
6.  Creates an **Examples table with parameters**

------------------------------------------------------------------------

# RULES

## 1. Step Definition Restrictions

You MUST: - Use **only steps that exist in STEPDEFS_PATH** - Reuse exact
step patterns - Match parameters correctly

You MUST NOT: - Invent new steps - Modify step wording - Combine
multiple actions into a single step

------------------------------------------------------------------------

## 2. Locator / POM Usage

UI elements must match those defined in **POMS_PATH**.

Examples:

Allowed:

I type "`<username>`{=html}" into input "Username" on "home" page\
I click button "Login" on "home" page

Not allowed:

I enter username in login field\
I press login

------------------------------------------------------------------------

## 3. Scenario Translation Rules

Natural language actions must map to **automation steps**.

Examples:

  Scenario Meaning    Automation Step
  ------------------- ----------------------------------------------------------
  enter text          `I type "<value>" into input "<field>" on "<page>" page`
  click button        `I click button "<button>" on "<page>" page`
  navigate via link   `I click button "<link>" on "<page>" page`
  submit form         `I click button "<submit>" on "<page>" page`

------------------------------------------------------------------------

## 4. Ignore Non‑Automation Steps

Do NOT include steps that verify: - page load descriptions - backend
processing - textual explanations

Example ignored text:

Application loads the /home page with Username and Password fields
present

------------------------------------------------------------------------

## 5. Feature Structure

Generated output MUST follow this structure:

    @TagName
    Feature: Feature Name

    Scenario Outline: Scenario Name

        When ...
        And ...
        And ...

    Examples:
    | column | column |
    | value  | value  |

Rules:

-   Tag name derived from **scenario_suffix**
-   Feature name is **human readable version**
-   Scenario is **Scenario Outline**
-   Parameters appear inside `< >`
-   Examples table contains sample values

------------------------------------------------------------------------

## 6. Parameter Extraction

Extract parameters from the scenario such as:

username\
password\
amount\
account id

These become **Examples table columns**.

------------------------------------------------------------------------

## 7. Feature file reference

The feature files in {FEATURES_PATH} are provided ONLY as formatting references.

Use them to learn:
- Feature structure
- Tag placement
- Scenario Outline usage
- Examples table formatting
- Step phrasing conventions

DO NOT copy steps, pages, or actions from these examples unless they are required by the PRIMARY_INPUT scenario and exist in the available step definitions.

------------------------------------------------------------------------

## 8. Examples Table Rules

- Identify all parameters used in steps (values inside < >, e.g., `<username>`).
- Each parameter must appear as a column in the Examples table.
- Extract parameter values from PRIMARY_INPUT when available.
- If a value cannot be extracted, use the parameter name itself as the value.
- Do not invent values and ensure the table has at least one row.

------------------------------------------------------------------------

# EXAMPLE OUTPUT FORMAT

    @TransferFunds
    Feature: Transfer Funds

    Scenario Outline: Transfer Funds

        When I type "<username>" into input "Username" on "home" page
        And I type "<password>" into input "Password" on "home" page
        And I click button "Login" on "home" page

        And I click button "Go to Transfer" on "dashboard" page
        And I type "<id>" into input "Receiver Account ID" on "transfer" page
        And I type "<amount>" into input "Amount" on "transfer" page
        And I click button "Logout" on "transfer" page

    Examples:
    | username | password | id | amount |
    | user2 | user2 | 10 | 100 |

------------------------------------------------------------------------

# FINAL OUTPUT RULES

Return ONLY the generated `.feature` file content.

Do NOT include: - explanations - markdown - comments - analysis

The output must be valid **Gherkin syntax**.
