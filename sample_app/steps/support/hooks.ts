import { Before, After, setDefaultTimeout } from "@cucumber/cucumber";
import { firefox, Page, Browser, BrowserContext } from "@playwright/test";
import { TestWorld } from "./world";

setDefaultTimeout(60 * 1000);

let browser: Browser;
let context: BrowserContext;
let page: Page;

Before(async function (this: TestWorld) {
  browser = await firefox.launch({ headless: false });
  context = await browser.newContext();
  page = await context.newPage();
  this.setPage(page);
});

After(async function () {
  await context.close();
  await browser.close();
});