import { Page } from "@playwright/test";

export class Actions {
  constructor(private page: Page) {}

  async click(selector: string) {
    await this.page.click(selector);
  }

  async fill(selector: string, value: string) {
    await this.page.fill(selector, value);
  }

  async expectVisible(selector: string) {
    await this.page.waitForSelector(selector, { state: "visible" });
  }

  async navigate(url: string) {
    await this.page.goto(url);
  }
}