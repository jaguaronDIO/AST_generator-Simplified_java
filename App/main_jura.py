from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener
from Test.test import *
from ErrorRecoveryWithoutEating import *

print("Hello, welcome to the Jura parser!")
print("What do you want to do today ?")
print("[1] : To parse your own Jura code (file in user repository)")
print("[2] : To see our selection of successful test cases")
print("[3] : To see our selection of error test cases")
print("[4] : To see an example of Jura code")

input_text = input()
texts_to_parse = []

if input_text == "1" :
    print("please give us the name of your file:")
    file_name = "App/user/" + input()
    print("Parsing your file: " + file_name)
    try:
        with open(file_name, 'r') as file:
            user_code = file.read()
            texts_to_parse.append(user_code)
    except FileNotFoundError:
        print("File not found. Please make sure the file exists in user repository and try again.")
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
        print("✓ Parsing successful!")

    walker = ParseTreeWalker()
    walker.walk(juraListener(), tree)