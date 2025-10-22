from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener

input_text = input('Entrez du texte\n> ')
lexer = juraLexer(InputStream(input_text))
stream = CommonTokenStream(lexer)
parser = juraParser(stream)

tree = parser.file_()

print(tree.toStringTree(recog=parser))

walker = ParseTreeWalker()
walker.walk(juraListener(), tree)