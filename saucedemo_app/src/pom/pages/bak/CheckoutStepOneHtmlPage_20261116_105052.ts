import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class CheckoutStepOneHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["CheckoutStepOneHtmlPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "CheckoutStepOneHtmlPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["First Name"] = {
      strategies: [
        { type: "data-test", value: "firstName" },
        { type: "id", value: "first-name" },
        { type: "role", value: "First Name", role: "textbox" },
        { type: "aria-label", value: "First Name" },
        { type: "label", value: "First Name" },
        { type: "name", value: "firstName" },
        { type: "placeholder", value: "First Name" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[1]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[1]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#first-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"firstName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Last Name"] = {
      strategies: [
        { type: "data-test", value: "lastName" },
        { type: "id", value: "last-name" },
        { type: "role", value: "Last Name", role: "textbox" },
        { type: "aria-label", value: "Last Name" },
        { type: "label", value: "Last Name" },
        { type: "name", value: "lastName" },
        { type: "placeholder", value: "Last Name" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[2]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[2]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#last-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"lastName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Zip/Postal Code"] = {
      strategies: [
        { type: "data-test", value: "postalCode" },
        { type: "id", value: "postal-code" },
        { type: "role", value: "Zip/Postal Code", role: "textbox" },
        { type: "aria-label", value: "Zip/Postal Code" },
        { type: "label", value: "Zip/Postal Code" },
        { type: "name", value: "postalCode" },
        { type: "placeholder", value: "Zip/Postal Code" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[3]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[3]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#postal-code" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"postalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Continue"] = {
      strategies: [
        { type: "data-test", value: "continue" },
        { type: "id", value: "continue" },
        { type: "name", value: "continue" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[2]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#continue" },
        { type: "css", value: "input.submit-button.btn.btn_primary" },
        { type: "css", value: "input[name=\"continue\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepOneHtmlPage_btn_Submit"] = {
      strategies: [
        { type: "css", value: "input#continue" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepOneHtmlPage_txt_Firstname"] = {
      strategies: [
        { type: "data-test", value: "firstName" },
        { type: "id", value: "first-name" },
        { type: "role", value: "First Name", role: "textbox" },
        { type: "aria-label", value: "First Name" },
        { type: "label", value: "First Name" },
        { type: "name", value: "firstName" },
        { type: "placeholder", value: "First Name" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[1]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[1]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#first-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"firstName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepOneHtmlPage_txt_Lastname"] = {
      strategies: [
        { type: "data-test", value: "lastName" },
        { type: "id", value: "last-name" },
        { type: "role", value: "Last Name", role: "textbox" },
        { type: "aria-label", value: "Last Name" },
        { type: "label", value: "Last Name" },
        { type: "name", value: "lastName" },
        { type: "placeholder", value: "Last Name" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[2]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[2]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#last-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"lastName\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepOneHtmlPage_txt_Postalcode"] = {
      strategies: [
        { type: "data-test", value: "postalCode" },
        { type: "id", value: "postal-code" },
        { type: "role", value: "Zip/Postal Code", role: "textbox" },
        { type: "aria-label", value: "Zip/Postal Code" },
        { type: "label", value: "Zip/Postal Code" },
        { type: "name", value: "postalCode" },
        { type: "placeholder", value: "Zip/Postal Code" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[1]/div[3]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[1]/div[3]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#postal-code" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"postalCode\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutStepOneHtmlPage_btn_Continue"] = {
      strategies: [
        { type: "data-test", value: "continue" },
        { type: "id", value: "continue" },
        { type: "name", value: "continue" },
        { type: "xpath", value: "//*[@id=\"checkout_info_container\"]/div[1]/form[1]/div[2]/input[1]", anchor: "checkout_info_container" },
        { type: "xpath", value: "//*[@id=\"contents_wrapper\"]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "contents_wrapper" },
        { type: "css", value: "#continue" },
        { type: "css", value: "input.submit-button.btn.btn_primary" },
        { type: "css", value: "input[name=\"continue\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };
  }
}
