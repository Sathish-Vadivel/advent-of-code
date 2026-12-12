function:{[item] acc::item; input:read0 `:Day_11_input.txt; pass:{$[all "if" in x;";" sv trim each "if" vs ssr[x;" =";"1:"];ssr[x;" =";"1:"]]}; pass1:pass each input; {$[";" in x; acc::$[value x; acc1; acc]; [value x; acc::acc1]]}'[pass1];:acc};
function[2026]

