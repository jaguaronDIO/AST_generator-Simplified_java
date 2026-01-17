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
    void display {
    }
}
    class Main {
        public static void main(String args[]) {
    }  
}
""" # Not Valid : missing parentheses in "display" method declaration
#_____________________________________________________________________________________
Test_method_no_body = """class Test {
    void display()
}
    class Main {
        public static void main(String args[]) {
    }
}  
""" # Not Valid : missing body in "display" method declaration

#_____________________________________________________________________________________


Test_comments_double_slash = """class Main {
    public static void main(String args[]){
    // Ce commentaire n'est pas
    valide : 
    ;
    }
}
""" # Comentaire sur une deux lignes sans répetition de //
#______________________________________________________________________________________


Test_comments_slash_star = """class Main {
    public static void main(String args[]){
        /* Ce commenaire est invalide 
    }
}

""" # pas de fermeture du commentaire 
#______________________________________________________________________________________


Test_comments_slash_star_nested = """class Main {
    public static void main(String args[]){
        /* ce commentaire n'est /* pas valide */ */
    }
}

""" # imbrication de commentaire
#_____________________

Test_panic_mode = """class Test {
    public display()
}
    class Main {
        public static void main(String args[]) {
    }
}  
""" # Not Valid : two errors in the same rule (show the panic mode)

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

Test_comments_double_slash = """class Main {
    public static void main(String args[]){
    // Ce commentaire n'est pas
    valide : 
    ;
    }
}
""" # Comentaire sur deux lignes sans répetition de //
#______________________________________________________________________________________


Test_comments_slash_star = """class Main {
    public static void main(String args[]){
        /* Ce commenaire est invalide 
    }
}

""" # pas de fermeture du commentaire 
#______________________________________________________________________________________


Test_comments_slash_star_nested = """class Main {
    public static void main(String args[]){
        /* ce commentaire n'est /* pas valide */ */
    }
}

""" # imbrication de commentaire
#______________________________________________________________________________________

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
    void display() {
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
    void Test(int x, int y) {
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
        for (x ; x = x +1 ; x < 10) ;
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


Test_cast = """class Main {
    public static void main(String args[]) {
        int x;
        (bool) x;
    }
}
"""

#________________________________________________________________________________________

Test_comments_double_slash_main_method = """class Main {
    public static void main(String args[]) {
        // Ce commentaire est valide 
    }
}
""" # Valid

#______________________________________________________________________________________

Test_comments_double_slash_main_class = """class Main {
    // Ce commentaire est valide
    public static void main(String args[]) {
        
    }
}
""" # Valid

#______________________________________________________________________________________


Test_comments_double_slash_end_valid = """class Main {
    public static void main(String args[]) {
        
    }
}     // Ce commentaire est valide

""" # Valid

#______________________________________________________________________________________

Test_comments_slash_star_valid = """class Main {
    public static void main(String args[]) {
        
    }
}     /* Ce commentaire est valide */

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
    int #;
}
class Main {
    public static void main(String args[]) {
    ;    
    }
}
"""

success = [ [Test_valid_main_decl, "Déclaration de la 'main class' "],
            [Test_valid_class_decl, "Déclaration d'une classe "], 
            [Test_valid_class_extends_decl, "Déclaration d'une classe avec héritage"], 
            [Test_valid_method, "Déclaration d'une méthode"],
            [Test_valid_constructor_without_params, "Déclaration d'un constructeur sans paramètre"],
            [Test_valid_constructor_with_params, "Déclaration d'un constructeur avec paramètres"],
            [Test_valid_attribute_declaration, "Déclaration d'un attribut"],
            [Test_valid_variable_declaration, "Déclaration d'une variable"],
            [Test_valid_assignment, "Assignation d'une variable"],
            [Test_valid_decl_and_assign, "Déclaration puis assignement d'une variable"],
            [Test_valid_if_statement, "Instruction conditionnel 'If'"],
            [Test_valid_if_else_statement, "Instruction conditionnel 'If-Else'"],
            [Test_valid_loop, "Boucle"],
            [Test_valid_no_arg_loop, "Boucle sans argument"],
            [Test_valid_return_statement, "Retour d'une valeur"],
            [Test_valid_expressions, "Test de plusieurs expressions "],
            [Test_cast, "Cast d'une expression"],
            [Test_comments_double_slash_main_class, "Test commentaire 1"],
            [Test_comments_double_slash_main_method, "Test commentaire 2"],
            [Test_comments_double_slash_end_valid, "Test commentaire 3"],
            [Test_comments_slash_star_valid, "Test commentaire 4"]
        ]
        
 
errors = [  [Test_empty_file, "document vide"],
            [Test_file_no_class, "Pas de déclaration de classe"],
            [Test_main_missing_keyword_decl, "Mot-clé manquant lors de la déclaration de la classe principale "],
            [Test_duplicate_main_decl, "Double déclaration de la classe principale"],
            [Test_class_decl_after_main, "Déclaration d'une classe après la classe principale "],
            [Test_only_class_decl, "Classe principale non déclarée"],
            [Test_method_no_parentheses, "Déclaration d'une méthode sans parenthèse"],
            [Test_method_no_body, "Déclaration d'une méthode sans corp"],
            [Test_class_extends_no_classname, "Déclaration d'héritage vide"],
            [Test_comments_slash_star, "Commentaire /* non fermé"],
            [Test_comments_double_slash, "Commentaire // débordant sur la ligne d'en dessous"],
            [Test_comments_slash_star_nested, "Commentaire /* */ imbriqué"],
            [Test_missing_semicolon, "Manque de point-virgule après déclaration de variable"],
            [Test_double_errors, "Deux erreurs de reconnaissance "],
            [Test_triple_errors, "Triple erreur de reconnaissance "],
            [Test_panic_mode, "Montre que, à cause du mode panique, lorsqu'il y a deux erreurs dans la même règle, la seconde ne peut pas être détectée "],
            [Test_lexer_errors, "Erreur de lexer, token qui n'existe pas "]
        ]


def test_success():
    
    print("Choisissez un test à effectuer (entrez 0 pour tous):")
    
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
        
    print("Choisissez un test à effectuer (entrez 0 pour tous):")
    
    for i in range(len(errors)):
        print("[" + str(i + 1) + "] + : " + errors[i][1])
    input_index = int(input())
    text_to_parse = []
    if input_index == 0:
        for test in errors:
            text_to_parse.append(test[0])
        return text_to_parse
    else:
        return [errors[input_index - 1][0]]
    
    
def grammar_exemple():
    print("Test d'un programme complet : ")
    print(Test_all_grammar)
    return Test_all_grammar