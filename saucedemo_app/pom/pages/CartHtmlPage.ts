import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class CartHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["Checkout"] = {
      strategies: [
        { type: "data-test", value: "checkout" },
        { type: "id", value: "checkout" },
        { type: "role", value: "Checkout", role: "button" },
        { type: "label", value: "Checkout" },
        { type: "name", value: "checkout" },
        { type: "exact-text", value: "Checkout" },
        { type: "text", value: "Checkout" },
        { type: "xpath", value: "//*[@id=\"cart_contents_container\"]/div[1]/div[2]/button[2]", anchor: "cart_contents_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[2]/button[2]", anchor: "contents_wrapper" },
        { type: "css", value: "#checkout" },
        { type: "css", value: "button.btn.btn_action.btn_medium" },
        { type: "css", value: "button[name=\"checkout\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Remove"] = {
      strategies: [
        { type: "data-test", value: "remove-sauce-labs-bike-light" },
        { type: "id", value: "remove-sauce-labs-bike-light" },
        { type: "role", value: "Remove", role: "button" },
        { type: "label", value: "Remove" },
        { type: "name", value: "remove-sauce-labs-bike-light" },
        { type: "exact-text", value: "Remove" },
        { type: "text", value: "Remove" },
        { type: "xpath", value: "//*[@id=\"cart_contents_container\"]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]", anchor: "cart_contents_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#remove-sauce-labs-bike-light" },
        { type: "css", value: "button.btn.btn_secondary.btn_small" },
        { type: "css", value: "button[name=\"remove-sauce-labs-bike-light\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CartHtmlPage_btn_Checkout"] = {
      strategies: [
        { type: "data-test", value: "checkout" },
        { type: "id", value: "checkout" },
        { type: "role", value: "Checkout", role: "button" },
        { type: "label", value: "Checkout" },
        { type: "name", value: "checkout" },
        { type: "exact-text", value: "Checkout" },
        { type: "text", value: "Checkout" },
        { type: "xpath", value: "//*[@id=\"cart_contents_container\"]/div[1]/div[2]/button[2]", anchor: "cart_contents_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[2]/button[2]", anchor: "contents_wrapper" },
        { type: "css", value: "#checkout" },
        { type: "css", value: "button.btn.btn_action.btn_medium" },
        { type: "css", value: "button[name=\"checkout\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CartHtmlPage_btn_Remove"] = {
      strategies: [
        { type: "data-test", value: "remove-sauce-labs-bike-light" },
        { type: "id", value: "remove-sauce-labs-bike-light" },
        { type: "role", value: "Remove", role: "button" },
        { type: "label", value: "Remove" },
        { type: "name", value: "remove-sauce-labs-bike-light" },
        { type: "exact-text", value: "Remove" },
        { type: "text", value: "Remove" },
        { type: "xpath", value: "//*[@id=\"cart_contents_container\"]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]", anchor: "cart_contents_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#remove-sauce-labs-bike-light" },
        { type: "css", value: "button.btn.btn_secondary.btn_small" },
        { type: "css", value: "button[name=\"remove-sauce-labs-bike-light\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[4]/div[2]/div[2]/button[1]" },
      ],
      component: "none",
    };
    this.fieldStrategies["Continue Shopping"] = {
      strategies: [
        { type: "data-test", value: "continue-shopping" },
        { type: "id", value: "continue-shopping" },
        { type: "name", value: "continue-shopping" },
        { type: "exact-text", value: "Continue Shopping" },
        { type: "text", value: "Continue Shopping" },
        { type: "css", value: "#continue-shopping" },
        { type: "css", value: "[data-test='continue-shopping']" }
      ],
      component: "none",
    };
    this.fieldStrategies["CartHtmlPage_btn_ContinueShopping"] = this.fieldStrategies["Continue Shopping"];
  }
}
