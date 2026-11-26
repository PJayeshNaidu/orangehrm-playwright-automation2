// Loaded only by the self-healing runner; existing project hooks remain intact.
const { Before, After, AfterStep, Status } = require('@cucumber/cucumber');
const fs = require('fs');
const path = require('path');
let restored = false;
Before(async function () {
  const checkpointPath = process.env.SELF_HEALING_CHECKPOINT;
  if (!checkpointPath || restored) return;
  const page = this.page;
  if (!page || typeof page.context !== 'function') throw new Error('Cannot restore self-healing checkpoint: no Playwright page on world');
  const state = JSON.parse(fs.readFileSync(checkpointPath, 'utf8'));
  const context = page.context();
  await context.clearCookies();
  await context.addCookies(state.storageState.cookies || []);
  for (const origin of state.storageState.origins || []) {
    await page.goto(origin.origin);
    await page.evaluate(items => {
      localStorage.clear();
      for (const item of items) localStorage.setItem(item.name, item.value);
    }, origin.localStorage || []);
  }
  await page.goto(state.url);
  await page.evaluate(items => {
    sessionStorage.clear();
    for (const [key, value] of Object.entries(items)) sessionStorage.setItem(key, value);
  }, state.sessionStorage || {});
  await page.reload();
  restored = true;
});

AfterStep(async function ({ result, pickleStep }) {
  if (!result || result.status !== Status.FAILED || !process.env.SELF_HEALING_REPORT_DIR) return;
  const page = this.page;
  if (!page || typeof page.screenshot !== 'function') return;
  const dir = process.env.SELF_HEALING_REPORT_DIR;
  fs.mkdirSync(dir, { recursive: true });
  const errors = [];
  try { await page.screenshot({ path: path.join(dir, 'failure.png'), fullPage: true }); }
  catch (e) { errors.push(`Screenshot: ${String(e)}`); }
  try { fs.writeFileSync(path.join(dir, 'failure.html'), await page.content(), 'utf8'); }
  catch (e) { errors.push(`DOM: ${String(e)}`); }
  if (errors.length) fs.writeFileSync(path.join(dir, 'capture_errors.log'), errors.join('\n'), 'utf8');
});

let checkpoint = 0;
After(async function ({ result, pickle }) {
  if (!result || result.status !== Status.PASSED || !process.env.SELF_HEALING_REPORT_DIR) return;
  const page = this.page;
  if (!page || typeof page.context !== 'function') return;
  const dir = path.join(process.env.SELF_HEALING_REPORT_DIR, 'checkpoints');
  fs.mkdirSync(dir, { recursive: true });
  const name = `scenario_${String(++checkpoint).padStart(3, '0')}`;
  try {
    const state = await page.context().storageState();
    const session = await page.evaluate(() => Object.fromEntries(Object.entries(sessionStorage)));
    fs.writeFileSync(path.join(dir, `${name}.json`), JSON.stringify({
      scenario: pickle.name, url: page.url(), storageState: state, sessionStorage: session
    }, null, 2), 'utf8');
  } catch (e) {
    fs.writeFileSync(path.join(dir, `${name}_error.log`), String(e), 'utf8');
  }
});
