import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class WebPhpPimAddEmployeePage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["WebPhpPimAddEmployeePage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "WebPhpPimAddEmployeePage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["First Name"] = {
      strategies: [
        { type: "role", value: "First Name", role: "textbox" },
        { type: "label", value: "First Name" },
        { type: "name", value: "firstName" },
        { type: "placeholder", value: "First Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-firstname" },
        { type: "css", value: "input[name=\"firstName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(1) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Middle Name"] = {
      strategies: [
        { type: "role", value: "Middle Name", role: "textbox" },
        { type: "label", value: "Middle Name" },
        { type: "name", value: "middleName" },
        { type: "placeholder", value: "Middle Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-middlename" },
        { type: "css", value: "input[name=\"middleName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(2) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Last Name"] = {
      strategies: [
        { type: "role", value: "Last Name", role: "textbox" },
        { type: "label", value: "Last Name" },
        { type: "name", value: "lastName" },
        { type: "placeholder", value: "Last Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[3]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-lastname" },
        { type: "css", value: "input[name=\"lastName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(3) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[3]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Save"] = {
      strategies: [
        { type: "role", value: "Save", role: "button" },
        { type: "label", value: "Save" },
        { type: "exact-text", value: "Save" },
        { type: "text", value: "Save" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/button[2]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space" },
        { type: "css", value: "div.oxd-layout-context:nth-of-type(2) > div.orangehrm-background-container > div.orangehrm-card-container > form.oxd-form > div.oxd-form-actions:nth-of-type(2) > button.oxd-button.oxd-button--medium:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/button[2]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimAddEmployeePage_txt_Firstname"] = {
      strategies: [
        { type: "role", value: "First Name", role: "textbox" },
        { type: "label", value: "First Name" },
        { type: "name", value: "firstName" },
        { type: "placeholder", value: "First Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-firstname" },
        { type: "css", value: "input[name=\"firstName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(1) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimAddEmployeePage_txt_Middlename"] = {
      strategies: [
        { type: "role", value: "Middle Name", role: "textbox" },
        { type: "label", value: "Middle Name" },
        { type: "name", value: "middleName" },
        { type: "placeholder", value: "Middle Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-middlename" },
        { type: "css", value: "input[name=\"middleName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(2) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimAddEmployeePage_txt_Lastname"] = {
      strategies: [
        { type: "role", value: "Last Name", role: "textbox" },
        { type: "label", value: "Last Name" },
        { type: "name", value: "lastName" },
        { type: "placeholder", value: "Last Name" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[3]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus.orangehrm-lastname" },
        { type: "css", value: "input[name=\"lastName\"]" },
        { type: "css", value: "div.oxd-grid-item.oxd-grid-item--gutters > div.oxd-input-group > div.--name-grouped-field:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space:nth-of-type(3) > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[3]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimAddEmployeePage_btn_Save"] = {
      strategies: [
        { type: "role", value: "Save", role: "button" },
        { type: "label", value: "Save" },
        { type: "exact-text", value: "Save" },
        { type: "text", value: "Save" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/button[2]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space" },
        { type: "css", value: "div.oxd-layout-context:nth-of-type(2) > div.orangehrm-background-container > div.orangehrm-card-container > form.oxd-form > div.oxd-form-actions:nth-of-type(2) > button.oxd-button.oxd-button--medium:nth-of-type(2)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/button[2]" },
      ],
      component: "none",
    };
  }
}
