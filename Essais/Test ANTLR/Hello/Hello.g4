grammar Hello; // première grammaire de test (très simple)

// Parser rules
r : 'hello' ID ;

// Lexer rules
ID : [a-z]+ ;

WS : [ \t\r\n]+ -> skip;
