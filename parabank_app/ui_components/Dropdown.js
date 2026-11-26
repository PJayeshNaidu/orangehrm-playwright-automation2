class Dropdown { constructor(loc){ this.loc = loc; } async selectByLabel(v){ await this.loc.selectOption({ label: v }); } async selectByValue(v){ await this.loc.selectOption(v); } }
module.exports = { Dropdown };
