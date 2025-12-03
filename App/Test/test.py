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
}
""" # Not Valid : missing main method declaration


#_____________________________________________________________________________________

Test_main_missing_keyword_decl = """class Main {
    public void main(String args[]) {
    }
}
""" # Not Valid : main method must be static

#_____________________________________________________________________________________

Test_duplicate_main_decl = """class Main {
    public static void main(String args_3[]) { 
    }
}
class Main {
    public static void main(String args_4[]) {
    }
}

""" # Not Valid : Duplicate main class 
#_____________________________________________________________________________________

Test_class_decl_after_main = """class Main {
    public static void main(String args_3[]) {
    }
}
class test {
    int x;    
}
""" # Not Valid : Class declaration after main class

#_____________________________________________________________________________________

Test_only_class_decl = """class Test {
    }
""" # Not Valid : no main class

#_____________________________________________________________________________________

Test_class_extends_no_classname = """class Test extends {
}
class Main {
    public static void main(String args[]) {
    }
}
""" # Not Valid : missing superclass name in "extends" clause
 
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
    int display {
    }
}
    class Main {
        public static void main(String args[]) {
    }  
}
""" # Not Valid : missing parentheses in "display" method declaration
#_____________________________________________________________________________________
Test_method_no_body = """class Test {
    int display()
}
    class Main {
        public static void main(String args[]) {
    }
}  
""" # Not Valid : missing body in "display" method declaration

#_____________________________________________________________________________________

Test_panic_mode = """class Test {
    public display()
}
    class Main {
        public static void main(String args[]) {
    }
}  
""" # Not Valid : two errors in the same rule (show the panic mode)

#_____________________________________________________________________________________

Test_valid_class_decl = """class Test {
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
""" # Valid

#_____________________________________________________________________________________

Test_valid_class_extends_decl = """class Test extends Base {
}
class Main {
    public static void main(String args[]) {

    }
}
""" # Valid

#_____________________________________________________________________________________

Test_valid_method = """class Test {
    public display() {
    }
}
    class Main {
    public static void main(String args[]) {
    }
}
""" # Valid   

#_____________________________________________________________________________________

Test_valid_main_decl = """class Main {
    public static void main(String args_4[]) {
    }
}
""" # Valid 

#_____________________________________________________________________________________

Test_valid_constructor_without_params = """class Test {
    Test(){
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

Test_valid_attribute_declaration = """class Test {
    int x;
    }
class Main {
    public static void main(String args[]) {
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_variable_declaration = """class Main {
    public static void main(String args[]) {
        int x;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_assignment = """class Main {
    public static void main(String args[]) {
        int x;
        x = 5;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_decl_and_assign = """class Main {
    public static void main(String args[]) {
        int x = 10;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_if_statement = """class Main {
    public static void main(String args[]) {
        if (x < 10) ;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_if_else_statement = """class Main {
    public static void main(String args[]) {
        if (x < 10) ; else ;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_loop = """class Main {
    public static void main(String args[]) {
        for (int x ; x = x +1 ; x < 10) ;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_no_arg_loop = """class Main {
    public static void main(String args[]) {
        for (;;) ;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_return_statement = """class Main {
    public static void main(String args[]) {
        return;
    }
}
""" # Valid
#______________________________________________________________________________________

Test_valid_expressions = """class Main {
    public static void main(String args[]) {
        int x;
        x = (5 + 3) * 2 - 4 / 2;
        boolean y;
        y = (x < 10) && (x > 0) || !(x == 5);
    }
}
""" # Valid
#______________________________________________________________________________________

Test_all_grammar = """
class Calculator {
    int result;
    
    Calculator() {
        result = 0;
    }
    
    int add(int a, int b) {
        return a + b;
    }
    
    int multiply(int a, int b) {
        int total;
        total = 0;
        for (i = 0; i < b; i = i + 1) {
            total = total + a;
        }
        return total;
    }
    
    boolean isPositive(int n) {
        if (n > 0) {
            return true;
        }
        return false;
    }
}

class ScientificCalculator extends Calculator {
    int power(int base, int exp) {
        int result;
        result = 1;
        for (i = 0; i < exp; i = i + 1) {
            result = result * base;
        }
        return result;
    }
    
    int factorial(int n) {
        if (n <= 1) {
            return 1;
        } else {
            return n * this.factorial(n - 1);
        }
    }
}

class Main {
    public static void main(String args[]) {
        Calculator calc;
        ScientificCalculator sciCalc;
        int a;
        int b;
        int res;
        
        calc = new Calculator();
        sciCalc = new ScientificCalculator();
        
        a = 5;
        b = 3;
        
        res = calc.add(a, b);
        res = calc.multiply(a, b);
        
        if (calc.isPositive(res)) {
            res = sciCalc.power(2, 8);
        }
        
        for (i = 1; i <= 5; i = i + 1) {
            res = sciCalc.factorial(i);
        }
    }
}
"""

Test_missing_semicolon = """class Test {
    int x
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
"""

Test_double_errors = """class Test {
    int x
}
class Main {
    public static void main(String args[]) {
    ;    
    
}
"""

Test_triple_errors = """class Test {
    int x
}
class Test2 {
    int y
}
class Main {
    public static void main(String args[]) {
    ;    

}
"""

Test_lexer_errors = """class Test {
    int x#;
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
"""

success = [ [Test_valid_main_decl, "Declaration of main class "],
            [Test_valid_class_decl, "Declaration of a class "], 
            [Test_valid_class_extends_decl, "Declaration of a class (with extends) "], 
            [Test_valid_method, "Declaration of a method "],
            [Test_valid_constructor_without_params, "Declaration of a constructor without parameters "],
            [Test_valid_constructor_with_params, "Declaration of a constructor with parameters "],
            [Test_valid_attribute_declaration, "Declaration of an attribute "],
            [Test_valid_variable_declaration, "Declaration of a variable "],
            [Test_valid_assignment, "Assignment "],
            [Test_valid_decl_and_assign, "Declaration and assignment "],
            [Test_valid_if_statement, "If statement "],
            [Test_valid_if_else_statement, "If-Else statement "],
            [Test_valid_loop, "Loop statement "],
            [Test_valid_no_arg_loop, "No-arg Loop statement "],
            [Test_valid_return_statement, "Return statement "],
            [Test_valid_expressions, "Trying various expressions "],
        ]

errors = [  [Test_empty_file, "Empty file"],
            [Test_file_no_class, "File with no class declaration"],
            [Test_main_missing_keyword_decl, "Main method missing 'static' keyword "],
            [Test_duplicate_main_decl, "Duplicate main class declaration "],
            [Test_class_decl_after_main, "Class declaration after main class "],
            [Test_only_class_decl, "Only class declaration with no main class "],
            [Test_method_no_type, "Method declaration missing return type "],
            [Test_method_no_parentheses, "Method declaration missing parentheses "],
            [Test_method_no_body, "Method declaration missing body + limits of SingleTokenInsertion "],
            [Test_class_extends_no_classname, "Class 'extends' clause missing superclass name "],
            [Test_missing_semicolon, "Missing semicolon after variable declaration + better error handling than basic one "],
            [Test_double_errors, "Two error recognition "],
            [Test_triple_errors, "Triple error recognition "],
            [Test_panic_mode, "Shows that, due to the panic mode, when there is two errors in the same rule can't detect the second "],
            [Test_lexer_errors, "Lexer error, token that doesn't exists "]
]


def test_success():
    
    print("choose a test case to run (choose 0 for all):")
    
    for i in range(len(success)):
        print("[" + str(i + 1) + "] : " + success[i][1])
    input_index = int(input())
    text_to_parse = []
    if input_index == 0:
        for test in success:
            text_to_parse.append(test[0])
        return text_to_parse
    else:
        return [success[input_index - 1][0]]
     
            
def test_errors():
        
    print("choose a test case to run (choose 0 for all):")
    
    for i in range(len(errors)):
        print("[" + str(i + 1) + "] + :" + errors[i][1])
    input_index = int(input())
    text_to_parse = []
    if input_index == 0:
        for test in errors:
            text_to_parse.append(test[0])
        return text_to_parse
    else:
        return [errors[input_index - 1][0]]
    
    
def grammar_exemple():
    print("Testing complete grammar example : ")
    print(Test_all_grammar)
    return Test_all_grammar