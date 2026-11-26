class Hover { constructor(loc){ this.loc = loc; } async hover(){ await this.loc.hover(); } async click(){ await this.loc.click(); } }
module.exports = { Hover };
