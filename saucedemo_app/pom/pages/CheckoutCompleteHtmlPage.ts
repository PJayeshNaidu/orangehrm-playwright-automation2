import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class CheckoutCompleteHtmlPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["Open Menu"] = {
      strategies: [
        { type: "id", value: "react-burger-menu-btn" },
        { type: "role", value: "Open Menu", role: "button" },
        { type: "label", value: "Open Menu" },
        { type: "exact-text", value: "Open Menu" },
        { type: "text", value: "Open Menu" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[1]/div[1]/button[1]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[1]/div[1]/button[1]", anchor: "header_container" },
        { type: "css", value: "#react-burger-menu-btn" },
        { type: "css", value: "button#react-burger-menu-btn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Logout"] = {
      strategies: [
        { type: "data-test", value: "logout-sidebar-link" },
        { type: "id", value: "logout_sidebar_link" },
        { type: "role", value: "Logout", role: "button" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[2]/div[1]/nav[1]/a[4]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[4]", anchor: "header_container" },
        { type: "css", value: "#logout_sidebar_link" },
        { type: "css", value: "a.bm-item.menu-item" },
        { type: "css", value: "a#logout_sidebar_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[4]" },
      ],
      component: "none",
    };

    this.fieldStrategies["About"] = {
      strategies: [
        { type: "data-test", value: "about-sidebar-link" },
        { type: "id", value: "about_sidebar_link" },
        { type: "role", value: "About", role: "link" },
        { type: "label", value: "About" },
        { type: "exact-text", value: "About" },
        { type: "text", value: "About" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[2]/div[1]/nav[1]/a[3]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[3]", anchor: "header_container" },
        { type: "css", value: "#about_sidebar_link" },
        { type: "css", value: "a.bm-item.menu-item" },
        { type: "css", value: "a#about_sidebar_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[3]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutCompleteHtmlPage_btn_OpenMenu"] = {
      strategies: [
        { type: "id", value: "react-burger-menu-btn" },
        { type: "role", value: "Open Menu", role: "button" },
        { type: "label", value: "Open Menu" },
        { type: "exact-text", value: "Open Menu" },
        { type: "text", value: "Open Menu" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[1]/div[1]/button[1]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[1]/div[1]/button[1]", anchor: "header_container" },
        { type: "css", value: "#react-burger-menu-btn" },
        { type: "css", value: "button#react-burger-menu-btn" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[1]/div[1]/button[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutCompleteHtmlPage_lnk_Logout"] = {
      strategies: [
        { type: "data-test", value: "logout-sidebar-link" },
        { type: "id", value: "logout_sidebar_link" },
        { type: "role", value: "Logout", role: "button" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[2]/div[1]/nav[1]/a[4]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[4]", anchor: "header_container" },
        { type: "css", value: "#logout_sidebar_link" },
        { type: "css", value: "a.bm-item.menu-item" },
        { type: "css", value: "a#logout_sidebar_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[4]" },
      ],
      component: "none",
    };

    this.fieldStrategies["CheckoutCompleteHtmlPage_lnk_About"] = {
      strategies: [
        { type: "data-test", value: "about-sidebar-link" },
        { type: "id", value: "about_sidebar_link" },
        { type: "role", value: "About", role: "link" },
        { type: "label", value: "About" },
        { type: "exact-text", value: "About" },
        { type: "text", value: "About" },
        { type: "xpath", value: "//*[@id=\"menu_button_container\"]/div[1]/div[2]/div[1]/nav[1]/a[3]", anchor: "menu_button_container" },
        { type: "xpath", value: "//*[@id=\"header_container\"]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[3]", anchor: "header_container" },
        { type: "css", value: "#about_sidebar_link" },
        { type: "css", value: "a.bm-item.menu-item" },
        { type: "css", value: "a#about_sidebar_link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[1]/div[1]/div[2]/div[1]/nav[1]/a[3]" },
      ],
      component: "none",
    };
  }
}
