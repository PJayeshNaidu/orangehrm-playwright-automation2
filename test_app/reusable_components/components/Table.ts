import { expect, Page, Locator } from "@playwright/test";
import { Fixture, When, Then } from "playwright-bdd/decorators";
import { Base } from "./Base";

@Fixture("table")
export class Table extends Base {

  private tableLocators;
  constructor(page: Page) {
    super(page);
    this.tableLocators = (identifier: string, parent: Page | Locator) => {
      return [
        parent.locator("table", { hasText: identifier }),
        parent.locator(`[data-testid="${identifier}"]`),
        parent.locator(`[class*="${identifier}"]`)
      ];
    };
  }

  async get(identifier: string) {

    return this.getLocator(
      this.tableLocators(identifier, this.page)
    );
  }

  @Then("I verify row with text {string} exists in table {string}")
  async verifyRow(text: string, tableName: string) {
    const table = await this.get(tableName);
    const row = table.locator("tr", { hasText: text });
    await expect(row).toBeVisible();
  }

  @When("I click table cell with text {string} in table {string}")
  async clickCell(text: string, tableName: string) {
    const table = await this.get(tableName);
    await table.locator("td", { hasText: text }).click();
  }

}