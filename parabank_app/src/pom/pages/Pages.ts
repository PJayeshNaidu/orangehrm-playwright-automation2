import { Page } from '@playwright/test';
import { ParabankPage } from './ParabankPage';

export class Pages {
  constructor(private page: Page) {}

  keys(): string[] {
    return [
      "ParabankPage",
    ];
  }

  get(name: string) {
    switch(name) {
      case "ParabankPage": return new ParabankPage(this.page);
      default: throw new Error("Unknown page: " + name);
    }
  }
}
