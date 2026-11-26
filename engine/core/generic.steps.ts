import { Given, When, Then } from '@cucumber/cucumber';
import { TestWorld } from './support/world';
import { Page, expect } from '@playwright/test';
 

/**
 * Resolve Scenario Outline placeholder "username" → actual test data
 * 
 * Supports two modes:
 * 
 * 1. INLINE MODE (default): The Examples table contains actual values.
 *    The rawValue passed here IS the actual value from Examples.
 *    We still do a testData lookup in case the value was also stored there.
 *    
 * 2. SPLIT-TESTDATA MODE: The Examples table contains key names.
 *    The rawValue is a key name like "devuser" that we look up in testData.
 *    
 * The function handles both modes transparently.
 */
function resolveValue(rawValue: string, world: TestWorld): any {
  // Handle <key> placeholder syntax (strip angle brackets)
  const placeholderMatch = rawValue.match(/^<(.+)>$/);
  const key = placeholderMatch ? placeholderMatch[1] : rawValue;
  
  // First check if the key exists in testData
  if (world.testData && key in world.testData) {
    const resolved = world.testData[key];
    console.log(`🧩 [DATA] ${key} → ${JSON.stringify(resolved)}`);
    return resolved;
  }
  
  // In inline mode, the rawValue might already be the actual value
  // (e.g., "seshadri.sundaram@icapital.com" instead of "devuserEmail")
  // Check if it looks like an actual value (not a key name)
  if (world.inlineMode) {
    // If it contains special characters like @, it's likely an actual value
    if (rawValue.includes('@') || rawValue.includes(' ') || rawValue.length > 30) {
      console.log(`🧩 [INLINE] Using direct value: ${rawValue}`);
      return rawValue;
    }
  }
  
  // Return rawValue as fallback (might be an actual value in inline mode)
  return rawValue;
}

/**
 * Extract Page instance correctly based on your framework:
 *   this.pages = Pages instance
 *   this.pages.pages = Map<string, PageObject>
 */
function resolvePage(world: TestWorld, pageName: string): any {
  const pagesInstance: any = world.pages;

  if (!pagesInstance) {
    throw new Error(`❌ world.pages is undefined`);
  }

  if (typeof world.getPageObject === "function") {
    try {
      return world.getPageObject(pageName);
    } catch (_) {}
  }

  if (typeof pagesInstance.get === "function") {
    return pagesInstance.get(pageName);
  }

  const map: Map<string, any> = pagesInstance.pages;

  if (map && map instanceof Map && map.has(pageName)) {
    return map.get(pageName);
  }

  console.error('❌ this.pages = ', world.pages);
  throw new Error(`❌ Page not found: ${pageName}`);
}

// =========================================================================
// NAVIGATION
// =========================================================================

/**
 * PRELUDE - Initial page context
 * Usage: Given I am on "HomePage" page
 */
Given(
  'I am on {string} page',
  async function (this: TestWorld, pageName: string) {
    const pageObj = resolvePage(this, pageName);
    await this.page.waitForLoadState('domcontentloaded', { timeout: 10000 }).catch(() => {});
    if (typeof (pageObj as any).assertPageLoaded === 'function') {
      await (pageObj as any).assertPageLoaded();
    } else {
      await expect(this.page.locator('body')).toBeVisible({ timeout: 10000 });
    }
    console.log(`📄 Initial page verified: ${pageName}`);
  }
);

/**
 * NAVIGATE - Navigate to a page URL
 * Usage: Given I navigate on "LoginPage"
 */
Given(
  'I navigate on {string}',
  async function (this: TestWorld, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.navigate(pageName);
  }
);

// =========================================================================
// CLICK ACTIONS
// =========================================================================

/**
 * CLICK - Click on a control
 * Usage: When I click "HomePage_btn_Submit" on "HomePage"
 */
When(
  'I click {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('click', controlName, {});
  }
);

When(
  'I double click {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('dblclick', controlName, {});
  }
);

/**
 * CLICK BY TEXT - Click element by its text content (data-driven)
 * Usage: When I click by text "<devuserEmail>" on "LoginPage"
 */
When(
  'I click by text {string} on {string}',
  async function (this: TestWorld, textKey: string, pageName: string) {
    const page = resolvePage(this, pageName);
    const resolvedText = resolveValue(textKey, this);
    await page.clickByText(String(resolvedText));
  }
);

// =========================================================================
// HOVER ACTIONS
// =========================================================================

/**
 * HOVER - Hover over a control (for menus/tooltips)
 * Usage: When I hover "HomePage_hov_Manage" on "HomePage"
 */
When(
  'I hover {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('hover', controlName, {});
  }
);

When(
  'I hover over {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('hover', controlName, {});
  }
);

// =========================================================================
// FILL ACTIONS
// =========================================================================

/**
 * FILL - Fill a field with a value (data-driven)
 * Usage: When I fill "<devuser>" into "LoginPage_txt_Devuser" on "LoginPage"
 */
When(
  'I fill {string} into {string} on {string}',
  async function (
    this: TestWorld,
    value: string,
    fieldName: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    const resolvedValue = resolveValue(value, this);
    await page.performAction('fill', fieldName, {}, String(resolvedValue));
  }
);

// =========================================================================
// CHECKBOX ACTIONS
// =========================================================================

/**
 * CHECK - Check a checkbox
 * Usage: When I check "ClientManagementPage_chk_Acknowledge" on "ClientManagementPage"
 */
When(
  'I check {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('check', controlName, {});
  }
);

/**
 * UNCHECK - Uncheck a checkbox
 * Usage: When I uncheck "ClientManagementPage_chk_Acknowledge" on "ClientManagementPage"
 */
When(
  'I uncheck {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('uncheck', controlName, {});
  }
);

// =========================================================================
// RADIO BUTTON ACTIONS
// =========================================================================

/**
 * SELECT RADIO - Select a radio button option
 * Usage: When I select radio "ClientManagementPage_rdo_AccountType" on "ClientManagementPage"
 */
When(
  'I select radio {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('check', controlName, {});
  }
);

// =========================================================================
// HTML SELECT DROPDOWN ACTIONS
// =========================================================================

/**
 * SELECT - Select a value from a native HTML <select> dropdown
 * Usage: When I select "<salutation>" in "AppointmentVisitPage_ddl_..." on "AppointmentVisitPage"
 */
When(
  'I select {string} in {string} on {string}',
  async function (this: TestWorld, value: string, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    const resolvedValue = resolveValue(value, this);
    await page.performAction('selectOption', controlName, {}, String(resolvedValue));
  }
);

// =========================================================================
// FILE UPLOAD ACTIONS
// =========================================================================

/**
 * UPLOAD VIA FILE CHOOSER - Upload a file by triggering the file chooser dialog
 * Usage: When I upload "<filePath>" via "HomePage_btn_Upload" on "HomePage"
 */
When(
  'I upload {string} via {string} on {string}',
  async function (
    this: TestWorld,
    filePathKey: string,
    controlName: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    const resolvedFilePath = resolveValue(filePathKey, this);
    await page.uploadViaFileChooser(controlName, String(resolvedFilePath));
  }
);

When(
  'I click grid action button for row {string} under {string} on {string}',
  async function (
    this: TestWorld,
    row_index: string,
    table: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    await page.clickGridActionButton(row_index, table);
  }
);

When(
  'I get text {string} on {string}',
  async function (
    this: TestWorld,
    text: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    const elem = page.resolveLocator(pageName, text);
    await elem.waitFor({ state: "visible", timeout: 10000 });
    const value = (await elem.innerText()).trim();
    console.log("Value: ", value);
  }
);

// =========================================================================
// MUI SELECT / DROPDOWN ACTIONS
// =========================================================================

/**
 * SELECT MUI OPTION - Select an option from MUI dropdown (data-driven)
 * Usage: When I select MUI option "<month>" from dropdown "Month" on "ClientManagementPage"
 */
When(
  'I select MUI option {string} from dropdown {string} on {string}',
  async function (
    this: TestWorld,
    optionKey: string,
    dropdownLabel: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    const resolvedOption = resolveValue(optionKey, this);
    await page.selectMuiOption(dropdownLabel, String(resolvedOption));
  }
);

When(
  'I upload_file {string} at {string} on {string}',
  async function (
    this: TestWorld,
    filePath: string,
    uploadKey: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    // const resolvedOption = resolveValue(optionKey, this);
    // await page.selectMuiOption(dropdownLabel, String(resolvedOption));
    await page.uploadViaFileChooser(uploadKey, filePath);
  }
);


When(
  'I open AML dashboard for subscription {string}', 
  async function (
    subscriptionId: string
  ) {
  const subsPageObj = this.pages.get("SubscriptionsDashboardPage");
  const page = subsPageObj.page;
  const context = page.context();
 
  // 1) Reuse AML tab if already open
  const amlExisting = context.pages().find((p: Page) =>
    p.url().includes("/aml_approval_document_status_dashboard/")
  );
 
  if (amlExisting) {
    await amlExisting.bringToFront();
    await amlExisting.waitForLoadState("domcontentloaded");
    await amlExisting.waitForLoadState("networkidle");
    this.pages.setCurrentPage("AmlApprovalDocumentStatusDashboardPage", amlExisting);
    return;
  }
 
  // 2) Otherwise, open directly (decoupled from previous scenario)
  const id = (subscriptionId && subscriptionId.trim()) || "45603";
  const base = new URL(page.url()).origin;
  await page.goto(`${base}/aml_approval_document_status_dashboard/${id}`, { waitUntil: "domcontentloaded" });
  await page.waitForLoadState("networkidle");
 
  // Switch framework context to AML page
  this.pages.setCurrentPage("AmlApprovalDocumentStatusDashboardPage", page);
 
  // Optional sanity check
  const url = page.url();
  if (!url.includes(`/aml_approval_document_status_dashboard/${id}`)) {
    throw new Error(`❌ Failed to open AML dashboard. Current URL: ${url}`);
  }
});


When(
  'I open {string} dashboard for subscription {string}',
  async function (dashboardName: string, subscriptionIdRaw: string) {
    const subsPageObj = this.pages.get("SubscriptionsDashboardPage");
    const page: Page = subsPageObj.page;
    const context = page.context();
 
    // 1) Normalize inputs
    const key = (dashboardName ?? '').trim().toLowerCase();
    const subscriptionId = (subscriptionIdRaw ?? '').trim() || '45603'; // fallback if you want
    const sid = encodeURIComponent(subscriptionId);
 
    // 2) Dashboard catalog (lowercase keys)
    // - pathPrefix: used to find existing tabs reliably
    // - path: full path builder
    // - opensInNewTab: whether this dashboard should open in a new tab
    // - pageKey: the key you want to use in your page registry
    const dashboards: Record<
      string,
      {
        pathPrefix: string;
        path: (id: string) => string;
        opensInNewTab: boolean;
        pageKey: string;
      }
    > = {
      aml: {
        pathPrefix: '/aml_approval_document_status_dashboard/',
        path: (id) => `/aml_approval_document_status_dashboard/${id}`,
        opensInNewTab: false,
        pageKey: 'AmlApprovalDocumentStatusDashboardPage',
      },
      programmanage: {
        pathPrefix: '/program_manage_close/',
        path: (id) => `/program_manage_close/${id}`,
        opensInNewTab: true,
        pageKey: 'ProgramManageCloseDashboardPage',
      },
      programclose: {
        pathPrefix: '/program_manage_close/',
        path: (id) => `/program_manage_close/${id}`,
        opensInNewTab: true,
        pageKey: 'ProgramManageCloseDashboardPage',
      },
      // ➕ add more dashboards here (keep keys lowercase)
    };
 
    const cfg = dashboards[key];
    if (!cfg) {
      throw new Error(
        `Unknown dashboard "${dashboardName}". Allowed: ${Object.keys(dashboards).join(', ')}`
      );
    }
 
    const origin = new URL(page.url()).origin;
    const targetUrl = `${origin}${cfg.path(sid)}`;
 
    // 3) Reuse an existing tab if it matches the dashboard prefix (regardless of id)
    const existing = context
      .pages()
      .find((p) => {
        try {
          const u = new URL(p.url());
          // Compare pathname so query strings don't interfere
          return u.pathname.startsWith(cfg.pathPrefix);
        } catch {
          return false;
        }
      });
 
    if (existing) {
      await existing.bringToFront();
      await existing.waitForLoadState('domcontentloaded');
      // Optional: navigate to the specific subscription if the existing tab has a different id
      if (!existing.url().includes(`/${sid}`)) {
        await existing.goto(targetUrl, { waitUntil: 'domcontentloaded', timeout: 60_000 });
      }
      // Light stabilization (avoid SPA hanging on networkidle)
      await existing.waitForLoadState('domcontentloaded');
      this.pages.setCurrentPage(cfg.pageKey, existing);
 
      // Optional sanity check
      if (!existing.url().includes(cfg.pathPrefix)) {
        throw new Error(`Failed to open ${dashboardName} dashboard. Current URL: ${existing.url()}`);
      }
      return;
    }
 
    // 4) No existing tab — open fresh (same tab vs new tab)
    let targetPage: Page;
    if (cfg.opensInNewTab) {
      targetPage = await context.newPage(); // keeps the same auth/session
      await targetPage.goto(targetUrl, { waitUntil: 'domcontentloaded', timeout: 60_000 });
    } else {
      await page.goto(targetUrl, { waitUntil: 'domcontentloaded', timeout: 60_000 });
      targetPage = page;
    }
 
    // 5) Stabilize & register
    await targetPage.waitForLoadState('domcontentloaded');
    this.pages.setCurrentPage(cfg.pageKey, targetPage);
 
    // Optional sanity check
    const finalUrl = targetPage.url();
    if (!finalUrl.includes(cfg.pathPrefix)) {
      throw new Error(`Failed to open ${dashboardName} dashboard. Current URL: ${finalUrl}`);
    }
  }
);

// =========================================================================
// GRID ROW ACTIONS
// =========================================================================

/**
 * CLICK GRID ROW MENU - Click a menu trigger in a grid row (data-driven)
 * Usage: When I click grid row menu "actions-menu" with row "<targetRow>" on "ClientManagementPage"
 * 
 * The row identifier can be:
 * - A number (0-based index)
 * - An object { index: 0 } or { column: "Name", value: "John" }
 */
When(
  'I click grid row menu {string} with row {string} on {string}',
  async function (
    this: TestWorld,
    menuId: string,
    rowKey: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    const rowIdentifier = resolveValue(rowKey, this);
    
    // Parse row identifier (could be number, object, or string)
    let parsedRow: number | { index?: number; column?: string; value?: string };
    
    if (typeof rowIdentifier === 'object' && rowIdentifier !== null) {
      parsedRow = rowIdentifier;
    } else if (typeof rowIdentifier === 'number') {
      parsedRow = rowIdentifier;
    } else if (typeof rowIdentifier === 'string') {
      // Try to parse as number
      const num = parseInt(rowIdentifier, 10);
      parsedRow = isNaN(num) ? 0 : num;
    } else {
      parsedRow = 0;
    }
    
    // Default grid selector for AG Grid
    const gridSelector = "div[role='treegrid']";
    await page.clickGridRowMenuTrigger(gridSelector, menuId, parsedRow);
  }
);

// =========================================================================
// ASSERTIONS
// =========================================================================

/**
 * EXPECT PAGE VISIBLE - Assert page is loaded/visible
 * Usage: Then I expect_visible on "HomePage"
 */
Then(
  'I expect_visible on {string}',
  async function (this: TestWorld, pageName: string) {
    const page = resolvePage(this, pageName);

    if (typeof page.expectVisible === 'function') {
      await page.expectVisible();
    } else if (typeof page.expect_visible === 'function') {
      await page.expect_visible();
    } else {
      console.warn(`⚠ No expectVisible() defined for ${pageName}`);
    }
  }
);

/** Page-level assertion for workflows that do not name a single control. */
Then(
  'the {string} page should be displayed',
  async function (this: TestWorld, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.assertPageLoaded();
  }
);

/**
 * EXPECT CONTROL VISIBLE - Assert a specific control is visible
 * Usage: Then I expect_visible "HomePage_btn_Submit" on "HomePage"
 */
Then(
  'I expect_visible {string} on {string}',
  async function (this: TestWorld, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.performAction('expect_visible', controlName, {});
  }
);

/**
 * SHOULD SEE ELEMENT - Assert element visibility by direct selector or control name
 * Usage: Then I should see element "input#nextButton" on "ProviderEnrollmentCreatePage"
 */
Then(
  'I should see element {string} on {string}',
  async function (this: TestWorld, selectorOrControl: string, pageName: string) {
    const page = resolvePage(this, pageName);
    if (page && page.locators && page.locators[selectorOrControl]) {
      await page.performAction('expect_visible', selectorOrControl, {});
    } else if (page && page.page) {
      const el = page.page.locator(selectorOrControl);
      await el.waitFor({ state: 'visible', timeout: 10000 });
    }
  }
);

/**
 * EXPECT CONTROL TEXT - Assert a specific control contains expected text
 * Usage: Then I expect_text "Welcome" in "HomePage_lbl_Greeting" on "HomePage"
 */
Then(
  'I expect_text {string} in {string} on {string}',
  async function (this: TestWorld, expectedText: string, controlName: string, pageName: string) {
    const page = resolvePage(this, pageName);
    const resolved = resolveValue(expectedText, this);
    await page.performAction('expect_text', controlName, {}, String(resolved));
  }
);

When(
  'I wait for {int} on {string}',
  async function(this: TestWorld, time: number, pageName: string) {
    const page = resolvePage(this, pageName);
    console.log(`Waiting for ${time} `);
    await page.waitForTimeout(time);
  }
);


When(
  'I click grid action button for row {string} on {string}',
  async function(this: TestWorld, row_index: string, pageName: string) {
    const page = resolvePage(this, pageName);
    const row = row_index;
    await page.clickGridActionButton(row);
  }
);

When('I press {string}', async function (key: string) {
  await this.page.keyboard.press(key);
});


When(
 'I select fund using data {string} from {string} on {string}',
 async function (value: string, locatorKey: string, pageName: string) {
   const pageObj = this.pages.get(pageName);
   await pageObj.fillAndSelectFirstFund(locatorKey, value);
 }
);

When(
 'I fill {string} into nth {string} at index {string} on {string}',
 async function (value: string, locatorKey: string, index: string, pageName: string) {
   const pageObj = this.pages.get(pageName);
   await pageObj.fillNth(locatorKey, Number(index), value);
 }
);

When(
  'I get document generated popup for {string} on {string}',
  async function(this: TestWorld, fund: string, pageName: string) {
    const page = resolvePage(this, pageName);
    const popup = await page.expectDocGenPopup(fund);
    console.log("popup located: ", popup);
    console.log(`Popup visible for ${fund} `);
  }
);

When(
  'I click action button for fund {string} on {string}',
  async function (
    this: TestWorld,
    fund: string,
    pageName: string
  ) {
    const page = resolvePage(this, pageName);
    await page.clickActionButtonForFund(fund);
  }
);

When (
  'I click action button for row {string} under {string} section on {string}',
  async function(this: TestWorld, row: string, section: string, pageName: string) {
    const page = resolvePage(this, pageName);
    await page.clickActionButtonUnderSection(row, section);
  }
)

When (
  'I click {string} at index {string} on {string}',
  async function (locatorKey: string, index: string, pageName: string) {
   const pageObj = this.pages.get(pageName);
   await pageObj.clickByCount(locatorKey, Number(index));
 }
)

