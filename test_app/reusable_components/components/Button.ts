import { expect, FrameLocator, Locator, Page } from "@playwright/test";
import { Fixture, When, Then } from "playwright-bdd/decorators";
import { Base, Options } from "./Base";

@Fixture("button")
export class Button extends Base {

  private readonly buttonLocators:
  (identifier: string | RegExp, parent: FrameLocator | Locator | Page) => Locator[];

  private readonly button:
  (identifier: string | RegExp, parent?: FrameLocator | Locator, options?: Options) => Promise<Locator>;

  constructor(page: Page) {

    super(page);

    this.buttonLocators = (identifier, parent) => {
      const textLocator = parent.getByText(identifier, { exact: true });
      return [
        parent.getByRole("button", { name: identifier }),
        parent.locator("button", { has: textLocator }),
        parent.locator("a", { has: textLocator }),
        parent.locator(`[data-testid="${identifier}"]`),
        parent.locator(`[id="${identifier}"]`),
        parent.locator(`[class*="${identifier}"]`),
        parent.locator(`[aria-label="${identifier}"]`)
      ];
    };

    this.button = async (identifier, parent, options) => {
      const base = parent ?? this.page;
      const buttonLocators = this.buttonLocators(identifier, base);
      return this.getLocator(buttonLocators, options);
    };
  }

  async get(identifier: string) {
    return this.button(identifier);
  }

  async all(identifier: string | RegExp, parent?: Locator) {
    const base = parent ?? this.page;
    const buttonLocators = this.buttonLocators(identifier, base);
    return this._all(buttonLocators);
  }

  @When("I click on the button {string}")
  async click(identifier: string) {
    const button = await this.button(identifier);
    if (await button.count() > 1)
      await button.first().click();
    else
      await button.click();
  }

  @When("I click on the exact button {string}")
  async clickExact(identifier: string) {
    const exactIdentifier = new RegExp(`^${identifier}$`);
    const button = await this.button(exactIdentifier);
    await button.click();
  }

  @When("I click on the first button {string}")
  async clickFirst(identifier: string) {
    const button = await this.button(identifier);
    await button.first().click();
  }

  @When("I click on the last button {string}")
  async clickLast(identifier: string) {
    const button = await this.button(identifier);
    await button.last().click();
  }

  @When("I hover on the button {string}")
  async hover(identifier: string) {
    const button = await this.button(identifier);
    await button.hover();
  }

  @Then("the button {string} should be visible")
  async isVisible(identifier: string) {
    const button = await this.button(identifier);
    await expect(button).toBeVisible();
  }

  @Then("the button {string} should be disabled")
  async isDisabled(identifier: string) {
    const button = await this.button(identifier);
    await expect(button).toBeDisabled();
  }
}