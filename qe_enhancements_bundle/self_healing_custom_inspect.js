const fs = require('fs');
const ts = require('typescript');
const file = process.argv[2];
const target = Number(process.argv[3]);
const text = fs.readFileSync(file, 'utf8');
const ast = ts.createSourceFile(file, text, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
if (ast.parseDiagnostics.length) process.exit(1);
const matches = ast.statements.filter(s => ts.isExpressionStatement(s) && ts.isCallExpression(s.expression) &&
  ts.isIdentifier(s.expression.expression) && ['Given', 'When', 'Then'].includes(s.expression.expression.text) &&
  ast.getLineAndCharacterOfPosition(s.getStart(ast)).line + 1 === target);
if (matches.length !== 1) { console.error('No unique custom-step registration at the reported line'); process.exit(1); }
const s = matches[0];
process.stdout.write(JSON.stringify({ start: s.getStart(ast), end: s.end,
  signature: s.expression.expression.text + ':' + s.expression.arguments[0].getText(ast), text: s.getText(ast) }));
