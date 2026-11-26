import fs from "fs";
import path from "path";
import { Page } from "@playwright/test";
import { BasePage } from "./BasePage";

/**
 * Constructor signature for Page Objects
 */
type PageObjectCtor = new (page: Page) => BasePage;

export class Pages {
  private page: Page;
  private pages: Map<string, BasePage> = new Map();
  private projectRoot: string;

  constructor(page: Page, projectRoot?: string) {
    this.page = page;

    // --------------------------------------------------
    // Normalize project root (PW + Cucumber safe)
    // --------------------------------------------------
    const rawRoot =
      projectRoot ||
      process.env.PROJECT_ROOT ||
      process.cwd();

    this.projectRoot = path.isAbsolute(rawRoot)
      ? rawRoot
      : path.resolve(rawRoot);

    console.log(
      `🧩 Pages initialized with projectRoot = ${this.projectRoot}`
    );

    this.loadAllPages();
  }

  // --------------------------------------------------
  // Load all Page Object classes dynamically
  // --------------------------------------------------
  private loadAllPages() {
    const pagesDir = path.join(
      this.projectRoot,
      "src",
      "pom",
      "pages"
    );

    if (!fs.existsSync(pagesDir)) {
      throw new Error(
        `❌ Pages directory not found: ${pagesDir}`
      );
    }

    const files = fs
      .readdirSync(pagesDir)
      .filter(
        f =>
          f.endsWith(".ts") &&
          !f.startsWith("BasePage") &&
          !f.startsWith("Pages")
      );

    for (const file of files) {
      const fullPath = path.join(pagesDir, file);
      const moduleExports = require(fullPath);

      for (const exported of Object.values(moduleExports)) {
        // Runtime guard + TS-safe cast
        if (
          typeof exported === "function" &&
          exported.prototype instanceof BasePage
        ) {
          const PageCtor = exported as PageObjectCtor;
          const instance = new PageCtor(this.page);
          this.pages.set(instance.constructor.name, instance);
        }
      }
    }

    console.log(
      "📄 Loaded POM page classes:",
      Array.from(this.pages.keys())
    );
  }

  setCurrentPage(pageName: string, page: Page) {
  if (!this.pages.has(pageName)) {
    throw new Error(`Page not registered: ${pageName}`);
  }
  this.pages.get(pageName)!.setPage(page);
  }
    register(pageName: string, page: Page) {
  if (!this.pages.has(pageName)) {
    throw new Error(`Page not registered: ${pageName}`);
  }
  this.pages.get(pageName)!.setPage(page);
  }


  // --------------------------------------------------
  // Canonical API
  // --------------------------------------------------
  getPage<T extends BasePage>(pageName: string): T {
    const page = this.pages.get(pageName);
    if (!page) {
      throw new Error(`❌ Page not found: ${pageName}`);
    }
    return page as T;
  }

  // --------------------------------------------------
  // Backward-compat alias (workflows use this)
  // --------------------------------------------------
  get<T extends BasePage>(pageName: string): T {
    return this.getPage<T>(pageName);
  }

  // --------------------------------------------------
  // Get all page names (for debugging/lookup)
  // --------------------------------------------------
  keys(): string[] {
    return Array.from(this.pages.keys());
  }
}
