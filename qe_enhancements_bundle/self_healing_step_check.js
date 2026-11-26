// Reject executable top-level code other than a single Cucumber registration.
const ts = require('typescript');
const fs = require('fs');
const source = fs.readFileSync(process.argv[2], 'utf8');
const ast = ts.createSourceFile('candidate.ts', source, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
if (ast.parseDiagnostics.length || ast.statements.length !== 1) process.exit(1);
const statement = ast.statements[0];
const call = statement.expression;
if (!ts.isExpressionStatement(statement) || !ts.isCallExpression(call) ||
    !ts.isIdentifier(call.expression) || !['Given', 'When', 'Then'].includes(call.expression.text) ||
    call.arguments.length !== 2 ||
    !(ts.isStringLiteral(call.arguments[0]) || ts.isRegularExpressionLiteral(call.arguments[0])) ||
    !ts.isFunctionExpression(call.arguments[1])) process.exit(1);
const handler = call.arguments[1];
if (!handler.modifiers?.some(m => m.kind === ts.SyntaxKind.AsyncKeyword) ||
    !handler.parameters.length || handler.parameters[0].name.getText(ast) !== 'this' ||
    !handler.parameters[0].type || handler.parameters[0].type.getText(ast) !== 'TestWorld') {
  console.error('Step handler must be async function(this: TestWorld, ...)');
  process.exit(1);
}
// Generated code is restricted to browser interactions, not Node/process access.
let unsafe = false;
let usesPage = false;
function visit(node) {
  if (ts.isPropertyAccessExpression(node) && node.expression.kind === ts.SyntaxKind.ThisKeyword && ['page', 'pages'].includes(node.name.text)) usesPage = true;
  if ((ts.isIdentifier(node) && ['require', 'process', 'eval', 'Function', 'global', 'globalThis'].includes(node.text)) ||
      ts.isImportDeclaration(node) || ts.isImportEqualsDeclaration(node) || ts.isImportTypeNode(node) ||
      node.kind === ts.SyntaxKind.ImportKeyword) unsafe = true;
  ts.forEachChild(node, visit);
}
visit(call.arguments[1]);
if (unsafe || !usesPage) {
  console.error('Step must use the test world page and must not access process globals');
  process.exit(1);
}
