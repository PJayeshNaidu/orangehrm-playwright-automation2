import { setWorldConstructor, World, IWorldOptions } from "@cucumber/cucumber";
import { Page } from "@playwright/test";
import { Pages } from "../../pages/Pages";
import { test } from '../../reusable_components/fixtures'

export class TestWorld extends World {
  page!: Page;
  pages!: Pages;
  testData?: Record<string, any>;
  scenarioName!: string;
  role!: string;
  projectRoot!: string;
  inlineMode: boolean = false;  // True when using inline Examples values
 

  components: any;

  constructor(options: IWorldOptions) {
    super(options);

    this.role = process.env.ROLE || "";
    this.projectRoot = process.env.PROJECT_ROOT || "";

    // Initialize with accumulated chain data (set by cucumber runner)
    // Will be overridden per-scenario in hooks.ts
    this.testData = process.env.CHAIN_TEST_DATA
      ? JSON.parse(process.env.CHAIN_TEST_DATA)
      : {};
  }


  setPage(page: Page) {
    this.page = page;
  }

  setPages(pages: Pages) {
    this.pages = pages;
  }

  setScenarioName(name: string) {
    this.scenarioName = name;
  }

  setTestData(data: Record<string, any>) {
    this.testData = data;
  }

  getPageObject(pageName: string) {
    if (!pageName || typeof pageName !== "string") {
      throw new Error(`Invalid page name received: '${pageName}'`);
    }

    // Try direct lookup
    let pageObj = this.pages.get(pageName);

    // If not found, try case-insensitive lookup (helps avoid small errors)
    if (!pageObj) {
      const normalizedKey = this.pages.keys()
        .find((k: string) => k.toLowerCase() === pageName.toLowerCase());

      if (normalizedKey) {
        pageObj = this.pages.get(normalizedKey)!;
      }
    }

    // If still not found -> rich error
    if (!pageObj) {
      const available = this.pages.keys().join(", ");
      throw new Error(
        `Page '${pageName}' not found in World.pages.\n` +
        `Available pages: ${available || "(none loaded)"}\n` +
        `Actor: ${this.role || "default"}\n` +
        `Scenario: ${this.scenarioName || "(undefined)"}`
      );
    }

    return pageObj;
  }

}

setWorldConstructor(TestWorld);