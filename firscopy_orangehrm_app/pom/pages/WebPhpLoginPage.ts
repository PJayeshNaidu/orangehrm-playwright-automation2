import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class WebPhpLoginPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["WebPhpLoginPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "WebPhpLoginPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Nom d'utilisateur"] = {
      strategies: [
        { type: "role", value: "Nom d'utilisateur", role: "textbox" },
        { type: "label", value: "Nom d'utilisateur" },
        { type: "name", value: "username" },
        { type: "placeholder", value: "Nom d'utilisateur" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[1]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "input[name=\"username\"]" },
        { type: "css", value: "div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-row:nth-of-type(1) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[1]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Mot de passe"] = {
      strategies: [
        { type: "role", value: "Mot de passe", role: "textbox" },
        { type: "label", value: "Mot de passe" },
        { type: "name", value: "password" },
        { type: "placeholder", value: "Mot de passe" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[2]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "css", value: "div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-row:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[2]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Connexion"] = {
      strategies: [
        { type: "role", value: "Connexion", role: "button" },
        { type: "label", value: "Connexion" },
        { type: "exact-text", value: "Connexion" },
        { type: "text", value: "Connexion" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[3]/button[1]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--main.orangehrm-login-button" },
        { type: "css", value: "div.orangehrm-login-slot-wrapper > div.orangehrm-login-slot:nth-of-type(2) > div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-actions.orangehrm-login-action:nth-of-type(3) > button.oxd-button.oxd-button--medium" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[3]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpLoginPage_btn_Connexion"] = {
      strategies: [
        { type: "css", value: "div.orangehrm-login-slot-wrapper > div.orangehrm-login-slot:nth-of-type(2) > div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-actions.orangehrm-login-action:nth-of-type(3) > button.oxd-button.oxd-button--medium" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpLoginPage_txt_Username"] = {
      strategies: [
        { type: "role", value: "Nom d'utilisateur", role: "textbox" },
        { type: "label", value: "Nom d'utilisateur" },
        { type: "name", value: "username" },
        { type: "placeholder", value: "Nom d'utilisateur" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[1]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "input[name=\"username\"]" },
        { type: "css", value: "div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-row:nth-of-type(1) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[1]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpLoginPage_txt_Password"] = {
      strategies: [
        { type: "role", value: "Mot de passe", role: "textbox" },
        { type: "label", value: "Mot de passe" },
        { type: "name", value: "password" },
        { type: "placeholder", value: "Mot de passe" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[2]/div[1]/div[2]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "css", value: "div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-row:nth-of-type(2) > div.oxd-input-group.oxd-input-field-bottom-space > div:nth-of-type(2) > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[2]/div[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpLoginPage_btn_Login"] = {
      strategies: [
        { type: "role", value: "Connexion", role: "button" },
        { type: "label", value: "Connexion" },
        { type: "exact-text", value: "Connexion" },
        { type: "text", value: "Connexion" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[3]/button[1]", anchor: "app" },
        { type: "css", value: "button.oxd-button--medium.oxd-button--main.orangehrm-login-button" },
        { type: "css", value: "div.orangehrm-login-slot-wrapper > div.orangehrm-login-slot:nth-of-type(2) > div.orangehrm-login-form:nth-of-type(2) > form.oxd-form > div.oxd-form-actions.orangehrm-login-action:nth-of-type(3) > button.oxd-button.oxd-button--medium" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/form[1]/div[3]/button[1]" },
      ],
      component: "none",
    };
  }
}
