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
| Créer “à la main” un analyseur syntaxique | Alexis + Paul | 2 semaines au démarrage du projet | Nécessité d’obtenir une table LL(2) depuis la grammaire du projet + sa création automatique. | Un lexeur et un analyseur syntaxique fonctionnant avec une grammaire simple. Abandonné au profit d'ANTLR. |
| Retravailler la grammaire | Nathan (début), puis Alexis + Paul | 5 semaines | Essayer de la rendre LL1 (Gramophone), respecter les priorités, compréhension du sujet, transformer en grammaire ANTLR. | Grammaire compréhensible par ANTLR4 et respectant les règles de priorités. |
| Compréhension et prise en main d’ANTLR4 | Toute l’équipe | Tout le projet et 2 semaines intensives au démarrage | Le fonctionnement interne, principes de visiteurs/listeners et comprendre quand ils s’activent. Trouver et comprendre les fonctions internes à ANTLR4. | Bonne compréhension de l’outil à la fin du projet. |
| État de l’art (ANTLR & LL*) | Paul + Alexis | 6 semaines | Trouver les papiers de recherche (LL*), comprendre le fonctionnement avancé de l’outil et le formalisme mathématique. | État de l’art complet incluant le fonctionnement de l'algorithme ALL(*) d'ANTLR4. |
| Création de l’AST | Nathan (début), puis Alexis + Paul | 6 semaines | Comprendre les visiteurs / les listeners. Etablir une structure d’arbre. Afficher l’AST comme on l’a fait en TD. | Affichage sous forme de graphe de l’AST (similaire aux TD). |
| Gestion des erreurs | Nathaël | 8 semaines | Comprendre la gestion des erreurs par défaut d’ANTLR4. Comment remonter les erreurs. Comment déduire un caractère manquant. | Gestion des erreurs personnalisée (ErrorListener), détection des tokens manquants. |
| Batterie de tests et Menu | Nathan | 5 semaines | Imaginer toutes les erreurs possibles, concevoir des tests corrects pour la grammaire. Création d'un menu interactif. | Un menu complet permettant de lancer différents tests (corrects ou non) et de visualiser les résultats. |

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

## Structure de l'arbre abstrait (AST)

L'arbre abstrait est construit à partir des classes définies dans `ast_nodes.py`.
Les principaux nœuds sont :
- **FileNode** : Racine de l'arbre, contient la liste des classes et la classe Main.
- **ClassNode** : Représente une classe avec son nom, son parent éventuel et ses déclarations.
- **MethodNode** / **ConstructorNode** : Représentent les méthodes et constructeurs avec leurs paramètres et leur corps (liste d'instructions).
- **StmtNode** : Classe mère pour les instructions (If, For, Return, Block, etc.).
- **ExprNode** : Classe mère pour les expressions (Binaire, Unaire, Appel de méthode, etc.).

### Note sur la visualisation
Pour la représentation graphique (via Graphviz), nous avons ajouté des **nœuds visuels** qui ne sont pas présents dans la structure de données de l'AST mais facilitent la lecture du graphe, afin d'avoir une représentation identique à celle vue en TD :
- **ATTRS** : Regroupe tous les attributs d'une classe.
- **METHODS** : Regroupe toutes les méthodes d'une classe.
- **CONSTRUCTORS** : Regroupe tous les constructeurs.
- **EXTENDS** : Indique l'héritage.

---

## Jeux d’essai

Nous avons constitué une batterie de tests complète située dans `App/Test/test.py` couvrant différents cas de figure :

### Tests Valides
- Fichiers simples avec une classe et un main.
- Utilisation de l'héritage.
- Expressions complexes (priorités des opérateurs).
- ...

### Tests Invalides (Erreurs Syntaxiques et Sémantiques)
- Fichier vide.
- Absence de déclaration de classe.
- Classe Main manquante ou mal formée (méthode main non statique, pas de void, etc.).
- Doublons de méthodes main.
- ...

## Jeux d'essai et arbre associé

Voici une sélection de tests significatifs illustrant les capacités de notre analyseur. Pour chaque test, le numéro correspondant dans le menu "Tests valides" est indiqué.

#### 1. Héritage simple (Test n°3)
Ce test vérifie la déclaration d'une classe héritant d'une autre.
```java
class Test extends Base {
}
class Main {
    public static void main(String args[]) {

    }
}
```
**Résultat (AST) :**

![alt text](images/ast-3.png)

#### 2. Condition If/Else (Test n°12)
Vérification de la structure conditionnelle complète.
```java
class Main {
    public static void main(String args[]) {
        if (x < 10) ; else ;
    }
}
```
**Résultat (AST) :**

![alt text](images/ast-12.png)

#### 3. Boucle For (Test n°13)
Vérification de la structure de boucle.
```java
class Main {
    public static void main(String args[]) {
        for (x ; x = x +1 ; x < 10) ;
    }
}
```
**Résultat (AST) :**

![alt text](images/ast-13.png)

#### 4. Expressions complexes (Test n°16)
Ce test valide la priorité des opérateurs arithmétiques et logiques.
```java
class Main {
    public static void main(String args[]) {
        int x;
        x = (5 + 3) * 2 - 4 / 2;
        boolean y;
        y = (x < 10) && (x > 0) || !(x == 5);
    }
}
```
**Résultat (AST) :**

![alt text](images/ast-16.png)

#### 5. Cast explicite (Test n°17)
Vérification de la syntaxe de conversion de type (cast).
```java
class Main {
    public static void main(String args[]) {
        int x;
        (bool) x;
    }
}
```
**Résultat (AST) :**

![alt text](images/ast-17.png)

