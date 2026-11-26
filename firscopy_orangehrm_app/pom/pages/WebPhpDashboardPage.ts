import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class WebPhpDashboardPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["WebPhpDashboardPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "WebPhpDashboardPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpDashboardPage_mnu_Logout"] = {
      strategies: [
        { type: "css", value: "getByRole('menuitem', { name: 'Logout' })" },
      ],
      component: "none",
    };

    this.fieldStrategies["Rechercher"] = {
      strategies: [
        { type: "role", value: "Rechercher", role: "textbox" },
        { type: "label", value: "Rechercher" },
        { type: "placeholder", value: "Rechercher" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/div[1]/div[1]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > div.oxd-main-menu.--fixed > div.oxd-main-menu-search > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Mes Infos"] = {
      strategies: [
        { type: "role", value: "Mes Infos", role: "link" },
        { type: "label", value: "Mes Infos" },
        { type: "exact-text", value: "Mes Infos" },
        { type: "text", value: "Mes Infos" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[6]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(6) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[6]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["PIM"] = {
      strategies: [
        { type: "role", value: "PIM", role: "link" },
        { type: "label", value: "PIM" },
        { type: "exact-text", value: "PIM" },
        { type: "text", value: "PIM" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[2]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(2) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[2]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpDashboardPage_txt_Rechercher"] = {
      strategies: [
        { type: "role", value: "Rechercher", role: "textbox" },
        { type: "label", value: "Rechercher" },
        { type: "placeholder", value: "Rechercher" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/div[1]/div[1]/input[1]", anchor: "app" },
        { type: "css", value: "input.oxd-input.oxd-input--focus" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > div.oxd-main-menu.--fixed > div.oxd-main-menu-search > input.oxd-input.oxd-input--focus" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/div[1]/div[1]/input[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpDashboardPage_lnk_MesInfos"] = {
      strategies: [
        { type: "role", value: "Mes Infos", role: "link" },
        { type: "label", value: "Mes Infos" },
        { type: "exact-text", value: "Mes Infos" },
        { type: "text", value: "Mes Infos" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[6]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(6) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[6]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpDashboardPage_lnk_Pim"] = {
      strategies: [
        { type: "role", value: "PIM", role: "link" },
        { type: "label", value: "PIM" },
        { type: "exact-text", value: "PIM" },
        { type: "text", value: "PIM" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[2]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(2) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[2]/a[1]" },
      ],
      component: "none",
    };
  }
}
