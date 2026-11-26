import { Page, Locator } from "@playwright/test";

export interface Options {
  timeout?: number;
  state?: "visible" | "hidden";
}

export class Base {
  constructor(public readonly page: Page) {}
  async getLocator(locators: Locator[], options?: Options): Promise<Locator> {
    for (const locator of locators) {
      try {
        const element = locator.first();

        await element.waitFor({
          state: options?.state ?? "visible",
          timeout: options?.timeout ?? 3000
        });

        return element;

      } catch (error) {
        // try next locator
      }
    }

    throw new Error("Unable to resolve locator");
  }

  async _all(locators: Locator[]): Promise<Locator[]> {
    const results: Locator[] = [];

    for (const locator of locators) {
      if (await locator.count()) {
        results.push(locator);
      }
    }
    return results;
  }
}