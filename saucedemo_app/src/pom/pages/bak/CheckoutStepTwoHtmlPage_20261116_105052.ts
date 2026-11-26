import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class CheckoutStepTwoHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["CheckoutStepTwoHtmlPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "CheckoutStepTwoHtmlPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Finish"] = {
      strategies: [
        { type: "data-test", value: "finish" },
        { type: "id", value: "finish" },
        { type: "role", value: "Finish", role: "button" },
        { type: "label", value: "Finish" },
        { type: "name", value: "finish" },
        { type: "exact-text", value: "Finish" },
        { type: "text", value: "Finish" },
        { type: "xpath", value: "//*[@id=\"checkout_summary_container\"]/div[1]/div[2]/div[9]/button[2]", anchor: "checkout_summary_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[2]/div[9]/button[2]", anchor: "contents_wrapper" },
        { type: "css", value: "#finish" },
        { type: "css", value: "button.btn.btn_action.btn_medium" },
        { type: "css", value: "button[name=\"finish\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[9]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepTwoHtmlPage_btn_Finish"] = {
      strategies: [
        { type: "data-test", value: "finish" },
        { type: "id", value: "finish" },
        { type: "role", value: "Finish", role: "button" },
        { type: "label", value: "Finish" },
        { type: "name", value: "finish" },
        { type: "exact-text", value: "Finish" },
        { type: "text", value: "Finish" },
        { type: "xpath", value: "//*[@id=\"checkout_summary_container\"]/div[1]/div[2]/div[9]/button[2]", anchor: "checkout_summary_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/div[2]/div[9]/button[2]", anchor: "contents_wrapper" },
        { type: "css", value: "#finish" },
        { type: "css", value: "button.btn.btn_action.btn_medium" },
        { type: "css", value: "button[name=\"finish\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[9]/button[2]" },
      ],
      component: "none",
    };
  }
}
