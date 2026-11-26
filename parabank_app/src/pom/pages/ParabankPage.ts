import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class ParabankPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["ParabankPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "ParabankPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["username"] = {
      strategies: [
        { type: "name", value: "username" },
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[1]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[1]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.input" },
        { type: "css", value: "input[name=\"username\"]" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(1) > input.input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["password"] = {
      strategies: [
        { type: "name", value: "password" },
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[2]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[2]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.input" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(2) > input.input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Log In"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[3]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[3]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.button" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(3) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["//*[@id=\"transferForm\"]/div[2]/input[1]"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"transferForm\"]/div[2]/input[1]", anchor: "transferForm" },
        { type: "xpath", value: "//*[@id=\"showForm\"]/form[1]/div[2]/input[1]", anchor: "showForm" },
        { type: "css", value: "input.button" },
        { type: "css", value: "form#transferForm > div:nth-of-type(2) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[2]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Transfer Funds"] = {
      strategies: [
        { type: "role", value: "Transfer Funds", role: "link" },
        { type: "label", value: "Transfer Funds" },
        { type: "exact-text", value: "Transfer Funds" },
        { type: "text", value: "Transfer Funds" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/ul[1]/li[3]/a[1]", anchor: "leftPanel" },
        { type: "xpath", value: "//*[@id=\"bodyPanel\"]/div[1]/ul[1]/li[3]/a[1]", anchor: "bodyPanel" },
        { type: "css", value: "div#leftPanel > ul > li:nth-of-type(3) > a" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/ul[1]/li[3]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["input"] = {
      strategies: [
        { type: "id", value: "amount" },
        { type: "name", value: "input" },
        { type: "xpath", value: "//*[@id=\"transferForm\"]/p[1]/input[1]", anchor: "transferForm" },
        { type: "xpath", value: "//*[@id=\"showForm\"]/form[1]/p[1]/input[1]", anchor: "showForm" },
        { type: "css", value: "#amount" },
        { type: "css", value: "input[name=\"input\"]" },
        { type: "css", value: "input#amount" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[2]/div[1]/div[1]/form[1]/p[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_btn_Transfer"] = {
      strategies: [
        { type: "role", value: "Transfer", role: "button" },
        { type: "css", value: 'input[value="Transfer"]' },
        { type: "xpath", value: "//*[@id=\"transferForm\"]/div[2]/input[1]" },
        { type: "css", value: "form#transferForm input.button" },
        { type: "css", value: "input.button" },
      ],
      component: "none",
    };

    this.fieldStrategies["Log Out"] = {
      strategies: [
        { type: "role", value: "Log Out", role: "link" },
        { type: "label", value: "Log Out" },
        { type: "exact-text", value: "Log Out" },
        { type: "text", value: "Log Out" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/ul[1]/li[8]/a[1]", anchor: "leftPanel" },
        { type: "xpath", value: "//*[@id=\"bodyPanel\"]/div[1]/ul[1]/li[8]/a[1]", anchor: "bodyPanel" },
        { type: "css", value: "div#leftPanel > ul > li:nth-of-type(8) > a" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/ul[1]/li[8]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["//*[@id=\"loginPanel\"]/form[1]/div[3]/input[1]"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[3]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[3]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.button" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(3) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_txt_Username"] = {
      strategies: [
        { type: "name", value: "username" },
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[1]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[1]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.input" },
        { type: "css", value: "input[name=\"username\"]" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(1) > input.input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_txt_Password"] = {
      strategies: [
        { type: "name", value: "password" },
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[2]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[2]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.input" },
        { type: "css", value: "input[name=\"password\"]" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(2) > input.input" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_btn_LogIn"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[3]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[3]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.button" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(3) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_btn_Submit"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"transferForm\"]/div[2]/input[1]", anchor: "transferForm" },
        { type: "xpath", value: "//*[@id=\"showForm\"]/form[1]/div[2]/input[1]", anchor: "showForm" },
        { type: "css", value: "input.button" },
        { type: "css", value: "form#transferForm > div:nth-of-type(2) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[2]/div[1]/div[1]/form[1]/div[2]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_lnk_TransferFunds"] = {
      strategies: [
        { type: "role", value: "Transfer Funds", role: "link" },
        { type: "label", value: "Transfer Funds" },
        { type: "exact-text", value: "Transfer Funds" },
        { type: "text", value: "Transfer Funds" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/ul[1]/li[3]/a[1]", anchor: "leftPanel" },
        { type: "xpath", value: "//*[@id=\"bodyPanel\"]/div[1]/ul[1]/li[3]/a[1]", anchor: "bodyPanel" },
        { type: "css", value: "div#leftPanel > ul > li:nth-of-type(3) > a" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/ul[1]/li[3]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_txt_Input"] = {
      strategies: [
        { type: "id", value: "amount" },
        { type: "name", value: "input" },
        { type: "xpath", value: "//*[@id=\"transferForm\"]/p[1]/input[1]", anchor: "transferForm" },
        { type: "xpath", value: "//*[@id=\"showForm\"]/form[1]/p[1]/input[1]", anchor: "showForm" },
        { type: "css", value: "#amount" },
        { type: "css", value: "input[name=\"input\"]" },
        { type: "css", value: "input#amount" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[2]/div[1]/div[1]/form[1]/p[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ParabankPage_lnk_LogOut"] = {
      strategies: [
        { type: "role", value: "Log Out", role: "link" },
        { type: "label", value: "Log Out" },
        { type: "exact-text", value: "Log Out" },
        { type: "text", value: "Log Out" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/ul[1]/li[8]/a[1]", anchor: "leftPanel" },
        { type: "xpath", value: "//*[@id=\"bodyPanel\"]/div[1]/ul[1]/li[8]/a[1]", anchor: "bodyPanel" },
        { type: "css", value: "div#leftPanel > ul > li:nth-of-type(8) > a" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/ul[1]/li[8]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["ctrl_IdLoginPanelForm1Div3Input1"] = {
      strategies: [
        { type: "xpath", value: "//*[@id=\"loginPanel\"]/form[1]/div[3]/input[1]", anchor: "loginPanel" },
        { type: "xpath", value: "//*[@id=\"leftPanel\"]/div[1]/form[1]/div[3]/input[1]", anchor: "leftPanel" },
        { type: "css", value: "input.button" },
        { type: "css", value: "div#loginPanel > form > div.login:nth-of-type(3) > input.button" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[3]/div[1]/div[1]/form[1]/div[3]/input[1]" },
      ],
      component: "none",
    };
  }
}
