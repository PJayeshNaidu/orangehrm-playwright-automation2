class TextBox { constructor(loc){ this.loc = loc; } async fill(v){ await this.loc.fill(v); } async clear(){ await this.loc.fill(''); } async value(){ return this.loc.inputValue(); } }
module.exports = { TextBox };
