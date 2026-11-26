import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class CartHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["CartHtmlPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "CartHtmlPage_ctrl_auto" },
      ],
      component: "none",
    };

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
  }
}
