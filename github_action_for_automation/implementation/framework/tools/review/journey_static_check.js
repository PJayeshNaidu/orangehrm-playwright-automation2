#!/usr/bin/env node
'use strict';

// Basic scaffold checks only. This does not perform semantic or browser validation.
const fs = require('fs');
const files = process.argv.slice(2);
if (files.length !== 3) {
  process.stderr.write('Usage: node journey_static_check.js <feature> <steps.ts> <locators.json>\n');
  process.exit(1);
}
try {
  const [featurePath, stepsPath, locatorsPath] = files;
  for (const file of files) {
    if (!fs.statSync(file).isFile()) throw new Error('Expected a file: ' + file);
  }
  const feature = fs.readFileSync(featurePath, 'utf8');
  const steps = fs.readFileSync(stepsPath, 'utf8');
  const locators = JSON.parse(fs.readFileSync(locatorsPath, 'utf8'));
  if (!/^\s*Feature:/m.test(feature)) throw new Error('Feature heading is missing');
  if (!/^\s*Scenario(?: Outline)?:/m.test(feature)) throw new Error('Scenario heading is missing');
  if (!/^\s*Given /m.test(feature) || !/^\s*(Then|And) /m.test(feature)) throw new Error('Expected journey steps are missing');
  if (!steps.includes('Given(') || !steps.includes('Then(')) throw new Error('Expected step definitions are missing');
  if (!locators || typeof locators.start_url !== 'string' || !locators.controls || typeof locators.controls !== 'object') {
    throw new Error('Expected start_url and controls in locators');
  }
  process.stdout.write('Basic structure passed. Bindings, business coverage, TypeScript and browser behavior are not verified.\n');
} catch (error) {
  process.stderr.write('Structure check failed: ' + error.message + '\n');
  process.exitCode = 1;
}

