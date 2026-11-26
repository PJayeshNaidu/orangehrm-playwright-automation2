import { setWorldConstructor, World, IWorldOptions } from "@cucumber/cucumber";
import { Page } from "@playwright/test";

export interface TestWorld extends World {
  page: Page;
}

class CustomWorld extends World implements TestWorld {
  page!: Page;

  constructor(options: IWorldOptions) {
    super(options);
  }

  setPage(page: Page) {
    this.page = page;
  }
}

setWorldConstructor(CustomWorld);