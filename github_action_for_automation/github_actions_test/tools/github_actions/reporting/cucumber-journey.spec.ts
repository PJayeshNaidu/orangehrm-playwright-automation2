// Reusable reporting adapter. The business scenarios remain in the selected Cucumber bundle.
import { test } from '@playwright/test';
import { execFile } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import * as fs from 'node:fs/promises';
import * as path from 'node:path';

const tools = path.resolve(__dirname, '..');
type CommandResult = { code: number; stdout: string; stderr: string; error?: string };

function python(args: string[], timeout = 30_000): Promise<CommandResult> {
  return new Promise(resolve => {
    execFile(process.env.RJ_PYTHON || 'python', args, {
      cwd: tools,
      env: process.env,
      encoding: 'utf8',
      timeout,
      maxBuffer: 16 * 1024 * 1024,
      windowsHide: true,
    }, (error, stdout, stderr) => {
      resolve({
        code: error ? (typeof error.code === 'number' ? error.code : 1) : 0,
        stdout,
        stderr,
        error: error?.message,
      });
    });
  });
}

const selection = process.env.RJ_BUNDLE || '(bundle not selected)';

test(`Cucumber bundle: ${selection.replace(/\\/g, '/')}`, async ({}, testInfo) => {
  const browser = testInfo.project.name;
  const mode = process.env.RJ_MODE || 'headless';
  const workspace = path.resolve(process.env.RJ_WORKSPACE || process.cwd());
  const logs: string[] = [];
  let reports: string | undefined;
  let runArgs: string[] = [];

  async function command(args: string[], timeout?: number) {
    const result = await python(args, timeout);
    logs.push(result.stdout, result.stderr, result.error || '');
    if (result.stdout) process.stdout.write(result.stdout);
    if (result.stderr) process.stderr.write(result.stderr);
    if (result.code !== 0) {
      throw new Error(`Recorded-journey command failed (exit ${result.code}). ${result.error || ''}\n${result.stderr}`);
    }
    return result.stdout;
  }

  testInfo.annotations.push({
    type: 'report scope',
    description: 'Cucumber bundle execution. Open the attached Cucumber report for individual scenarios and steps.',
  });

  try {
    await test.step('Check selected bundle and preserve execution copy', async () => {
      if (!process.env.RJ_BUNDLE?.trim()) throw new Error('Set RJ_BUNDLE to your existing reviewed Cucumber bundle path.');
      if (!['headless', 'headed'].includes(mode)) throw new Error('RJ_MODE must be headless or headed.');
      const identity = `${process.env.GITHUB_RUN_ID || randomUUID()}-${process.env.GITHUB_RUN_ATTEMPT || '1'}-${browser}-${mode}`;
      const output = await command([
        path.join(tools, 'ci_checks.py'), 'prepare', '--root', workspace,
        '--bundle', process.env.RJ_BUNDLE, '--attempt-id', identity,
      ]);
      const prepared = JSON.parse(output);
      reports = prepared.reports;
      runArgs = [
        path.join(tools, 'recorded_journey_pipeline.py'), 'run',
        '--out', prepared.bundle, '--browser', browser, '--qe-home', tools,
      ];
      if (mode === 'headless') runArgs.push('--headless');
    });
    await test.step('Execute existing Cucumber pipeline once', () => command(runArgs, 330_000));
    await test.step('Verify Cucumber results and actual browser', async () => {
      await command([
        path.join(tools, 'ci_checks.py'), 'reports', '--path', reports!,
        '--browser', browser, '--mode', mode,
      ]);
    });
  } finally {
    await testInfo.attach('pipeline-console.log', { body: logs.join('\n'), contentType: 'text/plain' });
    if (reports) {
      const attachments: [string, string][] = [
        ['cucumber.html', 'text/html'], ['cucumber.json', 'application/json'],
        ['runtime.json', 'application/json'], ['launch.json', 'application/json'],
        ['evidence.json', 'application/json'],
      ];
      for (const [name, contentType] of attachments) {
        const file = path.join(reports, name);
        if (await fs.stat(file).then(item => item.isFile(), () => false)) {
          await testInfo.attach(name, { path: file, contentType });
        }
      }
      const screenshots = path.join(reports, 'screenshots');
      for (const file of await fs.readdir(screenshots, { withFileTypes: true }).catch(() => [])) {
        if (file.isFile() && file.name.toLowerCase().endsWith('.png')) {
          await testInfo.attach(file.name, { path: path.join(screenshots, file.name), contentType: 'image/png' });
        }
      }
    }
  }
});
