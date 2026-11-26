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
        { type: "id", value: "username_id" },
        { type: "role", value: "Username", role: "textbox" },
        { type: "label", value: "Username" },
        { type: "name", value: "Username" },
        { type: "title", value: "Username" },
        { type: "placeholder", value: "Username" },
        { type: "css", value: "#username_id" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input[name=\"Username\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/form[1]/div[1]/div[3]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Password"] = {
      strategies: [
        { type: "id", value: "password" },
        { type: "role", value: "Password", role: "textbox" },
        { type: "label", value: "Password" },
        { type: "name", value: "password" },
        { type: "title", value: "Password" },
        { type: "placeholder", value: "Password" },
        { type: "css", value: "#password" },
        { type: "css", value: "input.form-control" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/form[1]/div[1]/div[4]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Sign in"] = {
      strategies: [
        { type: "id", value: "login" },
        { type: "role", value: "Sign in", role: "button" },
        { type: "label", value: "Sign in" },
        { type: "exact-text", value: "Sign in" },
        { type: "text", value: "Sign in" },
        { type: "css", value: "#login" },
        { type: "css", value: "button.btn.pull-right" },
        { type: "css", value: "button#login" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/form[1]/div[1]/div[5]/div[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_lnk_Patient"] = {
      strategies: [
        { type: "css", value: "a[href='#/Patient']" },
      ],
      component: "none",
    };
  }
}
