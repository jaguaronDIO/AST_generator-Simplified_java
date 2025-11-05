grammar jura; // grammaire du projet




// grammaire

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

// Expressions avec gestion de la précédence
// expr : INTEGER                                               # IntegerExpr
//     | STRING                                                # StringExpr
//     | 'true'                                                  # TrueExpr
//     | 'false'                                                 # FalseExpr
//     | 'this'                                                  # ThisExpr
//     | 'null'                                                  # NullExpr
//     | '(' expr ')'                                    # ParenExpr
//     | IDENT                                                 # IdentExpr
//     | expr '.' IDENT                                        # FieldAccessExpr
//     | IDENT '=' expr                                   # EqualityExpr
//     | expr '.' IDENT '=' expr                          # JECONNAISPAS
//     | IDENT '(' lexpr? ')'                            # MethodCallExpr
//     | expr '.' IDENT '(' lexpr? ')'                   # ObjectMethodCallExpr
//     | 'new' IDENT '(' lexpr? ')'                        # NewExpr
//     | '!' expr                                         # NotThisExpression
//     | '-' expr                                         # MinusThisExpr
//     | binop                         # BinopExpr
//     | '(' type ')' expr                               # CastExpr
//     | expr 'instanceof' type                                  # InstanceofExpr
//     ;

expr : INTEGER                                              # IntegerExpr
     | STRING                                                # StringExpr
     | 'true'                                                  # TrueExpr
     | 'false'                                                 # FalseExpr
     | '(' expr ')'                                             # ParenExpr
     | 'this'                                                  # ThisExpr
     | 'null'                                                  # NullExpr
     | IDENT                                                 # IdentExpr
     | expr '.' IDENT                                        # FieldAccessExpr
     | expr '.' IDENT '=' expr                           # PropertyAssignExpr
     | IDENT '(' lexpr? ')'                            # MethodCallExpr
     | expr '.' IDENT '(' lexpr? ')'                   # ObjectMethodCallExpr
     | 'new' IDENT '(' lexpr? ')'                        # NewExpr
     | ('!' | '-' | '(' type ')') expr                                        # UnaryExpr
     | expr ('*' | '//' | '%') expr                          # MultDivModExpr
     | expr ('+' | '-') expr                              # PlusMinusExpr
     | expr ('<' | '<=' | '>' | '>=') expr                         # RelationalExpr
     | expr 'instanceof' type                                  # InstanceofExpr
     | expr ('==' | '!=') expr                                   # EqualityExpr
     | expr '&&' expr                                         # AndExpr
     | expr '||' expr                                          # OrExpr
     | IDENT '=' expr                                       # AssignExpr
//     | (IDENT | expr '.' IDENT) '=' expr                                     # AssignExpr

     ;

// Opérateurs binaires (non utilisé car intégré dans expr)
binop : '==' | '!=' | '<' | '<=' | '>' | '>=' | '+' | '-' | '*' | '/' | '%' | '&&' | '||' ;

//'.'
//'-' | (unaire) | '!' | 'cast' -----> assoc droite
//'*' '//' '%'
//'+' '-' ---------> assoc gauche
//'<' '<=' '>' '>=' instanceof
//'==' '!='
//'&&'
//'||'
//'=' ------>assoc droite


// Liste d'expressions
lexpr : expr
      | expr ',' expr ;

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


// REGLES-TOKENS

IDENT : (ALPHA | UNDERSCORE) (ALPHA | UNDERSCORE | DIGIT)*;
INTEGER : ZERO | ONE_TO_NINE DIGIT*;







// Tokens 

// Opérateurs et symboles
UNDERSCORE : '_' ;

// chiffre et lettres
DIGIT : [0-9];
ALPHA : [a-z] | [A-Z];
ZERO : '0';
ONE_TO_NINE: [1-9];

//Strings
STRING : '"' (~["])* '"' ;

// Espaces blancs
WS : [ \t\r\n]+ -> skip ;

// Commentaires
COMMENT : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

