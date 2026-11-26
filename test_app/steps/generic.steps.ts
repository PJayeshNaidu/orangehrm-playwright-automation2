import { createBdd } from 'playwright-bdd';
import { test } from './fixtures';
import { Page } from 'playwright';
import { TestWorld } from './support/world';

const { When, Given } = createBdd(test);

// Helper to robustly resolve a page instance by name
const getPage = (pages: any, pageName: string) => {
  const resolved = pages[pageName] || pages[pageName.replace(/Page$/, '')] || pages[pageName + 'Page'];
  if (!resolved) {
    throw new Error(`❌ Page not found in pages registry: "${pageName}". Available pages: ${Object.keys(pages).join(', ')}`);
  }
  return resolved;
};

Given(
  "I am on {string} page",
  async ({ page }, pageName: string) => {
    await page.goto('/');
  }
);

Given(
  "I am on {string}",
  async ({ page }, pageName: string) => {
    await page.goto('/');
  }
);


// ── Click ───────────────────────────────────────────────────────────────────
When(
  'I click {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('click', fieldKey, components);
  }
);

When(
  'I click {string} on {string}',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('click', fieldKey, components);
  }
);

When(
  'I click button {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('click', fieldKey, components);
  }
);

When(
  'I click button {string} on {string}',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('click', fieldKey, components);
  }
);

// ── Type/Fill ───────────────────────────────────────────────────────────────
When(
  'I fill {string} into {string} on {string}',
  async ({ pages, components }, value: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

When(
  'I fill {string} into {string} on {string} page',
  async ({ pages, components }, value: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

When(
  'I type {string} into input {string} on {string} page',
  async ({ pages, components }, value: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

When(
  'I type {string} into input {string} on {string}',
  async ({ pages, components }, value: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

When(
  'I fill {string} with {string} on {string} page',
  async ({ pages, components }, fieldKey: string, value: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

When(
  'I fill {string} with {string} on {string}',
  async ({ pages, components }, fieldKey: string, value: string, pageName: string) => {
    await getPage(pages, pageName).performAction('fill', fieldKey, components, value);
  }
);

// ── Check/Uncheck ───────────────────────────────────────────────────────────
When(
  'I check {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('check', fieldKey, components);
  }
);

When(
  'I check {string} on {string}',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('check', fieldKey, components);
  }
);

When(
  'I uncheck {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('uncheck', fieldKey, components);
  }
);

When(
  'I uncheck {string} on {string}',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('uncheck', fieldKey, components);
  }
);

// ── Select Option ───────────────────────────────────────────────────────────
When(
  'I select {string} in {string} on {string} page',
  async ({ pages, components }, optionValue: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('selectOption', fieldKey, components, optionValue);
  }
);

When(
  'I select {string} in {string} on {string}',
  async ({ pages, components }, optionValue: string, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('selectOption', fieldKey, components, optionValue);
  }
);

// ── Hover ───────────────────────────────────────────────────────────────────
When(
  'I hover over {string} on {string} page',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('hover', fieldKey, components);
  }
);

When(
  'I hover over {string} on {string}',
  async ({ pages, components }, fieldKey: string, pageName: string) => {
    await getPage(pages, pageName).performAction('hover', fieldKey, components);
  }
);







