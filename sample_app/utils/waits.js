async function waitEnabled(loc){ await loc.waitFor({ state: 'visible' }); }
async function waitHidden(loc){ await loc.waitFor({ state: 'hidden' }); }
module.exports = { waitEnabled, waitHidden };
