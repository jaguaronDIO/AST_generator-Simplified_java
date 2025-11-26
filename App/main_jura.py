from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener
from Test.test import *

print("Hello, welcome to the Jura parser!")
print("What do you want to do today ?")
print("[1] : To enter your own Jura code, type 1")
print("[2] : To see our selection of successful test cases, type 2")
print("[3] : To see our selection of error test cases, type 3")
print("[4] : To see an example of Jura code, type 4")

input_text = input()
texts_to_parse = []

if input_text == "1" :
    pass

    # print(texts_to_parse[0])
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

    tree = parser.file_()

    print(tree.toStringTree(recog=parser))

    if error_listener.has_errors():
        print(error_listener.get_error_summary())
    else:
        print("✓ Parsing successful!")

    walker = ParseTreeWalker()
    walker.walk(juraListener(), tree)