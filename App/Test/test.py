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

Test_main_valid_decl = """class Main {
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

Test_valid_class_extends = """class Test extends Base {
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

