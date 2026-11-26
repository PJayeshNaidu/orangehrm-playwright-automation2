class Button { constructor(loc){ this.loc = loc; } async click(){ await this.loc.click(); } }
module.exports = { Button };
