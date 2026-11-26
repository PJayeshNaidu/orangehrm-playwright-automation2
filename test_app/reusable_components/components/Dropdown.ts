import { Page, Locator } from "@playwright/test";
import { Fixture, When, Then } from "playwright-bdd/decorators";
import { Base, Options } from "./Base";

@Fixture("dropdown")
export class Dropdown extends Base {

  private readonly dropdownLocators:
  (identifier: string | RegExp, parent: Page | Locator) => Locator[];

  private readonly dropdown:
  (identifier: string | RegExp, parent?: Locator, options?: Options) => Promise<Locator>;

  constructor(page: Page) {
    super(page);
    this.dropdownLocators = (identifier: string | RegExp, parent: Page | Locator): Locator[] => {
      return [
        parent.getByLabel(identifier),
        parent.getByRole("combobox", { name: identifier }),
        parent.locator(`select[name="${identifier}"]`),
        parent.locator(`select[id="${identifier}"]`),
        parent.locator(`[data-testid="${identifier}"]`),
        parent.locator(`[aria-label="${identifier}"]`),
        parent.locator(`[class*="${identifier}"]`)
      ];
    };

    this.dropdown = async (identifier, parent, options) => {
      const base = parent ?? this.page;
      const dropdownLocators = this.dropdownLocators(identifier, base);
      return this.getLocator(dropdownLocators, options);
    };
  }

  async get(identifier: string) {
    return this.dropdown(identifier);
  }

  async all(identifier: string | RegExp, parent?: Locator) {
    const base = parent ?? this.page;
    const dropdownLocators = this.dropdownLocators(identifier, base);
    return this._all(dropdownLocators);
  }

  @When("I select {string} from {string}")
  async select(option: string, identifier: string) {
    const dropdown = await this.dropdown(identifier);
    await dropdown.selectOption({ label: option });
  }

  @Then("the dropdown {string} should have value {string}")
  async verifySelected(identifier: string, value: string) {
    const dropdown = await this.dropdown(identifier);
    const selectedValue = await dropdown.inputValue();
    if (selectedValue !== value) {
      throw new Error(`Expected dropdown value ${value} but found ${selectedValue}`);
    }
  }
}