class Radio { constructor(loc){ this.loc = loc; } async check(){ await this.loc.check(); } async isChecked(){ return this.loc.isChecked(); } }
module.exports = { Radio };
