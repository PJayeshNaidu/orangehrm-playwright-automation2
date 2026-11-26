import { TestWorld } from './support/world';

// -------------------------------------------------------------------------
// PAGE ALIAS MAP — Gherkin-friendly names → actual POM class names
// -------------------------------------------------------------------------
const PAGE_ALIASES: Record<string, string> = {
  login:  'LoginPage',
  home:   'HomePage',
  orders: 'ClientManagementPage',
};

/**
 * Resolve a page object instance by its Gherkin alias ("login", "home", "orders").
 */
export function getPage(world: TestWorld, alias: string): any {
  const pageName = PAGE_ALIASES[alias];
  if (!pageName) {
    const known = Object.keys(PAGE_ALIASES).join(', ');
    throw new Error(`❌ Unknown page alias "${alias}". Known aliases: ${known}`);
  }
  return resolvePage(world, pageName);
}

/**
 * Resolve a page object instance from the TestWorld by class name.
 */
export function resolvePage(world: TestWorld, pageName: string): any {
  const pagesInstance: any = world.pages;

  if (!pagesInstance) {
    throw new Error(`❌ world.pages is undefined`);
  }

  const map: Map<string, any> = pagesInstance.pages;

  if (map && map instanceof Map && map.has(pageName)) {
    return map.get(pageName);
  }

  throw new Error(`❌ Page not found: ${pageName}`);
}

/**
 * Get any registered page instance (they all share the same Playwright page).
 * Useful for page-agnostic steps like grid actions.
 */
export function getAnyPage(world: TestWorld): any {
  const pagesInstance: any = world.pages;
  const map: Map<string, any> = pagesInstance.pages;
  const first = map.values().next();
  if (first.done) throw new Error('❌ No pages registered');
  return first.value;
}

/**
 * Resolve a value from testData (by key) or return raw value as-is.
 */
export function resolveValue(rawValue: string, world: TestWorld): any {
  const placeholderMatch = rawValue.match(/^<(.+)>$/);
  const key = placeholderMatch ? placeholderMatch[1] : rawValue;

  if (world.testData && key in world.testData) {
    const resolved = world.testData[key];
    console.log(`🧩 [DATA] ${key} → ${JSON.stringify(resolved)}`);
    return resolved;
  }

  return rawValue;
}