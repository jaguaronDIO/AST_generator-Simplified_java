grammar jura; // grammaire du projet

// grammaire


// Axiome
file : class* class_Main EOF ;

// Classe
class : CLASS ident (EXTENDS ident)? LBRACE decl* RBRACE ;

// Déclarations
decl : type ident SEMICOLON
     | constructor
     | method
     ;

// Constructeur
constructor : ident LPAREN params? RPAREN LBRACE stmt* RBRACE ;

// Méthode
method : (type | VOID) ident LPAREN params? RPAREN LBRACE stmt* RBRACE ;

// Paramètres
params : type ident (COMMA type ident)* ;

// Types
type : BOOLEAN
     | INT
     | ident
     ;

// Classe Main
class_Main : CLASS MAIN LBRACE
             PUBLIC STATIC VOID MAIN_METHOD LPAREN STRING ident LBRACK RBRACK RPAREN LBRACE stmt* RBRACE
             RBRACE
           ;

// Expressions avec gestion de la précédence
expr : LPAREN expr RPAREN                                    # ParenExpr
     | integer                                               # IntegerExpr
     | string                                                # StringExpr
     | TRUE                                                  # TrueExpr
     | FALSE                                                 # FalseExpr
     | THIS                                                  # ThisExpr
     | NULL                                                  # NullExpr
     | ident                                                 # IdentExpr
     | NEW ident LPAREN lexpr? RPAREN                        # NewExpr
     | expr DOT ident                                        # FieldAccessExpr
     | ident LPAREN lexpr? RPAREN                            # MethodCallExpr
     | expr DOT ident LPAREN lexpr? RPAREN                   # ObjectMethodCallExpr
     | LPAREN type RPAREN expr                               # CastExpr
     | MINUS expr                                            # UnaryMinusExpr
     | NOT expr                                              # NotExpr
     | expr (MULT | DIV | MOD) expr                          # MultDivModExpr
     | expr (PLUS | MINUS) expr                              # PlusMinusExpr
     | expr (LT | LE | GT | GE) expr                         # RelationalExpr
     | expr INSTANCEOF type                                  # InstanceofExpr
     | expr (EQ | NE) expr                                   # EqualityExpr
     | expr AND expr                                         # AndExpr
     | expr OR expr                                          # OrExpr
     | ident ASSIGN expr                                     # AssignExpr
     | expr DOT ident ASSIGN expr                            # FieldAssignExpr
     ;

// Opérateurs binaires (non utilisé car intégré dans expr)
binop : EQ | NE | LT | LE | GT | GE | PLUS | MINUS | MULT | DIV | MOD | AND | OR ;

// Liste d'expressions
lexpr : expr (COMMA expr)* ;

// Instructions
stmt : SEMICOLON                                                        # EmptyStmt
     | expr SEMICOLON                                                   # ExprStmt
     | type ident SEMICOLON                                             # VarDeclStmt
     | type ident ASSIGN expr SEMICOLON                                 # VarDeclAssignStmt
     | IF LPAREN expr RPAREN stmt (ELSE stmt)?                          # IfStmt
     | FOR LPAREN expr? SEMICOLON expr? SEMICOLON expr? RPAREN stmt     # ForStmt
     | LBRACE stmt* RBRACE                                              # BlockStmt
     | RETURN expr? SEMICOLON                                           # ReturnStmt
     ;


// REGLES-TOKENS
digit : DIGIT;
alpha : MIN_ALPHA | [A-Z];
indent : (alpha | UNDERSCORE) (alpha | UNDERSCORE | digit)*;
integer : ZERO | ONE_TO_NINE digit*;


// À définir selon votre lexer existant
string : TRUE_STRING ;







// Tokens 

// Mot-clés
BOOLEAN : 'boolean' ;
CLASS : 'class' ;
ELSE : 'else' ;
EXTENDS : 'extends' ;
FALSE : 'false' ;
FOR : 'for' ;
IF : 'if' ;
INSTANCEOF : 'instanceof' ;
INT : 'int' ;
NEW : 'new' ;
NULL : 'null' ;
PUBLIC : 'public' ;
RETURN : 'return' ;
STATIC : 'static' ;
THIS : 'this' ;
TRUE : 'true' ;
VOID : 'void' ;
MAIN : 'Main' ;
MAIN_METHOD : 'main' ;
STRING : 'String' ;

// Opérateurs et symboles
ASSIGN : '=' ;
EQ : '==' ;
NE : '!=' ;
LT : '<' ;
LE : '<=' ;
GT : '>' ;
GE : '>=' ;
PLUS : '+' ;
MINUS : '-' ;
MULT : '*' ;
DIV : '/' ;
MOD : '%' ;
AND : '&&' ;
OR : '||' ;
NOT : '!' ;
DOT : '.' ;
COMMA : ',' ;
SEMICOLON : ';' ;
LPAREN : '(' ;
RPAREN : ')' ;
LBRACE : '{' ;
RBRACE : '}' ;
LBRACK : '[' ;
RBRACK : ']' ;
UNDERSCORE : '_' ;

// chiffre et lettres
DIGIT : [0-9];
MIN_ALPHA : [a-z];
MAJ_ALPHA : [A-Z];
ZERO : '0';
ONE_TO_NINE: [1-9];

//Strings
TRUE_STRING : '"' (~["])* '"' ;

// Espaces blancs
WS : [ \t\r\n]+ -> skip ;

// Commentaires
COMMENT : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

