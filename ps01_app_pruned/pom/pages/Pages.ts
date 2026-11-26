import { Page } from '@playwright/test';
import { HomePage } from './HomePage';
import { ProviderEnrollmentPage } from './ProviderEnrollmentPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "HomePage",
      "ProviderEnrollmentPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "HomePage": return new HomePage(this.page);
      case "ProviderEnrollmentPage": return new ProviderEnrollmentPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
