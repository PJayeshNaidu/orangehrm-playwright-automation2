import { defineConfig } from '@playwright/test';
import * as path from 'node:path';

const output = path.resolve(process.env.RJ_PLAYWRIGHT_OUTPUT || __dirname);

export default defineConfig({
  testDir: path.join(__dirname, 'reporting'),
  testMatch: 'cucumber-journey.spec.ts',
  fullyParallel: false,
  workers: 1,
  retries: 0,
  timeout: 360_000,
  forbidOnly: Boolean(process.env.CI),
  outputDir: path.join(output, 'test-results'),
  projects: [{ name: 'firefox' }, { name: 'chromium' }],
  reporter: [
    ['line'],
    ['blob', { outputDir: path.join(output, 'blob-report'), fileName: process.env.RJ_BLOB_NAME }],
    ['html', { outputFolder: path.join(output, 'playwright-report'), open: 'never' }],
  ],
  metadata: {
    reportScope: 'One Playwright result per Cucumber bundle/browser execution; Cucumber reports contain scenario and step details.',
  },
});
