import { defineConfig, devices } from "@playwright/test";
import { defineBddConfig } from "playwright-bdd";

const testDir = defineBddConfig({
  features: [
    'test_app/features/**/*.feature'
  ],
  steps: [
    'test_app/steps/**/*.steps.ts',
    'test_app/steps/fixtures.ts',
  ],
});

export default defineConfig({
  testDir,
  use: {
    baseURL: 'https://d1h0y0gqgx7way.cloudfront.net',
    headless: false,
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'Google Chrome',
      use: {
        channel: 'chrome',
        viewport: null,
        launchOptions: {
          args: ['--start-maximized'],
        },
      },
    },
  ],
  timeout: 600_000,
})