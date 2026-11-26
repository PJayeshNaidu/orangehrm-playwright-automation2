# Test Automation Framework — Architecture & Design

> **Single source of truth.** This document supersedes the previous two
> separate docs (`ARCHITECTURE.md` "with components" and
> `ARCHITECTURE_NO_COMPONENTS.md`). The framework now supports **both**
> models through one unified `BasePage`. Use the section
> [Two Modes, One Engine](#two-modes-one-engine) to understand which mode a
> given page object is using.

## Overview

This framework uses **playwright-bdd** to compile Gherkin `.feature` files into
Playwright tests. It follows a layered architecture where **step definitions**
route through **page objects**, which delegate to a **`BasePage` retry loop**.

`BasePage.performAction` resolves a field, then attempts each locator strategy
in order. It supports two resolution paths within the same loop:

- **Component-based** — if the field declares a `component` and a matching
  component fixture is supplied, the action is delegated to the reusable
  component library (`Button`, `Input`, etc.).
- **Native (component-free)** — `BasePage` resolves a Playwright `Locator`
  directly via `resolveLocator` and performs the action via
  `performNativeAction`.

The native path is **also the fallback** for the component path: if a component
is declared but its attempts fail (or the component/action is unavailable),
`performAction` continues into the native loop using the same strategy list.

---

## Two Modes, One Engine

The single deciding factor is whether a `FieldStrategy` carries a usable
`component`. The `component` field is **optional**.

| | Component-based mode | Native (component-free) mode |
|---|---|---|
| `FieldStrategy.component` | set, e.g. `"button"` | omitted, or `"none"` |
| Component fixture required | yes, in `components` map | no |
| Who resolves the locator | the component class | `BasePage.resolveLocator` |
| Who performs the action | the component method | `BasePage.performNativeAction` |
| Fallback if it fails | native loop (same strategies) | none — throws after last strategy |

A page object can mix both: some fields declare a `component`, others don't.
`performAction` decides per field at runtime.

```typescript
// Component-based field
this.fieldStrategies["Dev Login"] = {
  component: "button",
  strategies: [
    { type: "text", value: "Dev Login" },
    { type: "role", value: "Dev Login", role: "button" },
  ],
};

// Native field — no component key
this.fieldStrategies["devUser"] = {
  strategies: [
    { type: "id", value: "devUser" },
    { type: "placeholder", value: "Select Dev User" },
  ],
};
```

---

## End-to-End Flow

```
Feature File (.feature)
        │
        ▼
playwright-bdd (npx bddgen)
        │  compiles Gherkin into .spec.js
        ▼
Generic Step Definition (generic.steps.ts)
        │  getPage(pages, pageName).performAction(action, fieldKey, components, ...args)
        ▼
Page Object (e.g. HomePage) — inherits BasePage, holds fieldStrategies
        ▼
BasePage.performAction()
        │  resolveFieldKey(fieldKey) → FieldStrategy
        │  hasValidComponent ?
        │     ├─ yes → component loop  (component.method(value))
        │     │           └─ on failure, fall through ↓
        │     └─ no  → native loop     (resolveLocator → performNativeAction)
        ▼
Browser (Playwright)
```

---

## Concrete Routing: Single Line Trace

Tracing `And I click button "Dev Login" on "login" page` through every layer:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ FEATURE FILE                                                                │
│   And I click button "Dev Login" on "login" page                            │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ PLAYWRIGHT-BDD (npx bddgen)                                                 │
│   Compiles to .features-gen/.../feature.spec.js:                            │
│     await And('I click button "Dev Login" on "login" page',                 │
│               null, { pages, components });                                 │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ STEP DEFINITION — generic.steps.ts                                          │
│   Matches:  'I click button {string} on {string} page'                      │
│   Receives: fieldKey = "Dev Login", pageName = "login"                      │
│   Resolves: getPage(pages, "login") → page object instance                  │
│   Calls:    .performAction('click', 'Dev Login', components)                │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ PAGE OBJECT (extends BasePage)                                              │
│   No methods of its own — performAction is inherited.                       │
│   Constructor populated this.fieldStrategies["Dev Login"].                  │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ BASE PAGE — performAction('click', 'Dev Login', components)                 │
│                                                                             │
│ 1. resolveFieldKey("Dev Login") → { strategy, resolvedKey }                 │
│ 2. hasValidComponent = field.component && components[field.component]       │
│                                                                             │
│ 3a. COMPONENT LOOP (only if hasValidComponent):                             │
│     for each strategy:                                                      │
│       components["button"].click(strategy.value)                            │
│       ✅ success → return    ❌ fail → record error, next strategy          │
│                                                                             │
│ 3b. NATIVE LOOP (no component, OR component loop exhausted):                │
│     for each strategy:                                                      │
│       loc = resolveLocator(strategy)                                        │
│       performNativeAction('click', loc)                                     │
│       ✅ success → return    ❌ fail → record error, next strategy          │
│       last strategy failed → throw with full error summary                  │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ BROWSER (Playwright) — the "Dev Login" button is clicked.                   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Directory Structure

```
src/
├── features/                          # Gherkin feature files
│   └── *.feature
│
├── steps/                             # Step definitions (playwright-bdd)
│   ├── fixtures.ts                    # Extends base fixtures: POM pages + pages registry + components map
│   ├── generic.steps.ts               # All generic step definitions (dynamic page resolution)
│   ├── support/world.ts               # TestWorld
│   └── *.steps.ts                     # Reserved for page-specific steps (currently empty)
│
├── pom/
│   └── pages/
│       ├── BasePage.ts                # Engine: types, resolveLocator, performNativeAction,
│       │                              #   resolveFieldKey, performAction loop, grid/MUI helpers
│       └── *Page.ts                   # Page objects — fieldStrategies only
│
├── reusable_components/               # OPTIONAL component library (DO NOT MODIFY)
│   ├── fixtures.ts
│   └── components/                    # Button.ts, Input.ts, ...
│
├── .features-gen/                     # Auto-generated by bddgen (gitignored)
└── playwright.config.ts
```

The `reusable_components/` directory is **optional**. Native-mode pages do not
depend on it.

---

## Layer-by-Layer Breakdown

### 1. Feature File

Gherkin with action vocabulary. Uses `Scenario Outline` + `Examples` for
data-driven tests.

```gherkin
Scenario Outline: Login, Navigate, Register
  Given I am on "login" page
  And I type "<devuser>" into input "<devUserField>" on "login" page
  And I click button "Dev Login" on "login" page
  And I click "<menu>" on "HomePage" page
  ...

  Examples:
    | devUserField | devuser                   | ...
    | devUser      | seshadri.sundaram+mclaren | ...
```

**Key patterns in step text:**
- `on "login" page` / `on "HomePage" page` — the quoted page name resolves to a
  page object via the `pages` registry (see `getPage` resolution below).
- String parameters map to `fieldStrategies` keys.
- All steps are handled by a single `generic.steps.ts` — no per-page step files.

### 2. playwright-bdd Compilation

`npx bddgen` compiles `.feature` files into Playwright `.spec.js` under
`.features-gen/`.

```typescript
// playwright.config.ts
const testDir = defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.steps.ts',
  importTestFrom: 'steps/fixtures.ts',
});
```

### 3. Fixtures (steps/fixtures.ts)

Extends the base fixtures with page-object instances, a `pages` registry for
dynamic resolution, and a `components` map.

```typescript
export const test = base.extend<PomFixtures>({
  homePage: async ({ page }, use) => { await use(new HomePage(page)); },
  // ...other page fixtures...

  pages: async ({ homePage, /* ... */ }, use) => {
    await use({
      home: homePage,
      HomePage: homePage,
      // ...
    });
  },

  components: async ({ button, input, dropdown, card, table }, use) => {
    await use({ button, input, dropdown, card, table });
  },
});
```

**Two things to fix here (see [Known Issues](#known-issues--maintenance-notes)):**

1. **Pick one key convention for the `pages` registry.** The current registry
   mixes lowercase (`home`) and PascalCase (`HomePage`) keys. The `getPage`
   helper papers over this, but a single convention is cleaner. Recommended:
   lowercase, matching the Gherkin `on "login" page` text.
2. **Components map key casing.** `BasePage` looks up `components[field.component]`
   by the exact string in `field.component`. If a page object declares
   `component: "dropDown"` (camelCase) the map must have a `dropDown` key. Keep
   the keys you declare in page objects and the keys in this map identical, or
   add an explicit camelCase bridge.

### 4. Step Definitions (generic.steps.ts)

All steps live in one file. Each resolves the page dynamically and routes
through `performAction`. `components` is always passed as the third argument —
`BasePage` ignores it harmlessly for native-mode fields.

```typescript
const getPage = (pages: any, pageName: string) => {
  const resolved =
    pages[pageName] ||
    pages[pageName.replace(/Page$/, '')] ||
    pages[pageName + 'Page'];
  if (!resolved) {
    throw new Error(`Page not found in registry: "${pageName}". `
      + `Available: ${Object.keys(pages).join(', ')}`);
  }
  return resolved;
};

When(
  'I click button {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('click', fieldKey, components);
  }
);

When(
  'I fill {string} into {string} on {string}',
  async ({ pages, components }, value: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);
```

**Routing audit (verified against the current `generic.steps.ts`):**

| Step family | Routes via | Action passed | Reaches BasePage? |
|---|---|---|---|
| click (4 variants) | `getPage().performAction` | `click` | ✅ yes |
| fill / type (6 variants) | `getPage().performAction` | `fill` | ✅ yes |
| check / uncheck (4) | `getPage().performAction` | `check` / `uncheck` | ✅ yes |
| select (2) | `getPage().performAction` | `selectOption` | ✅ yes |
| hover (2) | `getPage().performAction` | `hover` | ✅ yes |
| `I am on {string} [page]` (2) | — | — | ❌ **no** — calls `page.goto('/')` directly |

Every **action** step routes correctly through a page object into
`BasePage.performAction`, and every action name used (`click`, `fill`, `check`,
`uncheck`, `selectOption`, `hover`) has a matching case in
`performNativeAction`. The two `Given I am on …` steps **bypass** the page-object
layer — they ignore the `pages` registry and the `pageName` argument and just
navigate to `/`. That is acceptable if "always start at root" is intentional;
if per-page URLs are expected, this is a bug.

> **Note:** the `I navigate to {string} --> {string} on {string} page` step
> shown in the previous architecture docs is **not present** in the current
> `generic.steps.ts`. If a feature file uses it, define it (it should call
> `performAction('hover', mainMenu, components)` then
> `performAction('click', subMenu, components)`), or remove it from features.

### 5. Page Objects

Each page extends `BasePage` and populates `this.fieldStrategies` in its
constructor. No methods needed — everything is inherited. Declare `component`
only for fields that should use the component library.

```typescript
export class HomePage extends BasePage {
  constructor(page: Page) {
    super(page);

    // Native field
    this.fieldStrategies["devUser"] = {
      strategies: [
        { type: "id", value: "devUser" },
        { type: "placeholder", value: "Select Dev User" },
      ],
    };

    // Component-based field
    this.fieldStrategies["Dev Login"] = {
      component: "button",
      strategies: [
        { type: "text", value: "Dev Login" },
        { type: "role", value: "Dev Login", role: "button" },
      ],
    };
  }
}
```

### 6. BasePage — The Engine

`BasePage` contains the type definitions, the resolution helpers, the action
helpers, the `performAction` loop, and a set of app-specific helpers (MUI
dropdowns, AG-Grid row actions, etc.).

#### `resolveFieldKey(fieldKey)` — flexible key lookup

Resolves a Gherkin field key to a `FieldStrategy`, in order:
1. Direct match on `fieldStrategies`.
2. Normalized match (lowercase, alphanumeric-only).
3. Strip page-name and component-type prefixes (`txt_`, `btn_`, `lnk_`,
   `ctrl_`, `opt_`, `lbl_`), then normalized match.
4. Match against any strategy `value`.

> ⚠️ **Step 4 is a footgun.** Matching on strategy values can resolve a key to
> an unrelated field whose strategy value happens to coincide (e.g. two pages
> both having a `"Submit"` value). Resolution then depends on `Object.keys`
> order. See [Known Issues](#known-issues--maintenance-notes).

#### `resolveLocator(strategy)` — builds a Playwright Locator

Supported `type` values: `id`, `role`, `label`, `placeholder`, `name`, `title`,
`text`, `exact-text`, `css`, `xpath-absolute`, `data-testid` / `data-test-id`,
`aria-label`. CSS-attribute types are escaped via `escapeCSS`.

> ⚠️ **Behavior note:** `type: "text"` uses non-exact `getByText` (substring
> match). For exact matching use `type: "exact-text"`. This differs from the
> old "no components" doc, which described `"text"` as exact.

#### `performNativeAction(action, locator, ...extraArgs)`

Operates on `locator.first()` after a brief `waitFor({ state: "attached" })`.
Supported actions: `click`, `fill` / `type`, `check`, `uncheck`,
`selectOption`, `hover`, `dblclick`. Any other action is attempted dynamically
if it is a function on the locator, else throws.

> Native actions always target `.first()`. If a strategy matches multiple
> elements, the first wins silently — keep strategies specific.

#### `performAction(action, fieldKey, components, ...extraArgs)` — the loop

```typescript
async performAction(action, fieldKey, components, ...extraArgs) {
  // 1. Wait for load states + spinners to settle
  // 2. resolveFieldKey(fieldKey) → { strategy: field, resolvedKey }
  //    not found → throw
  // 3. hasValidComponent = field.component && field.component !== "none"
  //                        && components && components[field.component]
  // 4. If hasValidComponent and the action exists on the component:
  //      for each strategy → component.method(strategy.value, ...extraArgs)
  //        success → return ; failure → record error, continue
  // 5. NATIVE LOOP (always runs if step 4 did not return):
  //      for each strategy → resolveLocator → performNativeAction
  //        success → return
  //        last strategy failed → throw with full error summary
}
```

### 7. Reusable Component Library (optional)

When present, each component (`Button`, `Input`, …) resolves locators
internally and performs the action. The library is a shared dependency and is
**not modified**. Native mode does not require it.

---

## Type Definitions (BasePage)

```typescript
export type ComponentType = string;

export interface LocatorStrategy {
  type: "text" | "exact-text" | "id" | "data-testid" | "data-test-id"
      | "role" | "css" | "placeholder" | "label" | "name" | "title"
      | "aria-label" | "xpath-absolute";
  value: string;       // identifier / selector / ARIA name
  probe?: string;      // optional CSS selector for visibility probing
  role?: string;       // ARIA role — required when type is "role"
}

export interface FieldStrategy {
  strategies: LocatorStrategy[];   // ordered, tried sequentially
  component?: ComponentType;       // OPTIONAL — omit for native mode
}
```

---

## Running Tests

```bash
npx bddgen                      # compile features → specs
npx playwright test             # run
npx bddgen && npx playwright test
```

---

## Adding a New Page

1. **Create the page object** — `pom/pages/MyPage.ts`, extending `BasePage`,
   populating `this.fieldStrategies`. Declare `component` per field only if you
   want component-library routing.
2. **Add the fixture and register it** — in `steps/fixtures.ts`, add a fixture
   and a `pages` registry entry (use the agreed key convention).
3. **Write the feature** — generic steps handle all standard patterns; no new
   step file needed.

---

## Decision Table

| What | Where it's decided | Example |
|---|---|---|
| Which page | `getPage(pages, pageName)` in the step | `"login"` → page object |
| Component vs native | `field.component` + availability in `components` | `"button"` present → component path |
| Which component | `fieldStrategies[key].component` | `"button"` → `components["button"]` |
| Which action | step definition's first arg to `performAction` | `"click"` → `Button.click()` / `locator.click()` |
| Which locator/identifier | `fieldStrategies[key].strategies[i]` | `{ type: "text", value: "Dev Login" }` |
| Extra args | step's remaining args | `fill` + `"value"` |

---

## Key Design Decisions

| Decision | Rationale |
|---|---|
| One `BasePage` for both modes | A single engine; `component` is optional per field. Pages can mix modes. |
| Component path falls back to native | Self-healing when a component fails or is unavailable. |
| Generic step file + `pages` registry | Eliminates step duplication; new page = registry entry + page object. |
| `fieldStrategies` on page objects | Strategies live with the page — self-documenting. |
| Sequential retry loop (not `Promise.race`) | Simpler debugging, clear failure ordering, predictable sequence. |
| Components untouched | Shared library used across teams. |
| playwright-bdd (not Cucumber) | Runs through the Playwright runner — parallelism, traces, retries. |

---

## Known Issues & Maintenance Notes

These are open items in the current `BasePage.ts` / `fixtures.ts` /
`generic.steps.ts`. They do not block normal use but should be addressed.

1. **`performAction` can resolve without acting.** The native loop only throws
   on the *last* strategy. An empty `strategies: []` array means the loop never
   runs, nothing throws, and the step "passes" having done nothing. **Fix:**
   guard for `field.strategies.length === 0` and throw early.

2. **Double timeout cost on missing elements.** When a component is declared but
   fails, the same strategy list is retried natively. A genuinely missing
   element is attempted twice (component ×N, then native ×N) with full 10s
   timeouts each. **Fix:** skip the native loop if the component loop ran, or
   shorten native timeouts in fallback.

3. **Component-skip reason not surfaced.** If the action is missing on the
   component, `performAction` logs a warning and falls to native, but the final
   error summary contains only native errors. **Fix:** push the "action not
   found on component" reason into `errors[]`.

4. **`resolveFieldKey` step 4 (match-on-strategy-value) is ambiguous.** It can
   silently route to the wrong field. **Fix:** remove step 4, or log loudly
   when it triggers.

5. **`Given I am on …` bypasses page objects.** Both `Given` steps ignore the
   `pages` registry and `pageName`, navigating to `/`. Confirm this is intended.

6. **`I navigate to … --> …` step is referenced but undefined.** Define it or
   remove it from feature files.

7. **`pages` registry mixes key conventions.** `getPage` compensates with three
   fallbacks; standardize on one convention (recommended: lowercase).

8. **`components` map vs `field.component` casing must match exactly.**
   `components[field.component]` is a direct string lookup — keep page-object
   `component` strings and `components` map keys identical, or add a bridge.

---

## Future Enhancements — Page Resolution

Current architecture = **Option 1** (dynamic page resolution via the `pages`
registry). It is the safest baseline: explicit page naming in Gherkin, no hidden
state, trivial to add pages.

Other options considered (not implemented):

- **Option 2 — Cross-page field lookup.** `BasePage` searches all pages if a key
  isn't found locally. Pro: steps omit the page name. Con: ambiguity when two
  pages share a key; harder to debug.
- **Option 3 — Composite "current page" context.** Track the active page as
  navigation happens. Pro: cleanest Gherkin. Con: hidden state, fragile,
  harder to parallelize.
- **Option 4 — Fallback chain across pages.** On failure, retry other pages.
  Pro: self-healing for shared UI. Con: performance hit, masks wrong-page bugs.
- **Option 5 — Hybrid.** Explicit routing by default, auto-fallback for shared
  UI (header, user menu). Pro: best of both. Con: two patterns to learn.

**Recommendation:** stay on Option 1. If shared UI elements (header, footer,
notifications) become painful, adopt Option 5 selectively rather than 2–4.