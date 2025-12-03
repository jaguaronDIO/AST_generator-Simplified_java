from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener
from Test.test import *
from errorRecoveryWithoutEating import *
from juraVisitor import *
from ast_to_graph import *

print("Hello, bienvenue sur notre analyseur syntaxique Jura !")
print("Que voulez vous faire aujourd'hui ?")
print("[1] : Analyser votre propre code Jura (placez votre fichier dans /User)")
print("[2] : Accéder à notre sélection de test unitaire correct")
print("[3] : Accéder à notre sélection de test unitaire incorrect")
print("[4] : Exemple couvrant la totalité du language")

input_text = input()
texts_to_parse = []

if input_text == "1" :
    print("Veuillez entrer le nom de votre fichier")
    file_name = "App/user/" + input()
    print("Analyse de votre fichier : " + file_name)
    try:
        with open(file_name, 'r') as file:
            user_code = file.read()
            texts_to_parse.append(user_code)
    except FileNotFoundError:
        print("Fichier non trouvé. Vérifiez qu'il est bien dans le dossier /User")
    pass
if input_text == "2":
    texts_to_parse = test_success()
if input_text == "3":
    texts_to_parse = test_errors()
if input_text == "4":
    texts_to_parse.append(grammar_exemple())


for text in texts_to_parse:
    lexer = juraLexer(InputStream(text))
    lexer.removeErrorListeners()

    error_listener = JuraErrorListener(text)
    lexer.addErrorListener(error_listener)

    stream = CommonTokenStream(lexer)
    parser = juraParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)
    
    parser._errHandler = ErrorRecoveryWithoutEating()

    tree = parser.file_()
    

    # print(tree.toStringTree(recog=parser))

    if error_listener.has_errors():
        print(error_listener.get_error_summary())
    else:
        print("✓ Analyse réussie !")
        print(" Voulez vous afficher l'arbre abstrait (AST) ? O/N")
        reponse = input() 
        while reponse !="O" and reponse != "N":
            print("Veuillez répondre par O ou N")
            reponse = input()
            print(reponse)
        if reponse == 'O':
            print("\n=== CONSTRUCTION DE L'AST ===")
            visitor = JuraVisitor()
            ast = visitor.visit(tree)
            ast_to_graph(ast)


    walker = ParseTreeWalker()
    walker.walk(juraListener(), tree)