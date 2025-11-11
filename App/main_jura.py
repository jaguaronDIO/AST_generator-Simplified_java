from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener
from PrettyPrint import PrettyPrintTree

error_code_1 = """class Test extends OriginalTest {
    int x;
    
    void myFunc(int n, int p, boolean q) { boolean bool; return; }
    
    void anotherFunc() {return;}
    
}

class Main {
    public static void main(String args[]) {
        int a = 3
        ;
        int b=2
        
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
listener = juraListener()
walker.walk(listener, tree)
stack = listener.get_stack()


print_stack = False
print_stack = True
if (print_stack):
    print("--------------------PILE--------------------")
    print(stack)
    print("-------------------ARBRES-------------------")
    pt = PrettyPrintTree(get_children=lambda x: x.get_children(), get_val=lambda x: str(x))
    for node in stack:
        pt(node)
        print()