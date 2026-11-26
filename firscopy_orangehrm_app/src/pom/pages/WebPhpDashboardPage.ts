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

    this.fieldStrategies["Logout"] = {
      strategies: [
        { type: "role", value: "Logout", role: "menuitem" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-userdropdown-link" },
        { type: "css", value: "div.oxd-topbar-header-userarea:nth-of-type(3) > ul > li.--active.oxd-userdropdown > ul.oxd-dropdown-menu > li:nth-of-type(4) > a.oxd-userdropdown-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]" },
      ],
      component: "none",
    };

    this.fieldStrategies["WebPhpDashboardPage_mnu_Logout"] = {
      strategies: [
        { type: "role", value: "Logout", role: "menuitem" },
        { type: "label", value: "Logout" },
        { type: "exact-text", value: "Logout" },
        { type: "text", value: "Logout" },
        { type: "xpath", value: "//*[@id=\"app\"]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]", anchor: "app" },
        { type: "css", value: "a.oxd-userdropdown-link" },
        { type: "css", value: "div.oxd-topbar-header-userarea:nth-of-type(3) > ul > li.--active.oxd-userdropdown > ul.oxd-dropdown-menu > li:nth-of-type(4) > a.oxd-userdropdown-link" },
        { type: "xpath-absolute", value: "/html/body[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[3]/ul[1]/li[1]/ul[1]/li[4]/a[1]" },
      ],
      component: "none",
    };
  }

  override async performAction(action: string, fieldKey: string, components: any, ...extraArgs: any[]): Promise<any> {
    if ((fieldKey === "Logout" || fieldKey === "WebPhpDashboardPage_mnu_Logout") && action === "click") {
      const userDropdown = this.page.locator('.oxd-userdropdown-tab, .oxd-userdropdown');
      if (await userDropdown.isVisible().catch(() => false)) {
        await userDropdown.click().catch(() => {});
        await this.page.waitForTimeout(500);
      }
    }
    return super.performAction(action, fieldKey, components, ...extraArgs);
  }
}
