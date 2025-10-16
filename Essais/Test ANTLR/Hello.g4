grammar Hello;

// Parser rules
r : 'hello' ID ;

// Lexer rules
ID : [a-z]+ ;

WS : [ \t\r\n]+ -> skip;
