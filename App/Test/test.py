from antlr4 import *
import sys
from pathlib import Path

# Get the parent directory
parent_dir = Path(__file__).resolve().parent.parent

# Add parent directory to sys.path
sys.path.append(str(parent_dir))

from juraLexer import juraLexer
from juraParser import juraParser
from juraListener import juraListener
from juraErrorListener import JuraErrorListener

       # Trivial tests
       
Test_empty_file = """""" # Not Valid : empty file

#_____________________________________________________________________________________
       
       
Test_file_no_class = """
int x;
""" # Not Valid : no class declaration
       
#_____________________________________________________________________________________
       
        # Class declaration tests
    
    
Test_main_missing_method_decl = """class_Main {
    int x;
}
""" # Not Valid : missing main method declaration

#_____________________________________________________________________________________

Test_valid_main_decl = """class Main {
    public static void main(String args_4[]) {
    ;    
    }
}
""" # Valid 

#_____________________________________________________________________________________

Test_main_missing_keyword_decl = """class Main {
    public void main(String args[]) {
    ;    
    }
}
""" # Not Valid : main method must be static

#_____________________________________________________________________________________

Test_duplicate_main_decl = """class Main {
    public static void main(String args_3[]) {
    ;    
    }
}
class Main {
    public static void main(String args_4[]) {
    ;    
    }
}

""" # Not Valid : Duplicate main class 
#_____________________________________________________________________________________

Test_class_decl_after_main = """class Main {
    public static void main(String args_3[]) {
    ;    
    }
}
class test {
    int x;    
}
""" # Not Valid : Duplicate main class 

#_____________________________________________________________________________________

Test_only_class_decl = """class Test {
    int x;
    }
""" # Not Valid : no main class

#_____________________________________________________________________________________

Test_valid_class_decl = """class Test {
    int x;
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
""" # Valid

#_____________________________________________________________________________________

Test_valid_class_extends_decl = """class Test extends Base {
    int x;
}
class Main {
    public static void main(String args[]) {

    }
}
""" # Valid

#_____________________________________________________________________________________

Test_class_extends_no_classname = """class Test extends {
    int x;
}
class Main {
    public static void main(String args[]) {
    }
}
""" # Not Valid : missing superclass name in "extends" clause

        # Method tests

Test_valid_method = """class Test {
    int x;
    public display() {
    }
}
    class Main {
    public static void main(String args[]) {
    }
}
""" # Valid    
#_____________________________________________________________________________________

Test_method_no_type = """class Test {
    display() {
    }
}
    class Main {    
        public static void main(String args[]) {
    }  
}
""" # Not Valid : missing return type in "display" method declaration
#_____________________________________________________________________________________

Test_method_no_parentheses = """class Test {
    public display {
    }
}
    class Main {
        public static void main(String args[]) {
    }  
}
""" # Not Valid : missing parentheses in "display" method declaration
#_____________________________________________________________________________________

Test_method_no_body = """class Test {
    public display()
}
    class Main {
        public static void main(String args[]) {
    }
}  
""" # Not Valid : missing body in "display" method declaration
#_____________________________________________________________________________________

Test_valid_constructor_without_params = """class Test {
    public Test(){
    }
}
class Main {
    public static void main(String args[]) {
    }
}
""" # Valid
#_____________________________________________________________________________________

Test_valid_constructor_with_params = """class Test {
    public Test(int x, int y) {
    }
}
class Main {
    public static void main(String args[]) {
    }
}
""" # Valid
#_____________________________________________________________________________________

success = [ [Test_valid_main_decl, "Declaration of main class : "],
            [Test_valid_class_decl, "Declaration of a class : "], 
            [Test_valid_class_extends_decl, "Declaration of a class (with extends) : "], 
            [Test_valid_method, "Declaration of a method : "],
            
            # [Test_valid_constructor_with_params, "Declaration of a constructor with parameters: "],
            # [Test_valid_variable_declaration, "Declaration of a variable : "],
            # [Test_valid_assignment, "Assignment : "],
            # [Test_valid_if_statement, "If statement : "],
            # [Test_valid_if_else_statement, "If-Else statement : "],
            # [Test_valid_loop, "Loop statement : "],
            # [Test_valid_no_arg_loop, "No-arg Loop statement : "],
            # [Test_valid_return_statement, "Return statement : "],
            # [Test_valid_expressions, "Trying various expressions : "],
        ]


def foncion_test_success():
    for test in success:

        print(test[1])
        
        lexer = juraLexer(InputStream(test[0]))
        lexer.removeErrorListeners()

        error_listener = JuraErrorListener(test[0])
        lexer.addErrorListener(error_listener)

        stream = CommonTokenStream(lexer)
        parser = juraParser(stream)
        parser.removeErrorListeners()
        parser.addErrorListener(error_listener)

        if error_listener.has_errors():
            print(error_listener.get_error_summary())
        else:
            print("✓ Parsing successful!\n")