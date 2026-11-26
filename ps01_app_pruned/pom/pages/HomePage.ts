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

    this.fieldStrategies["Main Menu"] = {
      strategies: [
        { type: "role", value: "Main Menu", role: "button" },
        { type: "aria-label", value: "Main Menu" },
        { type: "label", value: "Main Menu" },
        { type: "xpath", value: "//*[@id=\"pageBannerMenu\"]/nav[1]/div[1]/i[1]", anchor: "pageBannerMenu" },
        { type: "xpath", value: "//*[@id=\"pageBanner\"]/div[4]/div[2]/nav[1]/div[1]/i[1]", anchor: "pageBanner" },
        { type: "css", value: "i.fa-solid.fa-bars.clickable" },
        { type: "css", value: "div#pageBannerMenu > nav > div.hamburger > i.fa-solid.fa-bars" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[1]/header[1]/div[4]/div[2]/nav[1]/div[1]/i[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Provider Enrollment"] = {
      strategies: [
        { type: "id", value: "mainMenu_mn_active" },
        { type: "role", value: "Provider Enrollment", role: "menuitem" },
        { type: "label", value: "Provider Enrollment" },
        { type: "exact-text", value: "Provider Enrollment" },
        { type: "text", value: "Provider Enrollment" },
        { type: "aria-haspopup", value: "true" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-controls", value: "408b26de-6de1-427d-ac6b-e33d00107f52" },
        { type: "data-groupparent", value: "1794486773560", unstable: true },
        { type: "xpath", value: "//*[@id=\"mainMenu\"]/li[1]", anchor: "mainMenu" },
        { type: "xpath", value: "//*[@id=\"mainMenuItemContainer\"]/div[1]/ul[1]/li[1]", anchor: "mainMenuItemContainer" },
        { type: "css", value: "li.k-item.k-menu-item.k-first" },
        { type: "css", value: "ul#mainMenu > li.k-item.k-menu-item:nth-of-type(1)" },
        { type: "css", value: "#mainMenu_mn_active" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[2]/div[3]/div[1]/ul[1]/li[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_hov_ProviderEnrollment"] = {
      strategies: [
        { type: "css", value: "ul#mainMenu > li.k-item.k-menu-item:nth-of-type(1)" },
      ],
      component: "none",
    };

    this.fieldStrategies["New Enrollment"] = {
      strategies: [
        { type: "role", value: "New Enrollment", role: "menuitem" },
        { type: "label", value: "New Enrollment" },
        { type: "exact-text", value: "New Enrollment" },
        { type: "text", value: "New Enrollment" },
        { type: "xpath", value: "//*[@id=\"408b26de-6de1-427d-ac6b-e33d00107f52\"]/li[1]", anchor: "408b26de-6de1-427d-ac6b-e33d00107f52" },
        { type: "xpath", value: "//*[@id=\"mainMenuItemContainer\"]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]", anchor: "mainMenuItemContainer" },
        { type: "css", value: "li.k-item.k-menu-item.k-first" },
        { type: "css", value: "ul#408b26de-6de1-427d-ac6b-e33d00107f52 > li.k-item.k-menu-item:nth-of-type(1)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_lnk_ProviderenrollmentEnrollmentcreate"] = {
      strategies: [
        { type: "css", value: "a[href='/ProviderEnrollment/EnrollmentCreate']" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_btn_MainMenu"] = {
      strategies: [
        { type: "role", value: "Main Menu", role: "button" },
        { type: "aria-label", value: "Main Menu" },
        { type: "label", value: "Main Menu" },
        { type: "xpath", value: "//*[@id=\"pageBannerMenu\"]/nav[1]/div[1]/i[1]", anchor: "pageBannerMenu" },
        { type: "xpath", value: "//*[@id=\"pageBanner\"]/div[4]/div[2]/nav[1]/div[1]/i[1]", anchor: "pageBanner" },
        { type: "css", value: "i.fa-solid.fa-bars.clickable" },
        { type: "css", value: "div#pageBannerMenu > nav > div.hamburger > i.fa-solid.fa-bars" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[1]/header[1]/div[4]/div[2]/nav[1]/div[1]/i[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_mnu_ProviderEnrollment"] = {
      strategies: [
        { type: "id", value: "mainMenu_mn_active" },
        { type: "role", value: "Provider Enrollment", role: "menuitem" },
        { type: "label", value: "Provider Enrollment" },
        { type: "exact-text", value: "Provider Enrollment" },
        { type: "text", value: "Provider Enrollment" },
        { type: "aria-haspopup", value: "true" },
        { type: "aria-expanded", value: "false" },
        { type: "aria-controls", value: "408b26de-6de1-427d-ac6b-e33d00107f52" },
        { type: "data-groupparent", value: "1794486773560", unstable: true },
        { type: "xpath", value: "//*[@id=\"mainMenu\"]/li[1]", anchor: "mainMenu" },
        { type: "xpath", value: "//*[@id=\"mainMenuItemContainer\"]/div[1]/ul[1]/li[1]", anchor: "mainMenuItemContainer" },
        { type: "css", value: "li.k-item.k-menu-item.k-first" },
        { type: "css", value: "ul#mainMenu > li.k-item.k-menu-item:nth-of-type(1)" },
        { type: "css", value: "#mainMenu_mn_active" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[2]/div[3]/div[1]/ul[1]/li[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["HomePage_mnu_NewEnrollment"] = {
      strategies: [
        { type: "role", value: "New Enrollment", role: "menuitem" },
        { type: "label", value: "New Enrollment" },
        { type: "exact-text", value: "New Enrollment" },
        { type: "text", value: "New Enrollment" },
        { type: "xpath", value: "//*[@id=\"408b26de-6de1-427d-ac6b-e33d00107f52\"]/li[1]", anchor: "408b26de-6de1-427d-ac6b-e33d00107f52" },
        { type: "xpath", value: "//*[@id=\"mainMenuItemContainer\"]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]", anchor: "mainMenuItemContainer" },
        { type: "css", value: "li.k-item.k-menu-item.k-first" },
        { type: "css", value: "ul#408b26de-6de1-427d-ac6b-e33d00107f52 > li.k-item.k-menu-item:nth-of-type(1)" },
        { type: "xpath-absolute", value: "/html/body[1]/div[2]/div[2]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/ul[1]/li[1]" },
      ],
      component: "none",
    };
  }
}
