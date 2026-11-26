
import { Page } from '@playwright/test';

export class BasePage {
  constructor(public page: Page) {}

  async click(controlId: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.click(`[data-testid="${controlId}"]`);
  }

  async fill(controlId: string, value: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.fill(`[data-testid="${controlId}"]`, value);
  }

  async select(controlId: string, value: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.selectOption(`[data-testid="${controlId}"]`, value);
  }

  async expect_visible(controlId?: string) {
    if (!controlId || controlId.trim() === "") {
      await this.page.waitForLoadState('domcontentloaded');
      return;
    }
    await this.page.waitForSelector(`[data-testid="${controlId}"]`, { state: 'visible' });
  }

  async expect_text(controlId: string, text: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.waitForSelector(`[data-testid="${controlId}"]`, { state: 'visible' });
    const content = await this.page.textContent(`[data-testid="${controlId}"]`);
    if (!content || !content.includes(text)) {
      throw new Error(
        `Expected text '${text}' not found in control '${controlId}'.`
      );
    }
  }

  async expect_contains(text: string) {
    await this.page.waitForSelector(`text=${text}`);
  }
}
