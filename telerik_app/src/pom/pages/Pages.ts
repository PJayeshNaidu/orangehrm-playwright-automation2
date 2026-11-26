import { Page } from '@playwright/test';
import { AspnetCoreWizardPage } from './AspnetCoreWizardPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "AspnetCoreWizardPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "AspnetCoreWizardPage": return new AspnetCoreWizardPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
