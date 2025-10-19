from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from mediumLexer import mediumLexer
from mediumParser import mediumParser
from mediumListener import mediumListener

input_text = input('> ')
lexer = mediumLexer(InputStream(input_text))
stream = CommonTokenStream(lexer)
parser = mediumParser(stream)

tree = parser.s_prime()

print(tree.toStringTree(recog=parser))

walker = ParseTreeWalker()
walker.walk(mediumListener(), tree)
