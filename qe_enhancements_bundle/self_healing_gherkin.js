// Parse with the same Gherkin implementation used by cucumber-js.
const fs = require('fs');
const { generateMessages } = require('@cucumber/gherkin');
const { SourceMediaType, IdGenerator } = require('@cucumber/messages');
const source = fs.readFileSync(process.argv[2], 'utf8');
const envelopes = generateMessages(source, process.argv[2], SourceMediaType.TEXT_X_CUCUMBER_GHERKIN_PLAIN,
  { includeSource: false, includeGherkinDocument: true, includePickles: false, newId: IdGenerator.incrementing() });
const errors = envelopes.filter(e => e.parseError).map(e => e.parseError.message);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
const doc = envelopes.find(e => e.gherkinDocument)?.gherkinDocument;
if (!doc || !doc.feature) { console.error('No feature found'); process.exit(1); }
const scenarios = [];
function visit(children) {
  for (const child of children || []) {
    if (child.scenario) scenarios.push({ line: child.scenario.location.line, name: child.scenario.name });
    if (child.rule) visit(child.rule.children);
  }
}
visit(doc.feature.children);
process.stdout.write(JSON.stringify(scenarios));
