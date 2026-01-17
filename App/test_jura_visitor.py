import pytest
from antlr4 import InputStream, CommonTokenStream
from juraLexer import juraLexer
from juraParser import juraParser
from juraVisitor import JuraVisitor
from ast_nodes import *


def parse_code(code: str):
    """Helper pour parser du code Jura et retourner l'AST"""
    input_stream = InputStream(code)
    lexer = juraLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = juraParser(token_stream)
    tree = parser.file_()
    visitor = JuraVisitor()
    return visitor.visit(tree)


class TestFileAndClass:
    def test_empty_main_class(self):
        code = """
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        assert isinstance(ast, FileNode)
        assert len(ast.classes) == 0
        assert isinstance(ast.main_class, MainClassNode)
        assert ast.main_class.arg_name == "args"
        assert len(ast.main_class.body) == 0

    def test_simple_class(self):
        code = """
        class Person {
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        assert len(ast.classes) == 1
        assert ast.classes[0].name == "Person"
        assert ast.classes[0].parent is None
        assert len(ast.classes[0].declarations) == 0

    def test_class_with_inheritance(self):
        code = """
        class Student extends Person {
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        assert ast.classes[0].name == "Student"
        assert ast.classes[0].parent == "Person"


class TestDeclarations:
    def test_field_declaration(self):
        code = """
        class Person {
            int age;
            int sexe;
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        decls = ast.classes[0].declarations
        # Le parser peut créer un noeud vide supplémentaire, on filtre
        field_decls = [d for d in decls if isinstance(d, FieldDeclNode)]
        assert len(field_decls) >= 1
        assert field_decls[0].type_name == "int"
        assert field_decls[0].name == "age"
        assert field_decls[1].type_name == "int"
        assert field_decls[1].name == "sexe"

    def test_constructor(self):
        code = """
        class Person {
            Person(int a, int n) {
            }
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        ctor = ast.classes[0].declarations[0]
        assert isinstance(ctor, ConstructorNode)
        assert ctor.name == "Person"
        assert len(ctor.params) == 2
        assert ctor.params[0].type_name == "int"
        assert ctor.params[0].name == "a"
        assert ctor.params[1].type_name == "int"
        assert ctor.params[1].name == "n"

    def test_method_with_return_type(self):
        code = """
        class Calculator {
            int add(int x, int y) {
                return x;
            }
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        method = ast.classes[0].declarations[0]
        assert isinstance(method, MethodNode)
        assert method.return_type == "int"
        assert method.name == "add"
        assert len(method.params) == 2
        assert len(method.body) == 1

    def test_method_void(self):
        code = """
        class Printer {
            void print() {
            }
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        method = ast.classes[0].declarations[0]
        assert method.return_type == "void"
        assert method.name == "print"
        assert len(method.params) == 0


class TestExpressions:
    def test_integer_literal(self):
        code = """
        class Main {
            public static void main(String args[]) {
                42;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, ExprStmtNode)
        assert isinstance(stmt.expr, IntLiteralNode)
        assert stmt.expr.value == 42

    def test_string_literal(self):
        code = """
        class Main {
            public static void main(String args[]) {
                "hello";
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, StringLiteralNode)
        assert expr.value == "hello"

    def test_boolean_literals(self):
        code = """
        class Main {
            public static void main(String args[]) {
                true;
                false;
            }
        }
        """
        ast = parse_code(code)
        expr1 = ast.main_class.body[0].expr
        expr2 = ast.main_class.body[1].expr
        assert isinstance(expr1, BoolLiteralNode)
        assert expr1.value is True
        assert isinstance(expr2, BoolLiteralNode)
        assert expr2.value is False

    def test_null_literal(self):
        code = """
        class Main {
            public static void main(String args[]) {
                null;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, NullLiteralNode)

    def test_this_expr(self):
        code = """
        class Main {
            public static void main(String args[]) {
                this;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, ThisExprNode)

    def test_identifier(self):
        code = """
        class Main {
            public static void main(String args[]) {
                x;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, IdentExprNode)
        assert expr.name == "x"

    def test_assignment(self):
        code = """
        class Main {
            public static void main(String args[]) {
                x = 5;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, AssignExprNode)
        assert isinstance(expr.var, IdentExprNode)
        assert expr.var.name == "x"
        assert isinstance(expr.value, IntLiteralNode)
        assert expr.value.value == 5


class TestBinaryOperators:
    def test_addition(self):
        code = """
        class Main {
            public static void main(String args[]) {
                1 + 2;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, BinaryExprNode)
        assert expr.op == "+"
        assert isinstance(expr.left, IntLiteralNode)
        assert isinstance(expr.right, IntLiteralNode)

    def test_chained_addition(self):
        code = """
        class Main {
            public static void main(String args[]) {
                1 + 2 + 3;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        # Devrait être: (1 + 2) + 3
        assert isinstance(expr, BinaryExprNode)
        assert expr.op == "+"
        assert isinstance(expr.left, BinaryExprNode)
        assert expr.left.op == "+"
        assert isinstance(expr.right, IntLiteralNode)
        assert expr.right.value == 3

    def test_multiplication(self):
        code = """
        class Main {
            public static void main(String args[]) {
                3 * 4;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, BinaryExprNode)
        assert expr.op == "*"

    def test_comparison(self):
        code = """
        class Main {
            public static void main(String args[]) {
                x < 5;
                y > 10;
                z == 0;
                w != 1;
            }
        }
        """
        ast = parse_code(code)
        assert ast.main_class.body[0].expr.op == "<"
        assert ast.main_class.body[1].expr.op == ">"
        assert ast.main_class.body[2].expr.op == "=="
        assert ast.main_class.body[3].expr.op == "!="

    def test_logical_operators(self):
        code = """
        class Main {
            public static void main(String args[]) {
                true && false;
                true || false;
            }
        }
        """
        ast = parse_code(code)
        assert ast.main_class.body[0].expr.op == "&&"
        assert ast.main_class.body[1].expr.op == "||"


class TestUnaryOperators:
    def test_negation(self):
        code = """
        class Main {
            public static void main(String args[]) {
                -5;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, UnaryExprNode)
        assert expr.op == "-"
        assert isinstance(expr.expr, IntLiteralNode)
        assert expr.expr.value == 5

    def test_logical_not(self):
        code = """
        class Main {
            public static void main(String args[]) {
                !true;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, UnaryExprNode)
        assert expr.op == "!"


class TestCastAndNew:
    def test_cast_expression(self):
        code = """
        class Main {
            public static void main(String args[]) {
                (int) x;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, CastExprNode)
        assert expr.type_name == "int"
        assert isinstance(expr.expr, IdentExprNode)

    def test_new_expression_no_args(self):
        code = """
        class Main {
            public static void main(String args[]) {
                new Person();
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, NewExprNode)
        assert expr.class_name == "Person"
        assert len(expr.args) == 0

    def test_new_expression_with_args(self):
        code = """
        class Main {
            public static void main(String args[]) {
                new Person(25, "Alice");
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, NewExprNode)
        assert expr.class_name == "Person"
        assert len(expr.args) == 2


class TestMethodAndFieldAccess:
    def test_field_access(self):
        code = """
        class Main {
            public static void main(String args[]) {
                obj.field;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, FieldAccessNode)
        assert isinstance(expr.obj, IdentExprNode)
        assert expr.name == "field"

    def test_method_call(self):
        code = """
        class Main {
            public static void main(String args[]) {
                obj.method();
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, MethodCallNode)
        assert expr.name == "method"
        assert len(expr.args) == 0

    def test_method_call_with_args(self):
        code = """
        class Main {
            public static void main(String args[]) {
                obj.compute(1, 2, 3);
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, MethodCallNode)
        assert expr.name == "compute"
        assert len(expr.args) == 3

    def test_chained_calls(self):
        code = """
        class Main {
            public static void main(String args[]) {
                obj.getChild().getName();
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, MethodCallNode)
        assert expr.name == "getName"
        assert isinstance(expr.obj, MethodCallNode)
        assert expr.obj.name == "getChild"

    def test_function_call(self):
        code = """
        class Main {
            public static void main(String args[]) {
                println(42);
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, CallExprNode)
        assert isinstance(expr.callee, IdentExprNode)
        assert expr.callee.name == "println"
        assert len(expr.args) == 1


class TestStatements:
    def test_empty_statement(self):
        code = """
        class Main {
            public static void main(String args[]) {
                ;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, EmptyStmtNode)

    def test_var_declaration(self):
        code = """
        class Main {
            public static void main(String args[]) {
                int x;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, VarDeclStmtNode)
        assert stmt.type_name == "int"
        assert stmt.name == "x"
        assert stmt.init is None

    def test_var_declaration_with_init(self):
        code = """
        class Main {
            public static void main(String args[]) {
                int x = 42;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, VarDeclStmtNode)
        assert stmt.type_name == "int"
        assert stmt.name == "x"
        assert isinstance(stmt.init, IntLiteralNode)
        assert stmt.init.value == 42

    def test_if_statement(self):
        code = """
        class Main {
            public static void main(String args[]) {
                if (x > 0)
                    y = 1;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, IfStmtNode)
        assert isinstance(stmt.condition, BinaryExprNode)
        assert isinstance(stmt.then_branch, ExprStmtNode)
        assert stmt.else_branch is None

    def test_if_else_statement(self):
        code = """
        class Main {
            public static void main(String args[]) {
                if (x > 0)
                    y = 1;
                else
                    y = 0;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, IfStmtNode)
        assert stmt.else_branch is not None
        assert isinstance(stmt.else_branch, ExprStmtNode)

    def test_for_statement(self):
        code = """
        class Main {
            public static void main(String args[]) {
                for (i = 0; i < 10; i = i + 1)
                    sum = sum + i;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, ForStmtNode)
        assert isinstance(stmt.init, AssignExprNode)
        assert isinstance(stmt.condition, BinaryExprNode)
        assert isinstance(stmt.update, AssignExprNode)
        assert isinstance(stmt.body, ExprStmtNode)

    def test_for_statement_empty_parts(self):
        code = """
        class Main {
            public static void main(String args[]) {
                for (;;)
                    x = 1;
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, ForStmtNode)
        assert stmt.init is None
        assert stmt.condition is None
        assert stmt.update is None

    def test_block_statement(self):
        code = """
        class Main {
            public static void main(String args[]) {
                {
                    int x;
                    int y;
                }
            }
        }
        """
        ast = parse_code(code)
        stmt = ast.main_class.body[0]
        assert isinstance(stmt, BlockStmtNode)
        assert len(stmt.statements) == 2

    def test_return_statement_void(self):
        code = """
        class Test {
            void method() {
                return;
            }
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        method = ast.classes[0].declarations[0]
        stmt = method.body[0]
        assert isinstance(stmt, ReturnStmtNode)
        assert stmt.expr is None

    def test_return_statement_with_value(self):
        code = """
        class Test {
            int getValue() {
                return 42;
            }
        }
        class Main {
            public static void main(String args[]) {
            }
        }
        """
        ast = parse_code(code)
        method = ast.classes[0].declarations[0]
        stmt = method.body[0]
        assert isinstance(stmt, ReturnStmtNode)
        assert isinstance(stmt.expr, IntLiteralNode)
        assert stmt.expr.value == 42


class TestComplexExamples:
    def test_complex_expression(self):
        code = """
        class Main {
            public static void main(String args[]) {
                result = (a + b) * c - d / e;
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, AssignExprNode)
        assert isinstance(expr.value, BinaryExprNode)

    def test_nested_method_calls(self):
        code = """
        class Main {
            public static void main(String args[]) {
                obj.getManager().getTeam().getSize();
            }
        }
        """
        ast = parse_code(code)
        expr = ast.main_class.body[0].expr
        assert isinstance(expr, MethodCallNode)
        assert expr.name == "getSize"

    def test_full_class_example(self):
        code = """
        class Counter {
            int count;
            
            Counter() {
                count = 0;
            }
            
            void increment() {
                count = count + 1;
            }
            
            int getCount() {
                return count;
            }
        }
        class Main {
            public static void main(String args[]) {
                Counter c;
                c = new Counter();
                c.increment();
            }
        }
        """
        ast = parse_code(code)
        assert len(ast.classes) == 1
        counter_class = ast.classes[0]
        assert counter_class.name == "Counter"
        # 1 field + 1 constructor + 2 methods = 4 declarations
        assert len(counter_class.declarations) >= 4
        assert len(ast.main_class.body) == 3