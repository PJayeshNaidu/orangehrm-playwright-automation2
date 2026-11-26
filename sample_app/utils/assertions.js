async function expectVisible(loc){ await expect(loc).toBeVisible(); }
async function expectEnabled(loc){ await expect(loc).toBeEnabled(); }
module.exports = { expectVisible, expectEnabled };
