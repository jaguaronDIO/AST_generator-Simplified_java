from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraVisitor import JuraVisitor
from ast_to_graph import ast_to_graph

# ErrorListener personnalisé temporaire (à remplacer par le mieux de Nathael)
class JuraErrorListener(ErrorListener):
    def __init__(self):
        super(JuraErrorListener, self).__init__()
        self.errors = []
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        error_msg = f"Ligne {line}:{column} - Erreur de syntaxe: {msg}"
        if offendingSymbol:
            error_msg += f" (Token: '{offendingSymbol.text}')"
        self.errors.append(error_msg)

input_text = """class quoi extends truc {
    int result;
    int feur;
    quoi(int seed, bool name) {
        result = add(5, 10);
    }
    int add(int a, int b) {
        return a + b;
    }

    
 }

class Main {
    public static void main(String args[]) {    
        int x;
        quoi q = new quoi(5);
        if (true) {
            x = q.add(10, 20);
        } else {
        for (i = 0; i < 10; i = i + 1) {
            x = x + i;
        }
        }
        return x;
        }
    }
"""

lexer = juraLexer(InputStream(input_text))
lexer_error_listener = JuraErrorListener()
lexer.removeErrorListeners()  # Retirer le listener par défaut
lexer.addErrorListener(lexer_error_listener) # et le remplacer le personnalisé

stream = CommonTokenStream(lexer)
parser = juraParser(stream)
parser_error_listener = JuraErrorListener()
parser.removeErrorListeners()  # Retirer le listener par défaut
parser.addErrorListener(parser_error_listener)

try:
    tree = parser.file_()

    # Vérifier si tous les tokens ont été consommés par l'analyseur
    if stream.LT(1).type != Token.EOF:  # ce n'est pas la fin du stream, il reste des tokens
        token = stream.LT(1)
        msg = f"Token inattendu: '{token.text}'. Erreur :"
        parser_error_listener.syntaxError(parser, token, token.line, token.column, msg, None) # ajoute l'erreur

    print("\n=== ARBRE SYNTAXIQUE ===")
    print(tree.toStringTree(recog=parser))
    
    # Afficher les erreurs capturées
    if lexer_error_listener.errors or parser_error_listener.errors:
        print("\n=== ERREURS DÉTECTÉES ===")
        for error in lexer_error_listener.errors + parser_error_listener.errors:
            print(error)
    else:
        print("\nAucune erreur détectée")
    
    # Construction de l'AST avec le visiteur
    print("\n=== CONSTRUCTION DE L'AST ===")
    visitor = JuraVisitor()
    ast = visitor.visit(tree)
    print(ast)
    ast_to_graph(ast)
  

except Exception as e:
    print(f"\nException levée: {e}")
