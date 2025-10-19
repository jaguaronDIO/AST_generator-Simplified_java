from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from mediumLexer import mediumLexer
from mediumParser import mediumParser
from mediumListener import mediumListener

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

input_text = input('> ')

lexer = mediumLexer(InputStream(input_text))
lexer_error_listener = MediumErrorListener()
lexer.removeErrorListeners()  # Retirer le listener par défaut
lexer.addErrorListener(lexer_error_listener) # et le remplacer le personnalisé

stream = CommonTokenStream(lexer)
parser = mediumParser(stream)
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
    tree = parser.s_prime()
    print("\n=== ARBRE SYNTAXIQUE ===")
    print(tree.toStringTree(recog=parser))
    
    # Afficher les erreurs capturées
    if lexer_error_listener.errors or parser_error_listener.errors:
        print("\n=== ERREURS DÉTECTÉES ===")
        for error in lexer_error_listener.errors + parser_error_listener.errors:
            print(error)
    else:
        print("\nAucune erreur détectée")
    
    # Walker
    print("\n=== PARCOURS DE L'ARBRE ===")
    walker = ParseTreeWalker()
    walker.walk(mediumListener(), tree)
    
except Exception as e:
    print(f"\nException levée: {e}")
