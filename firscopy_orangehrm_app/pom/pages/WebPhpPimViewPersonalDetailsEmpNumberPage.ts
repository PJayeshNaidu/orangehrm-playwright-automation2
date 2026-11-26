import { BasePage } from './BasePage';
import { Page } from '@playwright/test';

export class WebPhpPimViewPersonalDetailsEmpNumberPage extends BasePage {
  constructor(page: Page) {
    super(page);

    this.fieldStrategies["WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto"] = {
      strategies: [
        { type: "css", value: "WebPhpPimViewPersonalDetailsEmpNumberPage_ctrl_auto" },
      ],
      component: "none",
    };

    this.fieldStrategies["Dashboard"] = {
      strategies: [
        { type: "role", value: "Dashboard", role: "link" },
        { type: "label", value: "Dashboard" },
        { type: "exact-text", value: "Dashboard" },
        { type: "text", value: "Dashboard" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[8]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(8) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[8]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["Employee List"] = {
      strategies: [
        { type: "role", value: "Employee List", role: "link" },
        { type: "label", value: "Employee List" },
        { type: "exact-text", value: "Employee List" },
        { type: "text", value: "Employee List" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[2]/nav[1]/ul[1]/li[2]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-topbar-body-nav-tab-item" },
        { type: "css", value: "header.oxd-topbar > div.oxd-topbar-body:nth-of-type(2) > nav.oxd-topbar-body-nav > ul > li.oxd-topbar-body-nav-tab.--visited:nth-of-type(2) > a.oxd-topbar-body-nav-tab-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[2]/nav[1]/ul[1]/li[2]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_WebIndexPhpPimViewemployeelist"] = {
      strategies: [
        { type: "css", value: "a[href='/web/index.php/pim/viewEmployeeList']" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_Dashboard"] = {
      strategies: [
        { type: "role", value: "Dashboard", role: "link" },
        { type: "label", value: "Dashboard" },
        { type: "exact-text", value: "Dashboard" },
        { type: "text", value: "Dashboard" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[8]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-main-menu-item" },
        { type: "css", value: "aside.oxd-sidepanel > nav.oxd-navbar-nav > div.oxd-sidepanel-body:nth-of-type(2) > ul.oxd-main-menu > li.oxd-main-menu-item-wrapper:nth-of-type(8) > a.oxd-main-menu-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/aside[1]/nav[1]/div[2]/ul[1]/li[8]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpPimViewPersonalDetailsEmpNumberPage_lnk_EmployeeList"] = {
      strategies: [
        { type: "role", value: "Employee List", role: "link" },
        { type: "label", value: "Employee List" },
        { type: "exact-text", value: "Employee List" },
        { type: "text", value: "Employee List" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[2]/nav[1]/ul[1]/li[2]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-topbar-body-nav-tab-item" },
        { type: "css", value: "header.oxd-topbar > div.oxd-topbar-body:nth-of-type(2) > nav.oxd-topbar-body-nav > ul > li.oxd-topbar-body-nav-tab.--visited:nth-of-type(2) > a.oxd-topbar-body-nav-tab-item" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[2]/nav[1]/ul[1]/li[2]/a[1]" },
      ],
      component: "none",
    };
  }
}
