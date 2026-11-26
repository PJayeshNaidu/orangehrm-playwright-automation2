import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class HomePage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["HomePage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "HomePage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Username"] = {
      strategies: [
        { type: "data-test", value: "username" },
        { type: "id", value: "user-name" },
        { type: "role", value: "Username", role: "textbox" },
        { type: "aria-label", value: "Username" },
        { type: "label", value: "Username" },
        { type: "name", value: "user-name" },
        { type: "placeholder", value: "Username" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/div[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "root" },
        { type: "css", value: "#user-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"user-name\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Password"] = {
      strategies: [
        { type: "data-test", value: "password" },
        { type: "id", value: "password" },
        { type: "role", value: "Password", role: "textbox" },
        { type: "aria-label", value: "Password" },
        { type: "label", value: "Password" },
        { type: "name", value: "password" },
        { type: "placeholder", value: "Password" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/div[2]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "root" },
        { type: "css", value: "#password" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Login"] = {
      strategies: [
        { type: "data-test", value: "login-button" },
        { type: "id", value: "login-button" },
        { type: "name", value: "login-button" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]", anchor: "root" },
        { type: "css", value: "#login-button" },
        { type: "css", value: "input.submit-button.btn_action" },
        { type: "css", value: "input[name=\"login-button\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["login-button"] = {
      strategies: [
        { type: "data-test", value: "login-button" },
        { type: "id", value: "login-button" },
        { type: "name", value: "login-button" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]", anchor: "root" },
        { type: "css", value: "#login-button" },
        { type: "css", value: "input.submit-button.btn_action" },
        { type: "css", value: "input[name=\"login-button\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_lnk_SignUp"] = {
      strategies: [
        { type: "css", value: "a[href='/sign-up']" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_lnk_CheckoutCompleteHtml"] = {
      strategies: [
        { type: "css", value: "a[href='/checkout-complete.html']" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_UserName"] = {
      strategies: [
        { type: "data-test", value: "username" },
        { type: "id", value: "user-name" },
        { type: "role", value: "Username", role: "textbox" },
        { type: "aria-label", value: "Username" },
        { type: "label", value: "Username" },
        { type: "name", value: "user-name" },
        { type: "placeholder", value: "Username" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/div[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]", anchor: "root" },
        { type: "css", value: "#user-name" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"user-name\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_txt_Password"] = {
      strategies: [
        { type: "data-test", value: "password" },
        { type: "id", value: "password" },
        { type: "role", value: "Password", role: "textbox" },
        { type: "aria-label", value: "Password" },
        { type: "label", value: "Password" },
        { type: "name", value: "password" },
        { type: "placeholder", value: "Password" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/div[2]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]", anchor: "root" },
        { type: "css", value: "#password" },
        { type: "css", value: "input.input_error.form_input" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_btn_Login"] = {
      strategies: [
        { type: "data-test", value: "login-button" },
        { type: "id", value: "login-button" },
        { type: "name", value: "login-button" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]", anchor: "root" },
        { type: "css", value: "#login-button" },
        { type: "css", value: "input.submit-button.btn_action" },
        { type: "css", value: "input[name=\"login-button\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_btn_Submit"] = {
      strategies: [
        { type: "data-test", value: "login-button" },
        { type: "id", value: "login-button" },
        { type: "name", value: "login-button" },
        { type: "xpath", value: "//*[@id=\"login_button_container\"]/div[1]/form[1]/input[1]", anchor: "login_button_container" },
        { type: "xpath", value: "//*[@id=\"root\"]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]", anchor: "root" },
        { type: "css", value: "#login-button" },
        { type: "css", value: "input.submit-button.btn_action" },
        { type: "css", value: "input[name=\"login-button\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/form[1]/input[1]" },
      ],
      component: "none",
    };
  }
}
