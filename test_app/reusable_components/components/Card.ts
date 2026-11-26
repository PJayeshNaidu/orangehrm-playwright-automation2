import { expect, Page, Locator } from "@playwright/test";
import { Fixture, When, Then } from "playwright-bdd/decorators";
import { Base } from "./Base";

@Fixture("card")
export class Card extends Base {

  private cardLocators;
  constructor(page: Page) {
    super(page);
    this.cardLocators = (identifier: string, parent: Page | Locator) => {
      return [
        parent.locator(".card", { hasText: identifier }),
        parent.locator(`[data-testid="${identifier}"]`),
        parent.locator(`[class*="card"]`, { hasText: identifier })
      ];
    };
  }

  async get(identifier: string) {
    return this.getLocator(
      this.cardLocators(identifier, this.page)
    );
  }

  @When("I click the card {string}")
  async click(identifier: string) {
    const card = await this.get(identifier);
    await card.click();

  }

  @Then("the card {string} should be visible")
  async visible(identifier: string) {
    const card = await this.get(identifier);
    await expect(card).toBeVisible();
  }
}