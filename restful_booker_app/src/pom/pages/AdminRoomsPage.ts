import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class AdminRoomsPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["AdminRoomsPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "#roomName, .room, table, nav, button" },
      ],
      component: "none",
    };

    this.fieldStrategies["Logout"] = {
      strategies: [
        { type: "role", value: "Logout", role: "button" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"navbarSupportedContent\"]/ul[2]/li[2]/button[1]", anchor: "navbarSupportedContent" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/nav[1]/div[1]/div[1]/ul[2]/li[2]/button[1]", anchor: "root-container" },
        { type: "css", value: "button.btn.btn-outline-danger.my-2" },
        { type: "css", value: "div#navbarSupportedContent > ul.navbar-nav.ms-auto:nth-of-type(2) > li.nav-item:nth-of-type(2) > button.btn.btn-outline-danger" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/nav[1]/div[1]/div[1]/ul[2]/li[2]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["AdminRoomsPage_btn_Logout"] = {
      strategies: [
        { type: "role", value: "Logout", role: "button" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"navbarSupportedContent\"]/ul[2]/li[2]/button[1]", anchor: "navbarSupportedContent" },
        { type: "xpath", value: "//*[@id=\"root-container\"]/div[1]/nav[1]/div[1]/div[1]/ul[2]/li[2]/button[1]", anchor: "root-container" },
        { type: "css", value: "button.btn.btn-outline-danger.my-2" },
        { type: "css", value: "div#navbarSupportedContent > ul.navbar-nav.ms-auto:nth-of-type(2) > li.nav-item:nth-of-type(2) > button.btn.btn-outline-danger" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[1]/nav[1]/div[1]/div[1]/ul[2]/li[2]/button[1]" },
      ],
      component: "none",
    };
  }
}
