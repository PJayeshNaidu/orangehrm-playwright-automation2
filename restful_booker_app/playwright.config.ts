import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './src/specs',
  timeout: 90000,
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: 1,
  outputDir: './test-results',

  reporter: 'line',

  use: {
    baseURL: process.env.BASE_URL || "https://automationintesting.online",
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    viewport: { width: 1280, height: 720 },
    headless: false
  },

  projects: [
    { name: 'firefox', use: { ...devices['Desktop Firefox'] }},
    { name: 'chrome', use: { ...devices['Desktop Chrome'], channel: 'chrome' }},
    { name: 'msedge', use: { ...devices['Desktop Chrome'], channel: 'msedge' }},
    { name: 'webkit', use: { ...devices['Desktop Safari'] }},
  ]
});
