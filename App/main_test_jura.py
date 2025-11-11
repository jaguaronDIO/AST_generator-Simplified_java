from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener

# ErrorListener personnalisé
class MediumErrorListener(ErrorListener):
    def __init__(self):
        super(MediumErrorListener, self).__init__()
        self.errors = []
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        error_msg = f"Ligne {line}:{column} - Erreur de syntaxe: {msg}"
        if offendingSymbol:
            error_msg += f" (Token: '{offendingSymbol.text}')"
        self.errors.append(error_msg)

#input_text = input('> ')
input_text = """class quoi {

	int feur;
	
	quoi(int x){
		this.feur = x;
	}
}

class Main { 
	public static void main(String args[]) {
		
		int x;
		
		quoi = new quoi(5);
		
		x = -quoi.feur + !0 * 86 || 45 - 6 && 1 <= (int) 1 + 1 || 0 + 2;
		
		return x;
		}
	}
"""

lexer = juraLexer(InputStream(input_text))
lexer_error_listener = MediumErrorListener()
lexer.removeErrorListeners()  # Retirer le listener par défaut
lexer.addErrorListener(lexer_error_listener) # et le remplacer le personnalisé

stream = CommonTokenStream(lexer)
parser = juraParser(stream)
parser_error_listener = MediumErrorListener()
parser.removeErrorListeners()  # Retirer le listener par défaut
parser.addErrorListener(parser_error_listener)

"""
# Afficher tous les tokens du stream
print("\n=== TOKENS RECONNUS ===")
stream.fill()  # Forcer la lecture de tous les tokens
for token in stream.tokens:
    token_name = parser.symbolicNames[token.type] if token.type < len(parser.symbolicNames) else "INCONNU"
    print(f"Token: {token_name:10s} | Texte: '{token.text}'")

# Reset du stream pour le parser
stream.seek(0)
"""

try:
    # Le parser généré définit la méthode d'entrée comme `file_()` (note le suffixe underscore)
    # (cf. juraParser.py) — appeler la bonne méthode pour obtenir la racine.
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
    
    # Walker = parcours l'arbre noeud par noeud et le listener contient des méthodes qui sont utilisées lorsque le walkeur entre ou sort d'un noeud.
    print("\n=== CONSTRUCTION DE L'AST ===")
    listener = juraListener()
    walker = ParseTreeWalker()
    walker.walk(listener, tree)

    # Récupérer et afficher l'AST
    #ast = listener.get_ast()
    #print("\n=== AST CONSTRUIT ===")
    #print(ast)
    
except Exception as e:
    print(f"\nException levée: {e}")
