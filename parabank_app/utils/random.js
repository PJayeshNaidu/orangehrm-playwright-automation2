function randomString(len=8){ const chars='abcdefghijklmnopqrstuvwxyz0123456789'; let s=''; for(let i=0;i<len;i++) s+=chars[Math.floor(Math.random()*chars.length)]; return s; }
function randomInt(min,max){ return Math.floor(Math.random()*(max-min+1))+min; }
module.exports = { randomString, randomInt };
