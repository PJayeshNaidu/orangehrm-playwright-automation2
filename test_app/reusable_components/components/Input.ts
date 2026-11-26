import { expect, Page, Locator } from "@playwright/test";
import { Fixture, When, Then } from "playwright-bdd/decorators";
import { Base } from "./Base";

@Fixture("input")
export class Input extends Base {

  private readonly inputLocators;
  constructor(page: Page) {
    super(page);
    this.inputLocators = (identifier: string, parent: Page | Locator) => {
      return [
        parent.getByText(identifier, { exact: true }),
        parent.getByLabel(identifier),
        parent.getByPlaceholder(identifier),
        parent.locator(`input[name="${identifier}"]`),
        parent.locator(`input[id="${identifier}"]`),
        parent.locator(`[data-testid="${identifier}"]`)
      ];
    };
  }
  async get(identifier: string) {
    return this.getLocator(this.inputLocators(identifier, this.page));
  }

  @When("I enter in {string} the value {string}")
  async fill(field: string, value: string) {
    const input = await this.get(field);
    await input.fill(value);
  }

  @When("I clear the input {string}")
  async clear(field: string) {
    const input = await this.get(field);
    await input.clear();
  }

  @Then("the input {string} should contain {string}")
  async verify(field: string, value: string) {
    const input = await this.get(field);
    await expect(input).toHaveValue(value);
  }
}