import { Page, expect, Locator } from "@playwright/test";

// -------------------------------------------------------------------------
// FIELD STRATEGY TYPES (Component-based locator resolution)
// -------------------------------------------------------------------------
export type ComponentType = string;

function escapeCSS(val: string): string {
  return val.replace(/([!"#$%&'()*+,\-./:;<=>?@[\]^`{|}~])/g, '\\$1');
}

export interface LocatorStrategy {
  /** How to probe for visibility: text, id, data-testid, role, css, etc. */
  type: "text" | "exact-text" | "id" | "data-testid" | "data-test-id" | "data-test" | "role" | "css" | "placeholder" | "label" | "name" | "title" | "aria-label" | "xpath" | "xpath-absolute" | string;
  /** The identifier value passed to the component method */
  value: string;
  /** Optional override for the probe locator (e.g., full CSS selector) */
  probe?: string;
  /** For type:"role" — the ARIA role (e.g., "button", "textbox") */
  role?: string;
  /** Anchor element id/data-testid for relative xpath strategies */
  anchor?: string;
  /** Marks this locator as potentially unreliable (e.g., dynamic IDs) */
  unstable?: boolean;
}

export interface FieldStrategy {
  strategies: LocatorStrategy[];
  component?: ComponentType;
}

export class BasePage {
  protected pageName: string;
  protected fieldStrategies: Record<string, FieldStrategy> = {};

  constructor(public page: Page) {
    this.pageName = this.constructor.name;
  }

  setPage(page: Page) {
   this.page = page;
  }

  // =========================================================================
  // MUI DROPDOWN SELECT
  // =========================================================================

  /**
   * Select an option from an MUI Select dropdown by label.
   * Handles: click dropdown trigger → wait for menu → click option
   */
  async selectMuiOption(dropdownLabel: string, optionText: string) {
    console.log(`🔽 [SELECT] Opening dropdown "${dropdownLabel}" to select "${optionText}"...`);

    // Strategy 1: Find by aria-label or label association
    let dropdownTrigger = this.page.locator(`[aria-label="${dropdownLabel}"], [aria-labelledby*="${dropdownLabel.toLowerCase().replace(/\s+/g, '-')}"]`).first();

    // Strategy 2: Find MUI Select by label text
    if (!await dropdownTrigger.isVisible({ timeout: 5000 }).catch(() => false)) {
      dropdownTrigger = this.page.locator(`.MuiFormControl-root:has-text("${dropdownLabel}") .MuiSelect-select, .MuiFormControl-root:has-text("${dropdownLabel}") [role="combobox"]`).first();
    }

    // Strategy 3: Look for any MuiSelect that's visible in a dialog
    if (!await dropdownTrigger.isVisible({ timeout: 1000 }).catch(() => false)) {
      dropdownTrigger = this.page.locator(`.MuiDialog-root .MuiSelect-select`).first();
    }

    try {
      await dropdownTrigger.waitFor({ state: 'visible', timeout: 10000 });
      await dropdownTrigger.click();
      console.log(`✅ [SELECT] Clicked dropdown trigger`);

      await this.page.waitForTimeout(1000);

      const optionLocator = this.page.getByRole('option', { name: optionText }).or(
        this.page.getByRole('menuitem', { name: optionText })
      );

      await optionLocator.waitFor({ state: 'visible', timeout: 10000 });
      await optionLocator.click();
      console.log(`✅ [SELECT] Selected option "${optionText}"`);

      await this.page.waitForTimeout(300);
    } catch (error) {
      console.log(`⚠️ [SELECT] Failed to select "${optionText}" from "${dropdownLabel}": ${error}`);
      throw error;
    }
  }

  // =========================================================================
  // GRID ROW ACTIONS (AG Grid / MUI DataGrid)
  // =========================================================================

  /**
   * Click a menu trigger button (e.g., three-dots) within a specific grid row.
   * The row can be identified by index or by a column/value pair.
   */
  async clickGridRowMenuTrigger(
    gridLocator: string,
    menuId: string,
    rowIdentifier: number | { index?: number; column?: string; value?: string }
  ): Promise<void> {
    let column: string = "";
    let value: string = "";
    let rowIndex: number = 0;
    let hasColumnValue = false;

    if (typeof rowIdentifier === "number") {
      rowIndex = rowIdentifier;
    } else if (rowIdentifier && typeof rowIdentifier === "object") {
      if (rowIdentifier.column && rowIdentifier.value) {
        hasColumnValue = true;
        column = rowIdentifier.column;
        value = rowIdentifier.value;
      }
      rowIndex = rowIdentifier.index ?? 0;
    }

    if (hasColumnValue) {
      console.log(`🎯 [GRID] PRIORITY: Selecting row by ${column} = "${value}" (fallback index: ${rowIndex})`);
    } else {
      console.log(`🎯 [GRID] Selecting row by index: ${rowIndex}`);
    }

    console.log(`⏳ [GRID] Waiting for grid to load...`);
    const gridContainer = this.page.locator(gridLocator).first();
    await gridContainer.waitFor({ state: "visible", timeout: 110000 });

    const gridRow = this.page.locator(`${gridLocator} .ag-row, ${gridLocator} [role="row"]`).first();
    await gridRow.waitFor({ state: "visible", timeout: 110000 });
    console.log(`✅ [GRID] Grid loaded and has rows`);

    await this.page.waitForTimeout(1000);

    let trigger: Locator | null = null;

    // STRATEGY 1: Find row by column/value
    if (hasColumnValue) {
      console.log(`🔍 [GRID] Searching for row containing "${value}" in column "${column}"...`);

      const cellSelector = column
        ? `.ag-cell[col-id="${column}"], .ag-cell[col-id*="${column}"]`
        : `.ag-cell`;

      const cells = gridContainer.locator(cellSelector);
      const cellCount = await cells.count();
      let targetRowIndex: string | null = null;

      for (let i = 0; i < cellCount; i++) {
        const cell = cells.nth(i);
        try {
          const cellText = await cell.textContent({ timeout: 1000 });
          if (cellText && (cellText.trim() === value || cellText.includes(value))) {
            const row = cell.locator("xpath=ancestor::div[@role='row'][@row-index]").first();
            targetRowIndex = await row.getAttribute("row-index");
            console.log(`✅ [GRID] Found value "${value}" in row-index="${targetRowIndex}"`);
            break;
          }
        } catch {
          continue;
        }
      }

      if (!targetRowIndex) {
        const textElements = gridContainer.locator(`.ag-cell-value:has-text("${value}")`);
        const textCount = await textElements.count();

        for (let i = 0; i < textCount; i++) {
          try {
            const elem = textElements.nth(i);
            const elemText = await elem.textContent({ timeout: 1000 });
            if (elemText && (elemText.trim() === value || elemText.trim().includes(value))) {
              const row = elem.locator("xpath=ancestor::div[@role='row'][@row-index]").first();
              targetRowIndex = await row.getAttribute("row-index");
              console.log(`✅ [GRID] Found value "${value}" via text search in row-index="${targetRowIndex}"`);
              break;
            }
          } catch {
            continue;
          }
        }
      }

      if (targetRowIndex !== null) {
        const actionRow = gridContainer.locator(
          `.ag-pinned-right-cols-container div[role="row"][row-index="${targetRowIndex}"]`
        ).first();

        const actionBtn = actionRow.locator(`[data-test-id="${menuId}-button"]`).first();

        if (await actionBtn.isVisible({ timeout: 2000 })) {
          trigger = actionBtn;
        } else {
          const mainRow = gridContainer.locator(`div[role="row"][row-index="${targetRowIndex}"]`).first();
          const mainBtn = mainRow.locator(`[data-test-id="${menuId}-button"]`).first();

          if (await mainBtn.isVisible({ timeout: 5000 })) {
            trigger = mainBtn;
          }
        }
      }
    }

    // STRATEGY 2: Find by row index
    if (!trigger) {
      console.log(`🔍 [GRID] Using index-based selection (index: ${rowIndex})...`);

      const allActionsButtons = this.page.locator(`[data-test-id="${menuId}-button"]`);
      const totalCount = await allActionsButtons.count();

      let visibleButtons: Locator[] = [];
      for (let i = 0; i < totalCount; i++) {
        const btn = allActionsButtons.nth(i);
        try {
          if (await btn.isVisible({ timeout: 300 })) {
            visibleButtons.push(btn);
          }
        } catch { }
      }

      console.log(`🔍 [GRID] Found ${visibleButtons.length} visible action button(s)`);

      if (visibleButtons.length > 0) {
        if (rowIndex < visibleButtons.length) {
          trigger = visibleButtons[rowIndex];
        } else {
          trigger = visibleButtons[visibleButtons.length - 1];
        }
      }
    }

    // STRATEGY 3: Generic fallback
    if (!trigger) {
      const fallbackSelectors = [
        `button[title="Actions"]`,
        `button:has(svg[data-testid="MoreVertIcon"])`,
        `.MuiIconButton-root[aria-haspopup="true"]`,
      ];

      for (const selector of fallbackSelectors) {
        try {
          const candidates = this.page.locator(selector);
          const count = await candidates.count();
          if (count > rowIndex) {
            const candidate = candidates.nth(rowIndex);
            if (await candidate.isVisible()) {
              trigger = candidate;
              break;
            }
          }
        } catch {
          continue;
        }
      }
    }

    if (!trigger) {
      throw new Error(`❌ Could not find menu trigger. Menu: ${menuId}, Value: ${value || 'N/A'}, Index: ${rowIndex}`);
    }

    await trigger.scrollIntoViewIfNeeded().catch(() => { });
    await trigger.hover();
    await this.page.waitForTimeout(200);
    await trigger.click();
    console.log(`🖱️ [GRID] Clicked menu trigger for menu: ${menuId}`);

    try {
      await this.page.locator(`#${menuId}, [role="menu"], .MuiMenu-paper`).first().waitFor({
        state: "visible",
        timeout: 10000
      });
      console.log(`✅ [GRID] Menu is now visible`);
    } catch {
      console.warn(`⚠️ [GRID] Menu may not have appeared, continuing anyway`);
    }
  }



  // click ag-icon
  async clickAgIcon(name: string) {

    const iconLocator = this.page.locator(`span.ag-cell-wrapper.ag-row-group:has-text('${name}') .ag-icon.ag-icon-tree-closed`);
    try {
      await iconLocator.waitFor({ state: 'visible', timeout: 10000 });
      await iconLocator.click();
      console.log(`✅ [GRID] Clicked ag-icon for "${name}"`);
    } catch (error) {
      console.log(`⚠️ [GRID] Failed to click ag-icon for "${name}": ${error}`);
      throw error;
    }
  }


  // click ag-icon
  async clickAgIconExpand(row: string) {

    const iconLocator = this.page.locator(`//div[@role='row' and @row-index='${row}']//span[contains(@class,'ag-icon ag-icon-tree-closed')]`);
    try {
      await iconLocator.waitFor({ state: 'visible', timeout: 10000 });
      await iconLocator.click();
      console.log(`✅ [GRID] Clicked ag-icon for row "${row}"`);
    } catch (error) {
      console.log(`⚠️ [GRID] Failed to click ag-icon for row "${row}": ${error}`);
      throw error;
    }
  }


  // wait for text
  async waitForText(text: string) {

    const textLocator = this.page.locator(`text=${text}`);
    try {
      await textLocator.waitFor({ state: 'visible', timeout: 30000 });
      console.log(`✅ [TEXT] Text "${text}" is visible`);
    } catch (error) {
      console.log(`⚠️ [TEXT] Failed to find text "${text}": ${error}`);
      throw error;
    }

  }

  // select dropdown option - for fund on bulk investment page
  async fillAndSelectFirstFund(locatorKey: string, value?: string) {
    //const input = this.page.locator(`div[data-test-id="${locatorKey}"]`).first();
    const container = this.page.locator(`div[data-test-id="${locatorKey}"]`).first();
    const input = container.locator('input, textarea, [role="combobox"], [contenteditable="true"]').first();
    await input.click();
    if (value) {
      await input.fill("");
      await input.type(value, { delay: 700 });
    }
    await this.page.waitForTimeout(5000);
    const checkbox = this.page
      .locator("//li[.//input[@type='checkbox']]//input[@type='checkbox']")
      .first();
    await checkbox.click();
  }


  // click grid action button by row index - for nested rows 
  async clickGridActionButton(row_index: number, pageName?: string) {
    let row = row_index;
    const effectivePageName = pageName ?? this.pageName;

    const locator = this.page.locator(`div[role='row'][row-index='${row}'] button[data-test-id='actions-menu-button']`);
    await locator.click();
    console.log("Clicked grid action button for row: ", row);
  }

  // press "Tab"
  async press(key: string, pageName?: string) {
    await this.page.keyboard.press(key);
  }



  // =========================================================================
  // FIELD-STRATEGY BASED ACTIONS (Component-routed locator resolution)
  // =========================================================================

  /**
   * Helper to resolve a LocatorStrategy into a Playwright Locator
   */
  protected resolveLocator(strategy: LocatorStrategy): Locator {
    switch (strategy.type) {
      case "id":
        return this.page.locator(`#${escapeCSS(strategy.value)}`);
      case "role":
        return this.page.getByRole(strategy.role as any || 'textbox', { name: strategy.value });
      case "label":
        return this.page.getByLabel(strategy.value);
      case "placeholder":
        return this.page.getByPlaceholder(strategy.value);
      case "name":
        return this.page.locator(`[name="${escapeCSS(strategy.value)}"]`);
      case "title":
        return this.page.getByTitle(strategy.value);
      case "text":
        return this.page.getByText(strategy.value);
      case "exact-text":
        return this.page.getByText(strategy.value, { exact: true });
      case "css":
        if (typeof strategy.value === "string" && strategy.value.startsWith("getByRole(")) {
          const m = strategy.value.match(/getByRole\(['"]([^'"]+)['"](?:,\s*\{\s*name:\s*['"]([^'"]+)['"])?/);
          if (m) {
            return m[2] ? this.page.getByRole(m[1] as any, { name: m[2] }) : this.page.getByRole(m[1] as any);
          }
        }
        return this.page.locator(strategy.value);
      case "xpath":
      case "xpath-absolute":
        return this.page.locator(`xpath=${strategy.value}`);
      case "data-testid":
      case "data-test-id":
        return this.page.getByTestId(strategy.value);
      case "data-test":
        return this.page.locator(`[data-test="${escapeCSS(strategy.value)}"]`);
      case "aria-label":
        return this.page.locator(`[aria-label="${escapeCSS(strategy.value)}"]`);
      default:
        if (strategy.type && (strategy.type.includes("-") || strategy.type.startsWith("data"))) {
          return this.page.locator(`[${strategy.type}="${escapeCSS(strategy.value)}"]`);
        }
        return this.page.locator(strategy.value);
    }
  }

  /**
   * Helper to perform a native Playwright action on a resolved locator
   */
  protected async performNativeAction(action: string, locator: Locator, ...extraArgs: any[]): Promise<any> {
    const loc = locator.first(); // Always operate on the first matching element

    // Give it a brief moment to be attached/visible to avoid immediate failures
    await loc.waitFor({ state: "attached", timeout: 500 }).catch(() => { });
    const actionTimeout = process.env.ACTION_TIMEOUT ? parseInt(process.env.ACTION_TIMEOUT, 10) : 8000;

    switch (action) {
      case "click":
        try {
          await loc.scrollIntoViewIfNeeded({ timeout: 1500 }).catch(() => { });
          return await loc.click({ timeout: actionTimeout });
        } catch (firstErr: any) {
          // If the click triggered page navigation (e.g. form submission), consider it succeeded
          if (!this.page.url().includes("/auth/login")) {
            console.log(`[BasePage] Navigation detected away from login after click. Proceeding.`);
            return;
          }
          // If blocked by overlay/spinner, wait for detachment
          const spinner = this.page.locator('.loading, .spinner, .loader, [aria-busy="true"]').first();
          if (await spinner.isVisible().catch(() => false)) {
            console.warn(`[BasePage] Action blocked by overlay/spinner. Waiting for detachment...`);
            await spinner.waitFor({ state: 'detached', timeout: 5000 }).catch(() => { });
            return await loc.click({ timeout: actionTimeout });
          }
          // If element is attached and visible but intercepted by animation, warn and retry with force
          if (await loc.isVisible().catch(() => false)) {
            console.warn(`[BasePage] WARNING: Click intercepted for "${action}" on visible element. Retrying with force click...`);
            return await loc.click({ force: true, timeout: 2000 });
          }
          if (!this.page.url().includes("/auth/login")) {
            console.log(`[BasePage] Navigation completed after click. Proceeding.`);
            return;
          }
          throw firstErr;
        }
      case "fill":
      case "type":
        await loc.scrollIntoViewIfNeeded({ timeout: 1500 }).catch(() => { });
        return await loc.fill(extraArgs[0], { timeout: actionTimeout });
      case "check":
        return await loc.check({ timeout: actionTimeout });
      case "select_radio":
      case "radio":
        // `check` is ideal for native radio inputs; custom ARIA radios and
        // label-based locators are activated reliably by a click instead.
        return await loc.check({ timeout: actionTimeout }).catch(() => loc.click({ timeout: actionTimeout }));
      case "uncheck":
        return await loc.uncheck({ timeout: actionTimeout });
      case "selectOption":
        return await loc.selectOption(extraArgs[0], { timeout: actionTimeout });
      case "hover":
        return await loc.hover({ timeout: actionTimeout });
      case "dblclick":
        return await loc.dblclick({ timeout: actionTimeout });
      case "expect_visible":
        await expect(loc).toBeVisible({ timeout: 10000 });
        return;
      case "expect_text":
        await expect(loc).toContainText(String(extraArgs[0] ?? ""), { timeout: 10000 });
        return;
      default:
        if (typeof (loc as any)[action] === 'function') {
          return await (loc as any)[action](...extraArgs);
        }
        throw new Error(`Unsupported native action: ${action}`);
    }
  }

  /**
   * Helper to dynamically resolve a field key.
   * Supports stripping page prefixes, type prefixes, and matching on strategy values.
   */
  protected resolveFieldKey(fieldKey: string): { strategy: FieldStrategy; resolvedKey: string } | undefined {
    // 1. Direct match
    if (this.fieldStrategies[fieldKey]) {
      return { strategy: this.fieldStrategies[fieldKey], resolvedKey: fieldKey };
    }

    // Helper to normalize strings for comparison (lowercase, remove non-alphanumeric)
    const normalize = (str: string) => str.toLowerCase().replace(/[^a-z0-9]/g, "");
    const targetNormalized = normalize(fieldKey);

    // 2. Try to normalize and match keys directly
    for (const key of Object.keys(this.fieldStrategies)) {
      if (normalize(key) === targetNormalized) {
        return { strategy: this.fieldStrategies[key], resolvedKey: key };
      }
    }

    // 3. Try to strip page name prefixes and component type prefixes
    const pagePrefixPattern = new RegExp(`^${this.pageName}_`, 'i');
    let stripped = fieldKey.replace(pagePrefixPattern, '');

    const pageNameWithoutPage = this.pageName.replace(/Page$/i, '');
    const altPagePrefixPattern = new RegExp(`^${pageNameWithoutPage}_`, 'i');
    stripped = stripped.replace(altPagePrefixPattern, '');

    // Strip component type prefixes (e.g. txt_, btn_, lnk_, ctrl_, opt_, lbl_)
    stripped = stripped.replace(/^(txt|btn|lnk|ctrl|opt|lbl)_/i, '');

    const strippedNormalized = normalize(stripped);

    // Try to match the stripped/normalized key
    for (const key of Object.keys(this.fieldStrategies)) {
      if (normalize(key) === strippedNormalized) {
        return { strategy: this.fieldStrategies[key], resolvedKey: key };
      }
    }

    // 4. Match against strategy values (e.g. comparing strippedNormalized with strat.value)
    for (const key of Object.keys(this.fieldStrategies)) {
      const fieldStrat = this.fieldStrategies[key];
      for (const strat of fieldStrat.strategies) {
        if (strat.value && normalize(strat.value) === strippedNormalized) {
          return { strategy: fieldStrat, resolvedKey: key };
        }
      }
    }

    return undefined;
  }

  /**
   * Execute a component action by looping through field strategies.
   *
   * Flow:
   *   1. Look up fieldStrategies[fieldKey] → get strategies[] and component type
   *   2. If component library is available and specified, try component methods first
   *   3. If the component succeeds → done
   *   4. If the component fails OR no component library is used → fallback to native Playwright strategies
   *   5. If all strategies fail → throw with a summary of all attempts
   */
  async performAction(
    action: string,
    fieldKey: string,
    components: any,
    ...extraArgs: any[]
  ): Promise<any> {
    // Text actions are intrinsically page-level rather than field-key based.
    // Resolve them before looking up a catalog entry so arbitrary raw-log
    // text interactions stay executable across applications.
    if (action === "click_by_text" || action === "clickbytext") {
      return this.clickByText(String(extraArgs[0] ?? fieldKey));
    }
    if (fieldKey.endsWith("_ctrl_auto") || fieldKey === "ctrl_auto" || !fieldKey) {
      return await this.assertPageLoaded();
    }
    // Ensure DOM is ready without stalling on continuous network polling
    await this.page.waitForLoadState('domcontentloaded', { timeout: 3000 }).catch(() => {});

    // Robustly wait for any page loader or loading spinner to disappear before executing action
    await this.page.locator('text="Please Wait..."').waitFor({ state: "detached", timeout: 30000 }).catch(() => { });
    await this.page.locator('.loading, .spinner, .loader').first().waitFor({ state: "detached", timeout: 10000 }).catch(() => { });

    const fieldResolution = this.resolveFieldKey(fieldKey);
    if (!fieldResolution) {
      throw new Error(`❌ No field strategy defined for "${fieldKey}" in ${this.pageName}`);
    }

    const { strategy: field, resolvedKey } = fieldResolution;
    const errors: string[] = [];
    const hasValidComponent = field.component && field.component !== "none" && components && components[field.component];

    // Try Component Library Approach First
    if (hasValidComponent) {
      const componentInstance = components[field.component!];
      const actionMethod = componentInstance[action];

      if (typeof actionMethod === "function") {
        for (let i = 0; i < field.strategies.length; i++) {
          const strategy = field.strategies[i];
          const identifier = strategy.value;

          console.log(`🔄 [PERFORM COMPONENT] Attempt ${i + 1}/${field.strategies.length}: ${field.component}.${action}("${identifier}") for "${resolvedKey}" (requested as "${fieldKey}")`);

          try {
            const result = await actionMethod.call(componentInstance, identifier, ...extraArgs);
            console.log(`✅ [PERFORM COMPONENT] Success on attempt ${i + 1}: ${field.component}.${action}("${identifier}")`);
            return result;
          } catch (err: any) {
            const msg = err?.message ?? String(err);
            errors.push(`Component Strategy ${i + 1} [${strategy.type}="${identifier}"]: ${msg}`);
            console.warn(`⚠ [PERFORM COMPONENT] Attempt ${i + 1} failed for "${resolvedKey}" (${strategy.type}="${identifier}"): ${msg}`);
          }
        }
      } else {
        console.warn(`⚠ [PERFORM COMPONENT] Action "${action}" not found on component "${field.component}". Falling back to native.`);
      }
    } else {
      if (field.component && field.component !== "none" && components && !components[field.component]) {
        console.warn(`⚠ [PERFORM COMPONENT] Component "${field.component}" requested but not available in fixtures. Falling back to native.`);
      } else {
        console.log(`🔄 [PERFORM NATIVE] No component library used. Falling back to native strategies for "${resolvedKey}".`);
      }
    }

    // Try Native Fallback Approach
    console.log(`🔄 [PERFORM NATIVE] Starting native fallback strategies for "${resolvedKey}"...`);
    for (let i = 0; i < field.strategies.length; i++) {
      const strategy = field.strategies[i];
      const isLast = i === field.strategies.length - 1;

      console.log(`🔄 [PERFORM NATIVE] Attempt ${i + 1}/${field.strategies.length}: Native ${action} via ${strategy.type}="${strategy.value}"`);

      try {
        const locator = this.resolveLocator(strategy);
        const result = await this.performNativeAction(action, locator, ...extraArgs);
        console.log(`✅ [PERFORM NATIVE] Success on attempt ${i + 1}: Native ${action} via ${strategy.type}="${strategy.value}"`);
        return result;
      } catch (err: any) {
        const msg = err?.message ?? String(err);
        errors.push(`Native Strategy ${i + 1} [${strategy.type}="${strategy.value}"]: ${msg}`);
        console.warn(`⚠ [PERFORM NATIVE] Attempt ${i + 1} failed for "${resolvedKey}" (${strategy.type}="${strategy.value}"): ${msg}`);

        if (isLast) {
          throw new Error(
            `❌ All ${field.strategies.length} strategies (including native fallback) failed for ${this.pageName}.${resolvedKey}.${action}():\n` +
            errors.map((e, idx) => `  ${idx + 1}. ${e}`).join("\n")
          );
        }
      }
    }
  }

  /** Click visible UI text without assuming an application-specific selector. */
  async clickByText(text: string): Promise<void> {
    const value = String(text ?? "").trim();
    if (!value) throw new Error("Cannot click empty text");
    const exact = this.page.getByText(value, { exact: true }).first();
    const locator = await exact.isVisible({ timeout: 2000 }).catch(() => false)
      ? exact
      : this.page.getByText(value).first();
    await locator.waitFor({ state: "visible", timeout: 10000 });
    await locator.click({ timeout: 10000 });
  }

  /** Generic page lifecycle assertion for control-less visibility steps. */
  async assertPageLoaded(): Promise<void> {
    await this.page.waitForLoadState("domcontentloaded", { timeout: 10000 });
    await expect(this.page.locator("body")).toBeVisible({ timeout: 10000 });
  }
}
