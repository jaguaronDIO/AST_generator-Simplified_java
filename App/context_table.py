# Table de contexte complète : (règle, token_précédent) -> tokens attendus
CONTEXT_TABLE = {
    # ============================================================================
    # FILE (Axiome)
    # ============================================================================
    ("file", "}"): ["class", "<EOF>"],  # Après fermeture classe, attend nouvelle classe ou EOF
    ('file', None): ["class"], # fichier vide
    
    # ============================================================================
    # CLASS
    # ============================================================================
    ("class", "class"): ["IDENT"],  # class -> IDENT
    ("class", "IDENT"): ["extends", "{"],  # IDENT -> extends ou {
    ("class", "extends"): ["IDENT"],  # extends -> IDENT (nom classe parent)
    ("class", "{"): ["int", "boolean", "IDENT", "}"],  # { -> déclarations ou }
    ("class", ";"): ["int", "boolean", "IDENT", "}"],  # Après décl field, attend autre decl ou }
    ("class", "}"): ["}"],  # Fin de class (method/constructor)
    
    # ============================================================================
    # DECL (Déclarations de champs, constructeurs, méthodes)
    # ============================================================================
    ("decl", "int"): ["IDENT"],  # type -> IDENT
    ("decl", "boolean"): ["IDENT"],  # type -> IDENT
    ("decl", "IDENT"): [";", "("],  # IDENT -> ; (field) ou ( (constructor/method)
    ("decl", ";"): ["int", "boolean", "IDENT", "}"],  # Après field, attend autre decl ou }
    
    # ============================================================================
    # CONSTRUCTOR
    # ============================================================================
    ("constructor", "IDENT"): ["("],  # IDENT -> (
    ("constructor", "("): ["int", "boolean", "IDENT", ")"],  # ( -> params ou )
    ("constructor", ")"): ["{"],  # ) -> {
    ("constructor", "{"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],  # { -> stmt
    ("constructor", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],  # Après stmt, attend autre stmt ou }
    ("constructor", "}"): ["int", "boolean", "IDENT", "}"],  # Fin constructor
    
    # ============================================================================
    # METHOD
    # ============================================================================
    ("method", "int"): ["IDENT"],  # type -> IDENT (nom méthode)
    ("method", "boolean"): ["IDENT"],  # type -> IDENT
    ("method", "void"): ["IDENT"],  # void -> IDENT
    ("method", "IDENT"): ["("],  # IDENT -> (
    ("method", "("): ["int", "boolean", "IDENT", ")"],  # ( -> params ou )
    ("method", ")"): ["{"],  # ) -> {
    ("method", "{"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],  # { -> stmt
    ("method", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],  # Après stmt
    ("method", "}"): ["int", "boolean", "IDENT", "void", "}"],  # Fin method
    
    # ============================================================================
    # PARAMS (Paramètres de méthodes/constructeurs)
    # ============================================================================
    ("params", "int"): ["IDENT"],  # type -> IDENT
    ("params", "boolean"): ["IDENT"],  # type -> IDENT
    ("params", "IDENT"): [",", ")"],  # IDENT -> , (autre param) ou ) (fin)
    ("params", ","): ["int", "boolean", "IDENT"],  # , -> type
    
    # ============================================================================
    # TYPE
    # ============================================================================
    ("type", "int"): ["IDENT", ";", "("],  # Après type dans différents contextes
    ("type", "boolean"): ["IDENT", ";", "("],
    
    # ============================================================================
    # CLASS_MAIN
    # ============================================================================
    ("class_Main", "class"): ["Main"],
    ("class_Main", "Main"): ["{"],
    ("class_Main", "{"): ["public"],
    ("class_Main", "public"): ["static"],
    ("class_Main", "static"): ["void"],
    ("class_Main", "void"): ["main"],
    ("class_Main", "main"): ["("],
    ("class_Main", "("): ["String"],
    ("class_Main", "String"): ["IDENT"],
    ("class_Main", "IDENT"): ["["],
    ("class_Main", "["): ["]"],
    ("class_Main", "]"): [")"],
    ("class_Main", ")"): ["{"],
    ("class_Main", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
    ("class_Main", "}"): ["}"],
    
    # ============================================================================
    # EXPRESSIONS (tous les niveaux)
    # ============================================================================
    # expr
    ("expr", "IDENT"): ["=", ";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof", "."],
    ("expr", "INTEGER"): [";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],
    ("expr", "STRING"): [";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],
    ("expr", "true"): [";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    ("expr", "false"): [";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    ("expr", "this"): [".", ";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    ("expr", "null"): [";", ")", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    ("expr", ")"): ["=", ";", ",", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof", "."],
    ("expr", "="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # orExpr
    ("orExpr", "||"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # andExpr
    ("andExpr", "&&"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # equalityExpr
    ("equalityExpr", "=="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("equalityExpr", "!="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # relationalExpr
    ("relationalExpr", "<"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("relationalExpr", "<="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("relationalExpr", ">"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("relationalExpr", ">="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("relationalExpr", "instanceof"): ["int", "boolean", "IDENT"],
    
    # additiveExpr
    ("additiveExpr", "+"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("additiveExpr", "-"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # multiplicativeExpr
    ("multiplicativeExpr", "*"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("multiplicativeExpr", "/"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("multiplicativeExpr", "%"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # unaryExpr
    ("unaryExpr", "!"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("unaryExpr", "-"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # castExpr
    ("castExpr", "("): ["int", "boolean", "IDENT"],
    ("castExpr", ")"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
    # pointExpr
    ("pointExpr", "."): ["IDENT"],
    ("pointExpr", "IDENT"): ["(", ".", ";", ")", ",", "=", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    
    # finalExpr
    ("finalExpr", "new"): ["IDENT"],
    ("finalExpr", "IDENT"): ["(", ";", ")", ",", ".", "=", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
    ("finalExpr", "("): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", ")"],
    
    # ============================================================================
    # LEXPR (Liste d'expressions)
    # ============================================================================
    ("lexpr", "IDENT"): [")", ","],
    ("lexpr", "INTEGER"): [")", ","],
    ("lexpr", "STRING"): [")", ","],
    ("lexpr", "true"): [")", ","],
    ("lexpr", "false"): [")", ","],
    ("lexpr", "this"): [")", ","],
    ("lexpr", "null"): [")", ","],
    ("lexpr", ")"): [")", ",", "."],
    ("lexpr", ","): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    
# ============================================================================
# STMT (Instructions)
# ============================================================================
# Début d'un statement - tous les tokens possibles qui peuvent commencer un stmt
("stmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],  # EmptyStmt suivi d'autre stmt

# Types de début - peuvent être VarDeclStmt, VarDeclAssignStmt, ou ExprStmt (si IDENT)
("stmt", "int"): ["IDENT"],  # type -> IDENT (VarDeclStmt ou VarDeclAssignStmt)
("stmt", "boolean"): ["IDENT"],  # type -> IDENT (VarDeclStmt ou VarDeclAssignStmt)

# Après type IDENT - peut être ; (VarDeclStmt) ou = (VarDeclAssignStmt)
("stmt", "IDENT"): [";", "=", "(", ".", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],  # Peut être fin de VarDecl, début de assign, ou continuation d'expr

# Assignment dans VarDeclAssignStmt ou expr
("stmt", "="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],

# Valeurs litérales et expressions - peuvent faire partie d'ExprStmt
("stmt", "INTEGER"): [";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],
("stmt", "STRING"): [";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],
("stmt", "true"): [";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
("stmt", "false"): [";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
("stmt", "this"): [".", ";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
("stmt", "null"): [";", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%"],
("stmt", "new"): ["IDENT"],  # new -> IDENT (constructor call)

# Parenthèse fermante - fin d'une expression entre parenthèses
("stmt", ")"): [";", ".", "||", "&&", "==", "!=", "<", "<=", ">", ">=", "+", "-", "*", "/", "%", "instanceof"],

# Opérateurs - continuation d'expression
("stmt", "||"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "&&"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "=="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "!="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "<"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "<="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", ">"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", ">="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "+"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "-"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "*"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "/"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "%"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
("stmt", "instanceof"): ["int", "boolean", "IDENT"],
("stmt", "."): ["IDENT"],  # Point d'accès membre

# Opérateurs unaires
("stmt", "!"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],

# IfStmt / IfElseStmt
("stmt", "if"): ["("],
("stmt", "("): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", "int", "boolean"],  # Peut être expr ou cast

# else - partie de IfElseStmt
("stmt", "else"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return"],

# ForStmt
("stmt", "for"): ["("],

# BlockStmt
("stmt", "{"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
("stmt", "}"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],  # Fin de bloc

# ReturnStmt
("stmt", "return"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", ";"],  # return expr? ;
}