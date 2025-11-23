from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener
from Test.test import *


input_text = """class Test {
    int x
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
"""

if input_text == "Test" or input_text == "test":
    foncion_test_success()
else:
    lexer = juraLexer(InputStream(input_text))
    lexer.removeErrorListeners()

    error_listener = JuraErrorListener(input_text)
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