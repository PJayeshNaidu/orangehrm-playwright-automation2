const { Given } = require("C:\\temp\\Packaged-mss-qe-scripts-generator-workflow\\node_modules\\@cucumber\\cucumber");
Given('a passing step', function () {});
Given('a passing browser step', function () { this.page = { context: () => ({storageState: async () => ({cookies: [], origins: []})}), evaluate: async () => ({key: 'value'}), url: () => 'https://example.test/' }; });
Given('a failing browser step', function () { this.page = {screenshot: async ({path}) => require('fs').writeFileSync(path, 'png'), content: async () => '<html>failure</html>'}; throw Error('test failure'); });
