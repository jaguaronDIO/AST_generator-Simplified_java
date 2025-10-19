from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from mediumLexer import mediumLexer
from mediumParser import mediumParser
from mediumListener import mediumListener


class VerboseErrorListener(ErrorListener):
	def __init__(self):
		super().__init__()
		self.had_error = False

	def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
		self.had_error = True
		print(f"[Erreur] ligne {line}, colonne {column}: {msg}")
		if offendingSymbol is not None and getattr(offendingSymbol, 'text', None) is not None:
			sym = offendingSymbol.text.replace('\n', '\\n')
			print(f"  Symbole en cause: '{sym}'")
		# Essayer d'afficher le reste non analysé à partir du symbole fautif
		try:
			stream = recognizer.getInputStream()
			start_index = getattr(offendingSymbol, 'tokenIndex', stream.index)
			rest_tokens = stream.getTokens(start_index, stream.size)
			rest_text = ''.join(t.text for t in rest_tokens if t.type != Token.EOF)
			if rest_text:
				rest_text = rest_text.replace('\n', '\\n')
				print(f"  Reste non analysé: '{rest_text}'")
		except Exception:
			pass

input_text = input('> ')
lexer = mediumLexer(InputStream(input_text))
stream = CommonTokenStream(lexer)

parser = mediumParser(stream)

# Remplacer le gestionnaire d'erreurs par un listener verbeux
error_listener = VerboseErrorListener()
parser.removeErrorListeners()
parser.addErrorListener(error_listener)

tree = parser.s_prime()

# Si une erreur est survenue, ne pas continuer le parcours de l'arbre
if error_listener.had_error:
	# Indiquer également si des tokens restent après l'analyse
	try:
		stream.fill()
		# Chercher des tokens non consommés après l'analyse
		# En pratique avec EOF dans la grammaire, une erreur a déjà été signalée ci-dessus.
		# Ce bloc garde une vérification défensive.
		remaining_tokens = [t.text for t in stream.tokens if t.type != Token.EOF and t.tokenIndex >= stream.index]
		if remaining_tokens:
			remaining_text = ''.join(remaining_tokens)
			print(f"[Erreur] Entrée non consommée: '{remaining_text}'")
	except Exception:
		pass
else:
	print(tree.toStringTree(recog=parser))
	walker = ParseTreeWalker()
	walker.walk(mediumListener(), tree)