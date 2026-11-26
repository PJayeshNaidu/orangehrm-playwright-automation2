function formatCurrency(n,c='USD'){ return new Intl.NumberFormat('en-US',{style:'currency',currency:c}).format(n); }
module.exports = { formatCurrency };
