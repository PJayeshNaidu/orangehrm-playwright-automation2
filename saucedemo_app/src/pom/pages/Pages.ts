import { Page } from '@playwright/test';
import { CartHtmlPage } from './CartHtmlPage';
import { CheckoutCompleteHtmlPage } from './CheckoutCompleteHtmlPage';
import { CheckoutStepOneHtmlPage } from './CheckoutStepOneHtmlPage';
import { CheckoutStepTwoHtmlPage } from './CheckoutStepTwoHtmlPage';
import { HomePage } from './HomePage';
import { InventoryHtmlPage } from './InventoryHtmlPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "CartHtmlPage",
      "CheckoutCompleteHtmlPage",
      "CheckoutStepOneHtmlPage",
      "CheckoutStepTwoHtmlPage",
      "HomePage",
      "InventoryHtmlPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "CartHtmlPage": return new CartHtmlPage(this.page);
      case "CheckoutCompleteHtmlPage": return new CheckoutCompleteHtmlPage(this.page);
      case "CheckoutStepOneHtmlPage": return new CheckoutStepOneHtmlPage(this.page);
      case "CheckoutStepTwoHtmlPage": return new CheckoutStepTwoHtmlPage(this.page);
      case "HomePage": return new HomePage(this.page);
      case "InventoryHtmlPage": return new InventoryHtmlPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
