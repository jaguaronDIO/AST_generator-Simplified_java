# Rapport d’activité

Ce rapport fait partie de notre projet de compilation visant la reproduction de la première partie d’un compilateur : analyse lexicale, syntaxique et actions sémantiques dans l’objectif d’obtenir l’arbre abstrait correspondant au programme.

**Projet compilation S7**

Blanpain Nathan  
Musial Paul  
Godard Alexis  
Panel-Roques Nathaël  

---

## Tâches

| Tâche | Répartition | Temps passé | Difficultés associées | Résultat final |
|------|------------|------------|-----------------------|---------------|
| Créer “à la main” un analyseur syntaxique | Alexis + Paul | 2 semaines | Nécessité d’obtenir une table LL(2) depuis la grammaire du projet + sa création automatique. | Un lexeur et un analyseur syntaxique fonctionnant avec une grammaire simple |
| Retravailler la grammaire | Toute l’équipe | 4 semaines | Essayer de la rendre LL1 (Gramophone), respecter les priorités, compréhension du sujet, transformer en grammaire ANTLR | Grammaire compréhensible par ANTLR4 et respectant les règles de priorités. |
| Compréhension et prise en main d’ANTLR4 | Toute l’équipe | Tout le projet et 2 semaines intensives au démarrage du projet | Le fonctionnement interne, principes de visiteurs/listeners et comprendre quand ils s’activent. Trouver et comprendre les fonctions internes à ANTLR4 | Bonne compréhension de l’outil à la fin du projet. |
| État de l’art | Alexis + Paul | 4 semaines | Trouver les papiers de recherche/publications officielles du fonctionnement d’ANTLR pour la version 4. Comprendre le fonctionnement avancé de l’outil et le formalisme mathématiques. | État de l’art cohérent avec ce qu’on voulait aborder. |
| Création de l’AST | Alexis + Paul | 3 semaines | Comprendre les visiteurs / les listeners. Etablir une structure d’arbre. Afficher l’AST comme on l’a fait en TD | Affichage sous forme de graphe l’AST comme en TD. |
| Gestion des erreurs | Nathaël | 8 semaines | Comprendre la gestion des erreurs par défaut d’ANTLR4. Comment remonter les erreurs. Comment déduire un caractère manquant. | Gestion des erreurs parfaite quand il manque un token, et quand il y en a plusieurs, déclenchement de cascades d’erreurs. |
| Batterie de tests | Nathan | 4 semaines | Imaginer toutes les erreurs possibles, concevoir des tests corrects pour la grammaire. | Un menu où on peut lancer différents tests (corrects ou non) |

---

## Grammaire :
```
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
params : type IDENT (',' type IDENT)* ;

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



// Liste d'expressions
lexpr : expr
      | expr ',' lexpr ;

// Instructions
stmt : ';'                                                        # EmptyStmt
     | expr ';'                                                   # ExprStmt
     | type IDENT ';'                                             # VarDeclStmt
     | type IDENT '=' expr ';'                                    # VarDeclAssignStmt
     | 'if' '(' expr ')' stmt                                     # IfStmt
     | 'if' '(' expr ')' stmt 'else' stmt                         # IfElseStmt
     | 'for' '(' expr? ';' expr? ';' expr? ')' stmt               # ForStmt
     | '{' stmt* '}'                                              # BlockStmt
     | 'return' expr? ';'                                         # ReturnStmt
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
```

---

## Jeux d’essai et structure de l'arbre abstrait associée :

Nous avons décidé de représenter l'AST de la même façon que vue en TD.

