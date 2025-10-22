grammar jura; // grammaire du projet




// grammaire

// Axiome
file : class* class_Main EOF ;

// Classe
class : 'class' ident ('extends' ident)? '{' decl* '}' ;

// Déclarations
decl : type ident ';'
     | constructor
     | method
     ;

// Constructeur
constructor : ident '(' params? ')' '{' stmt* '}' ;

// Méthode
method : (type | 'void') ident '(' params? ')' '{' stmt* '}' ;

// Paramètres
params : type ident
       | type ident ',' params
       ;

// Types
type : 'boolean'
     | 'int'
     | ident
     ;

// Classe Main
class_Main : 'class' 'Main' '{'
             'public' 'static' 'void' 'main' '(' 'String' ident '[' ']' ')' '{' stmt* '}'
             '}'
           ;

// Expressions avec gestion de la précédence
expr : integer                                               # IntegerExpr
     | STRING                                                # StringExpr
     | 'true'                                                  # TrueExpr
     | 'false'                                                 # FalseExpr
     | 'this'                                                  # ThisExpr
     | 'null'                                                  # NullExpr
     | '(' expr ')'                                    # ParenExpr
     | ident                                                 # IdentExpr
     | expr '.' ident                                        # FieldAccessExpr
     | ident '=' expr                                   # EqualityExpr
     | expr '.' ident '=' expr                          # JECONNAISPAS
     | ident '(' lexpr? ')'                            # MethodCallExpr
     | expr '.' ident '(' lexpr? ')'                   # ObjectMethodCallExpr
     | 'new' ident '(' lexpr? ')'                        # NewExpr
     | '!' expr                                         # NotThisExpression
     | '-' expr                                         # MinusThisExpr
     | expr binop expr                                 # BinopExpr
     | '(' type ')' expr                               # CastExpr
     | expr 'instanceof' type                                  # InstanceofExpr
     ;

// Opérateurs binaires (non utilisé car intégré dans expr)
binop : '==' | '!=' | '<' | '<=' | '>' | '>=' | '+' | '-' | '*' | '/' | '%' | '&&' | '||' ;

// Liste d'expressions
lexpr : expr
      | expr ',' expr ;

// Instructions
stmt : ';'                                                        # EmptyStmt
     | expr ';'                                                   # ExprStmt
     | type ident ';'                                             # VarDeclStmt
     | type ident '=' expr ';'                                 # VarDeclAssignStmt
     | 'if' '(' expr ')' stmt                          # IfStmt
     | 'if' '(' expr ')' stmt 'else' stmt             # IfElseStmt
     | 'for' '(' expr? ';' expr? ';' expr? ')' stmt     # ForStmt
     | '{' stmt* '}'                                              # BlockStmt
     | 'return' expr? ';'                                           # ReturnStmt
     ;


// REGLES-TOKENS

ident : (ALPHA | UNDERSCORE) (ALPHA | UNDERSCORE | DIGIT)*;
integer : ZERO | ONE_TO_NINE DIGIT*;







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

