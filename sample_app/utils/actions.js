const { getControlSelector } = require('../pages');

function locatorFromSelector(page, selector) {
  const trimmed = String(selector || '').trim();
  if (trimmed.startsWith("getByRole(")) {
    const m = trimmed.match(/getByRole\('([^']+)'\s*,\s*\{\s*name:\s*'([^']+)'/);
    if (m) {
      const role = m[1];
      const name = m[2];
      return page.getByRole(role, { name });
    }
  }
  return page.locator(selector);
}

function resolveSelector(aliasOrSelector) {
  const trimmed = String(aliasOrSelector || '').trim();
  if (!trimmed) {
    throw new Error('Empty alias/selector');
  }
  try {
    return getControlSelector(trimmed);
  } catch (e) {
    return trimmed;
  }
}

async function fillInput(page, aliasOrSelector, value) {
  const selector = resolveSelector(aliasOrSelector);
  const loc = locatorFromSelector(page, selector);
  await loc.fill(value);
}

async function clickButton(page, aliasOrSelector) {
  const selector = resolveSelector(aliasOrSelector);
  const loc = locatorFromSelector(page, selector);
  await loc.click();
}

async function selectOption(page, aliasOrSelector, option) {
  const selector = resolveSelector(aliasOrSelector);
  const loc = locatorFromSelector(page, selector);
  if (option !== undefined) {
    await loc.selectOption(String(option));
  } else {
    await loc.click();
  }
}

async function expectVisible(page, aliasOrSelector) {
  const raw = String(aliasOrSelector || '').trim();
  if (!raw) {
    throw new Error('Cannot expectVisible for empty alias/selector');
  }
  try {
    const selector = getControlSelector(raw);
    const loc = locatorFromSelector(page, selector);
    await loc.waitFor({ state: 'visible' });
    return;
  } catch (e) {
    // fall through to page-level heuristic
  }
  const label = raw
    .replace(/Page$/, '')
    .replace(/_/g, ' ')
    .replace(/([a-z])([A-Z])/g, '$1 $2')
    .trim();
  const heading = page.getByRole('heading', { name: label });
  await heading.waitFor({ state: 'visible' });
}

module.exports = { fillInput, clickButton, selectOption, expectVisible };
