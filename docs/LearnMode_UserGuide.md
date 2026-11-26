# Learn Mode User Guide
### Capture Application Scenarios + Verification Requirements
### (for Enhanced Learn Mode Recorder – `codegen_with_screenshots.js`)

---

## 1. Introduction

The **Enhanced Learn Mode** recorder allows SMEs, BAs, testers, and automation engineers to walk through an application manually and automatically capture:

- User interactions  
- Page navigations  
- Field metadata (labels, mandatory, readonly, dynamic, hidden, computed, etc.)  
- Popups, alerts, toasts, inline errors  
- Display-only fields  
- Business-rule messages  
- Human-marked verification points  
- Screenshots at every important event  
- A full JSON activity log + DOM snapshots  
- Scenario-specific data that feeds into automation pipeline

This Learn Mode is the **foundation for generating high-quality Test Scripts, POMs, Gherkin Feature files, and assertions** in later pipeline steps.

---

## 2. What Learn Mode Produces

A single run creates two artifacts inside:

```
<project>/raw_logs/
```

### 1️⃣ `app_json_<scenario>.json`
A structured JSON containing:

- Actions (click, navigation, input, form submit…)  
- DOM metadata snapshots  
- Popups & inline errors  
- Human-marked verification data  
- Display-only field values  
- Business-rule messages  
- Flattened enriched metadata  
- learn_enriched snapshots with full DOM models  

### 2️⃣ Screenshots Folder

```
raw_logs/app_json_<scenario>_screens/
    step_001_initial.png
    step_002_click_Login.png
    step_003_input_Amount.png
    ...
```

These screenshots are automatically used by:

- `generate_screens_json.py`
- `mapping_engine.py`
- `enrich_navigation_locator.py`
- `tstc_initial/enriched` generators
- `pw_spec_from_gherkin.py`

---

## 3. How to Run Learn Mode

### Basic command

```bash
node codegen_with_screenshots.js --project banking_app --scenario s001 --url http://localhost:3000
```

### Parameters

| Parameter | Explanation |
|----------|-------------|
| `--project` | Folder where raw_logs and scenario files are stored |
| `--scenario` | Scenario identifier (ex: s001, uc003, login_flow) |
| `--url` | Application base URL |

### Folder structure created

```
banking_app/
    raw_logs/
        app_json_s001.json
        app_json_s001_screens/
            step_001_initial.png
            step_002_click_Login.png
            ...
```

---

## 4. How to Capture a Scenario

Once the browser launches:

### Step 1 — Navigate through the application
Perform the entire flow manually:

- Login  
- Navigate to modules  
- Fill forms  
- Click buttons  
- Submit  
- Validate responses  

Every click, input, navigation, load, request, toast, modal is tracked.

---

## 5. How Verification Requirements Are Captured

Verification requirements = **assertions for test cases**, generated from:

- DOM attributes  
- UI behavior  
- Computed/display text  
- Popups / banners  
- Inline errors  
- Human-intent markings  

### ✔ Captured Automatically

| Verification Type | Example | Auto-Captured? |
|------------------|---------|----------------|
| Required field | “Amount is mandatory” | ✔ Yes |
| Readonly | “Order ID is readonly” | ✔ Yes |
| Visibility | “OTP field should appear after step 2” | ✔ Yes |
| Popup message | “Order submitted successfully” | ✔ Yes |
| Inline error | “Invalid Mobile Number” | ✔ Yes |
| Display text | “Balance: ₹10,000” | ✔ Yes |
| Form values | Input values | ✔ Yes |

---

## 6. How to Capture Human Intent (Verification Points)

Human intent = **SME-marked verification expectations**.

There are **4 ways** to manually mark verification points:

### 1️⃣ Shift + Click  
Marks the clicked element as a verification point.

### 2️⃣ Double-Click  
Marks value/text content for verification.

### 3️⃣ Right-Click → Context Menu  
Record verification marks using:

- Mark for verification  
- Mark mandatory  
- Mark popup  
- Mark error  
- Mark business rule  
- Mark navigation  

### 4️⃣ Floating Learn Panel  
Toggle marking mode:

```
Marking: ON / OFF
```

When ON: *every click automatically becomes a verification mark*.

---

## 7. What Gets Stored in Verification Marks

Inside `app_json_<scenario>.json`:

```json
"human_marked_verifications": [
  {
    "selector": "...",
    "label": "Amount",
    "value": "10000",
    "url": "/transfer",
    "step": 4,
    "timestamp": "...",
    "source": "human"
  }
],
"mandatory_marks": [...],
"popup_marks": [...],
"business_rule_marks": [...],
"navigation_marks": [...]
```

These feed:

- THEN steps in Gherkin  
- Assertions in Playwright  
- POM getter/validator methods  
- TSTC expected outcome sections  

---

## 8. What DOM Metadata is Captured

At each snap:

- label  
- normalized_label  
- selector  
- field_type (text/dropdown/date/number…)  
- readonly  
- required  
- visible/hidden  
- dynamic  
- value  
- pattern/min/max/maxlength  

This metadata powers:

- Locator enrichment  
- Smart mapping  
- Component detection  
- Required/readonly checks  
- TSTC output  

---

## 9. Capturing Popups, Alerts & Errors

Learn Mode automatically detects:

### Modals
`role="dialog"`, `.modal.show`, `[aria-modal="true"]`

### Toasts
`[role="alert"]`, `.toast.show`, `.notification`

### Inline Errors
`.invalid-feedback`, `.error`, `.field-error`

### Banners
`.banner-error`, `.banner-warning`, `.alert-danger`, `.alert-success`

Each entry is stored with structure:

```json
{
  "type": "toast",
  "severity": "info",
  "messageText": "Transfer successful",
  "selector": "...",
  "source": "learn"
}
```

---

## 10. Screenshots

Every interaction creates a screenshot like:

```
step_004_click_Submit.png
step_005_modal_confirmation.png
step_006_inline_error.png
```

Used for:

- OCR + DOM merging  
- Visual validation  
- Debugging scenarios  

---

## 11. Ending the Session

Close browser or press:

```
Ctrl + C
```

Recorder finalizes all files.

---

## 12. How Pipeline Uses Learn Mode Output

| Step | Module |
|------|--------|
| Create screen model | `generate_screens_json.py` |
| OCR + DOM mapping | `mapping_engine.py` |
| Locator enrichment | `enrich_navigation_locator.py` |
| MCP validation | `mcp_to_json.py` |
| Initial tests | `generate_ts_tc_initial.py` |
| Playwright specs | `pw_spec_from_gherkin.py` |
| POMs | `pom_generator.py` |
| Stepdefs | `stepdefs_from_gherkin.py` |

---

## 13. Best Practices

- Perform scenario slowly  
- Mark verification points intentionally  
- Wait for modals/toasts before proceeding  
- Use realistic test data  
- Include negative cases  

---

## 14. Summary

Learn Mode transforms manual app walkthroughs into:

- Rich JSON models  
- Automation-ready test artifacts  
- Reliable assertions  
- High-quality locators  
- Component detection  
- Screenshots for context  

This drastically reduces automation effort while increasing quality.

---
