class Link { constructor(loc){ this.loc = loc; } async click(){ await this.loc.click(); } async getHref(){ return this.loc.getAttribute('href'); } }
module.exports = { Link };
