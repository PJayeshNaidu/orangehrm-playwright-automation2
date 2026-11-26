class Checkbox { constructor(loc){ this.loc = loc; } async check(){ await this.loc.check(); } async uncheck(){ await this.loc.uncheck(); } async isChecked(){ return this.loc.isChecked(); } }
module.exports = { Checkbox };
