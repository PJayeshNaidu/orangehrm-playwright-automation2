import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class AdminPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["AdminPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "#doLogin, form, input#username" },
      ],
      component: "none",
    };

    this.fieldStrategies["Username"] = {
      strategies: [
        { type: "id", value: "username" },
        { type: "role", value: "Username", role: "textbox" },
        { type: "label", value: "Username" },
        { type: "placeholder", value: "Enter username" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[1]/input[1]", anchor: "root-container" },
        { type: "css", value: "#username" },
        { type: "css", value: "input.form-control.mt-2" },
        { type: "css", value: "input#username" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Password"] = {
      strategies: [
        { type: "id", value: "password" },
        { type: "role", value: "Password", role: "textbox" },
        { type: "label", value: "Password" },
        { type: "placeholder", value: "Password" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[2]/input[1]", anchor: "root-container" },
        { type: "css", value: "#password" },
        { type: "css", value: "input.form-control.mt-2" },
        { type: "css", value: "input#password" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Login"] = {
      strategies: [
        { type: "id", value: "doLogin" },
        { type: "role", value: "Login", role: "button" },
        { type: "label", value: "Login" },
        { type: "exact-text", value: "Login" },
        { type: "text", value: "Login" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/button[1]", anchor: "root-container" },
        { type: "css", value: "#doLogin" },
        { type: "css", value: "button.btn.mt-3" },
        { type: "css", value: "button#doLogin" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AdminPage_txt_Username"] = {
      strategies: [
        { type: "id", value: "username" },
        { type: "role", value: "Username", role: "textbox" },
        { type: "label", value: "Username" },
        { type: "placeholder", value: "Enter username" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[1]/input[1]", anchor: "root-container" },
        { type: "css", value: "#username" },
        { type: "css", value: "input.form-control.mt-2" },
        { type: "css", value: "input#username" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AdminPage_txt_Password"] = {
      strategies: [
        { type: "id", value: "password" },
        { type: "role", value: "Password", role: "textbox" },
        { type: "label", value: "Password" },
        { type: "placeholder", value: "Password" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[2]/input[1]", anchor: "root-container" },
        { type: "css", value: "#password" },
        { type: "css", value: "input.form-control.mt-2" },
        { type: "css", value: "input#password" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AdminPage_btn_Login"] = {
      strategies: [
        { type: "id", value: "doLogin" },
        { type: "role", value: "Login", role: "button" },
        { type: "label", value: "Login" },
        { type: "exact-text", value: "Login" },
        { type: "text", value: "Login" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/button[1]", anchor: "root-container" },
        { type: "css", value: "#doLogin" },
        { type: "css", value: "button.btn.mt-3" },
        { type: "css", value: "button#doLogin" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/form[1]/button[1]" },
      ],
      component: "none",
    };
  }
}
