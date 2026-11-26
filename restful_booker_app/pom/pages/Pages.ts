import { Page } from '@playwright/test';
import { AdminPage } from './AdminPage';
import { AdminRoomsPage } from './AdminRoomsPage';
import { HomePage } from './HomePage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "AdminPage",
      "AdminRoomsPage",
      "HomePage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "AdminPage": return new AdminPage(this.page);
      case "AdminRoomsPage": return new AdminRoomsPage(this.page);
      case "HomePage": return new HomePage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
