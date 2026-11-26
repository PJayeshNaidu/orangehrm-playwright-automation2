import { Page } from '@playwright/test';
import { WebPhpDashboardPage } from './WebPhpDashboardPage';
import { WebPhpLoginPage } from './WebPhpLoginPage';
import { WebPhpPimAddEmployeePage } from './WebPhpPimAddEmployeePage';
import { WebPhpPimViewEmployeeListPage } from './WebPhpPimViewEmployeeListPage';
import { WebPhpPimViewPersonalDetailsEmpNumberPage } from './WebPhpPimViewPersonalDetailsEmpNumberPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "WebPhpDashboardPage",
      "WebPhpLoginPage",
      "WebPhpPimAddEmployeePage",
      "WebPhpPimViewEmployeeListPage",
      "WebPhpPimViewPersonalDetailsEmpNumberPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "WebPhpDashboardPage": return new WebPhpDashboardPage(this.page);
      case "WebPhpLoginPage": return new WebPhpLoginPage(this.page);
      case "WebPhpPimAddEmployeePage": return new WebPhpPimAddEmployeePage(this.page);
      case "WebPhpPimViewEmployeeListPage": return new WebPhpPimViewEmployeeListPage(this.page);
      case "WebPhpPimViewPersonalDetailsEmpNumberPage": return new WebPhpPimViewPersonalDetailsEmpNumberPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
