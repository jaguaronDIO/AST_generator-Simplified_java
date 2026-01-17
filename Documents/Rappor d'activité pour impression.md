<style>
    body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 12pt; line-height: 1.6; }
    h1 { color: #2E86C1; text-align: center; margin-top: 0px; margin-bottom: 20px; font-size: 32px; border-bottom: 3px solid #2E86C1; padding-bottom: 15px;}
    h2 { color: #2874A6; border-bottom: 2px solid #eee; padding-bottom: 8px; margin-top: 35px; }
    h3 { color: #1F618D; margin-top: 25px; }
    h4 { color: #154360; }
    table { border-collapse: collapse; width: 100%; margin: 25px 0; border: 1px solid #ddd; }
    th { background-color: #f4f6f7; color: #2C3E50; font-weight: bold; padding: 12px; border: 1px solid #ddd; text-align: left;}
    td { padding: 10px; border: 1px solid #ddd; vertical-align: top; }
    tr:nth-child(even) { background-color: #fbfbfb; }
    img { max-width: 70%; display: block; margin: 20px auto; border: 1px solid #eee; box-shadow: 0 4px 8px rgba(0,0,0,0.1); border-radius: 4px; }
    code { background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; font-family: 'Consolas', 'Monaco', monospace; font-size: 0.9em; }
    pre { background-color: #f8f9f9; padding: 15px; border-radius: 5px; border: 1px solid #eee; overflow-x: auto; }
    .page-break { page-break-after: always; }
    .cover-title { text-align: center; margin-top: 50px; margin-bottom: 50px; }
    .cover-desc { text-align: center; font-style: italic; margin: 20px 50px; color: #555; }
    .team-section { text-align: center; margin-top: 60px; font-size: 1.2em; }
    .footer-date { text-align: center; margin-top: 100px; color: #888; font-size: 0.9em; }
    .cover-subtitle { font-size: 24px; color: #2874A6; margin-top: 10px; font-weight: bold; text-align: center; }
</style>

<div class="cover-title">

# Rapport d’activité
<div class="cover-subtitle">Projet Compilation S7</div>

</div>

<div class="cover-desc">
Ce rapport présente le travail réalisé pour la première partie du compilateur : analyse lexicale, syntaxique, sémantique et génération de l'AST.
</div>

<div class="team-section">
<strong>Groupe 15</strong> <br><br>
Blanpain Nathan<br>
Musial Paul<br>
Godard Alexis<br>
Panel-Roques Nathaël
</div>

<div class="footer-date">
Janvier 2026
</div>

<div class="page-break"></div>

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

<div class="page-break"></div>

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

<div class="page-break"></div>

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

<div class="page-break"></div>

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

<div class="page-break"></div>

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

