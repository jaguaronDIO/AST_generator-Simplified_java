grammar jura; // Grammaire du projet - pour ANTLR4

// Axiome
file : class* class_Main EOF ;

// Classe
class : 'class' IDENT ('extends' IDENT)? '{' decl* '}' ;

// Déclarations
decl : type IDENT ';'
     | constructor
     | method
     ;

// Constructeur
constructor : IDENT '(' params? ')' '{' stmt* '}' ;

// Méthode
method : (type | 'void') IDENT '(' params? ')' '{' stmt* '}' ;

// Paramètres
params : type IDENT
       | type IDENT ',' params
       ;

// Types
type : 'boolean'
     | 'int'
     | IDENT
     ;

// Classe Main
class_Main : 'class' 'Main' '{'
             'public' 'static' 'void' 'main' '(' 'String' IDENT '[' ']' ')' '{' stmt* '}'
             '}'
           ;

// Expressions
// plus la règle est basse dans la hiérarchie, plus la priorité est haute
// la récursivité à gauche permet de gérer l'associativité à gauche
// la récursivité à droite permet de gérer l'associativité à droite

expr : orExpr ('=' expr)? 
    ;

orExpr : andExpr ('||' andExpr)*
    ;

andExpr : equalityExpr ('&&' equalityExpr)*
    ;

equalityExpr : relationalExpr (('==' | '!=') relationalExpr)*
    ;

relationalExpr : additiveExpr (('<' | '<=' | '>' | '>=' | 'instanceof') additiveExpr)*
    ;

additiveExpr : multiplicativeExpr (('+' | '-') multiplicativeExpr)*
    ;

multiplicativeExpr : unaryExpr (('*' | '/' | '%') unaryExpr)*
    ;

unaryExpr : ('!' | '-') unaryExpr
    | castExpr
    ;

castExpr : '(' type ')' unaryExpr
    | pointExpr
    ;

pointExpr : finalExpr ('.' IDENT ('(' lexpr? ')')? )*
    ;

finalExpr : INTEGER
    | STRING
    | 'true'
    | 'false'
    | 'this'
    | 'null'
    | IDENT ('(' lexpr? ')')?
    | 'new' IDENT '(' lexpr? ')'
    | '(' expr ')'
    ;


// Opérateurs binaires (non utilisé car intégré dans expr)
binop : '==' | '!=' | '<' | '<=' | '>' | '>=' | '+' | '-' | '*' | '/' | '%' | '&&' | '||' ;

// Liste d'expressions
lexpr : expr
      | expr ',' lexpr ;

// Instructions
stmt : ';'                                                        # EmptyStmt
     | expr ';'                                                   # ExprStmt
     | type IDENT ';'                                             # VarDeclStmt
     | type IDENT '=' expr ';'                                 # VarDeclAssignStmt
     | 'if' '(' expr ')' stmt                          # IfStmt
     | 'if' '(' expr ')' stmt 'else' stmt             # IfElseStmt
     | 'for' '(' expr? ';' expr? ';' expr? ')' stmt     # ForStmt
     | '{' stmt* '}'                                              # BlockStmt
     | 'return' expr? ';'                                           # ReturnStmt
     ;




// TOKENS
IDENT : [a-zA-Z_] [a-zA-Z_0-9]*;
INTEGER : '0' | [1-9] [0-9]*;
STRING  : '"' ( '\\"' | ~["\\] )* '"' ;

// Espaces blancs
WS : [ \t\r\n]+ -> skip ;

// Commentaires
COMMENT : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

