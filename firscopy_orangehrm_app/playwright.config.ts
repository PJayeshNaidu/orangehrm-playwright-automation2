import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './src/specs',
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: 1,

  reporter: [
    ['html', { outputFolder: 'playwright-report' }],
    ['list'],
    ['json', { outputFile: 'test-results.json' }]
  ],

  use: {
    baseURL: process.env.BASE_URL || "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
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
