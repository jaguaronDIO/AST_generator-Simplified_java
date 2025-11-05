from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener

error_code_1 = """class Test {
    int x;
}

class Main {
    public static void main(String args[]) {
    ;    
    }
}
"""

input_text = error_code_1

lexer = juraLexer(InputStream(input_text))
lexer.removeErrorListeners()

error_listener = JuraErrorListener(error_code_1)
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