import { Page } from '@playwright/test';
import { DashboardPage } from './DashboardPage';
import { LoanApplicationPage } from './LoanApplicationPage';
import { LoginPage } from './LoginPage';
import { StaffDashboardPage } from './StaffDashboardPage';

export class Pages {
  constructor(private page: Page) {}

  get(name: string) {
    switch(name) {
      case "DashboardPage": return new DashboardPage(this.page);
      case "LoanApplicationPage": return new LoanApplicationPage(this.page);
      case "LoginPage": return new LoginPage(this.page);
      case "StaffDashboardPage": return new StaffDashboardPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
