function toTitleCase(s){ return s.replace(/\b\w/g, ch => ch.toUpperCase()); }
function trimAll(s){ return s.replace(/\s+/g,' ').trim(); }
module.exports = { toTitleCase, trimAll };
