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
    # EmptyStmt
    ("EmptyStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
    
    # ExprStmt
    ("ExprStmt", "IDENT"): [";"],
    ("ExprStmt", "INTEGER"): [";"],
    ("ExprStmt", "STRING"): [";"],
    ("ExprStmt", "true"): [";"],
    ("ExprStmt", "false"): [";"],
    ("ExprStmt", "this"): [";"],
    ("ExprStmt", "null"): [";"],
    ("ExprStmt", ")"): [";"],
    ("ExprStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
    
    # VarDeclStmt
    ("VarDeclStmt", "int"): ["IDENT"],
    ("VarDeclStmt", "boolean"): ["IDENT"],
    ("VarDeclStmt", "IDENT"): [";"],
    ("VarDeclStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
    
    # VarDeclAssignStmt
    ("VarDeclAssignStmt", "int"): ["IDENT"],
    ("VarDeclAssignStmt", "boolean"): ["IDENT"],
    ("VarDeclAssignStmt", "IDENT"): ["="],
    ("VarDeclAssignStmt", "="): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("VarDeclAssignStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
    
    # IfStmt
    ("IfStmt", "if"): ["("],
    ("IfStmt", "("): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("IfStmt", ")"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return"],
    ("IfStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
    
    # IfElseStmt
    ("IfElseStmt", "if"): ["("],
    ("IfElseStmt", "("): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-"],
    ("IfElseStmt", ")"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return"],
    ("IfElseStmt", "else"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return"],
    ("IfElseStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
    
    # ForStmt
    ("ForStmt", "for"): ["("],
    ("ForStmt", "("): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", ";"],
    ("ForStmt", ";"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", ";", ")"],
    ("ForStmt", ")"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return"],
    
    # BlockStmt
    ("BlockStmt", "{"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
    ("BlockStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}"],
    ("BlockStmt", "}"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
    
    # ReturnStmt
    ("ReturnStmt", "return"): ["IDENT", "INTEGER", "STRING", "true", "false", "this", "null", "new", "(", "!", "-", ";"],
    ("ReturnStmt", ";"): [";", "int", "boolean", "IDENT", "if", "for", "{", "return", "}", "else"],
}