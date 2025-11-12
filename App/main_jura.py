from antlr4 import *
from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener

error_code_1 = """class quoi {

    int feur;
    
    quoi(int x){
        this.feur = "c\\"x";
    }
 }

class Main {
    public static void main(String args[]) {    
        int x;
        quoi = new quoi(5);
        x = -quoi.feur + !0 * 86 || 45 - 6 && 1 <= (int) 1 + 1 || 0 +2 ;
  
        return x;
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