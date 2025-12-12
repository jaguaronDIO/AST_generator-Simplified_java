from typing import List, Optional, Any

class ASTNode:
    """Classe de base pour tous les noeuds de l'AST"""
    pass

class FileNode(ASTNode):
    """Représente un fichier : class* class_Main"""
    def __init__(self, classes: List['ClassNode'], main_class: 'MainClassNode'):
        self.classes = classes
        self.main_class = main_class
    
    # __repr__ sert pour print le noeud, mais on fera un affichage avec graphviz ailleurs
    def __repr__(self):
        return f"File(classes={self.classes}, main={self.main_class})"

class ClassNode(ASTNode):
    """Représente une classe : 'class' IDENT ('extends' IDENT)? '{' decl* '}'"""
    def __init__(self, name: str, parent: Optional[str], declarations: List['DeclNode']):
        self.name = name
        self.parent = parent  # None si pas de parent (pas de extends)
        self.declarations = declarations
    
    def __repr__(self):
        return f"Class(name={self.name}, parent={self.parent}, decls={self.declarations})"

class DeclNode(ASTNode):
    """Représente un noeud de base pour une déclaration"""
    pass

class FieldDeclNode(DeclNode):
    """Représente un champ : type IDENT ';'"""
    def __init__(self, type_name: str, name: str):
        self.type_name = type_name
        self.name = name
    
    def __repr__(self):
        return f"Declaration(type={self.type_name}, name={self.name})"

class MethodNode(DeclNode):
    """Représente une méthode : (type | 'void') IDENT '(' params? ')' '{' stmt* '}'"""
    def __init__(self, return_type: str, name: str, params: List['ParamNode'], body: List['StmtNode']):
        self.return_type = return_type
        self.name = name
        self.params = params
        self.body = body
    
    def __repr__(self):
        return f"Method(ret={self.return_type}, name={self.name}, params={self.params}, body={self.body})"

class ConstructorNode(DeclNode):
    """Représente un constructeur : IDENT '(' params? ')' '{' stmt* '}'"""
    def __init__(self, name: str, params: List['ParamNode'], body: List['StmtNode']):
        self.name = name
        self.params = params
        self.body = body
    
    def __repr__(self):
        return f"Constructor(name={self.name}, params={self.params}, body={self.body})"

class ParamNode(ASTNode):
    """Représente un paramètre : type IDENT"""
    def __init__(self, type_name: str, name: str):
        self.type_name = type_name
        self.name = name
    
    def __repr__(self):
        return f"Param(type={self.type_name,}, name={self.name})"

class MainClassNode(ASTNode):
    """Représente la classe Main : 'class' 'Main' '{' 'public' 'static' 'void' 'main' '(' 'String' IDENT '[' ']' ')' '{' stmt* '}' '}'"""
    def __init__(self, arg_name: str, body: List['StmtNode']):
        self.arg_name = arg_name  # IDENT
        self.body = body
    
    def __repr__(self):
        return f"MainClass(arg={self.arg_name}, body={self.body})"

# Expressions
class ExprNode(ASTNode):
    """Représente un noeud de base pour une expression"""
    pass

class AssignExprNode(ExprNode):
    """expr '=' expr"""
    def __init__(self, var: ExprNode, value: ExprNode):
        self.var = var
        self.value = value

    def __repr__(self):
        return f"ASSIGN({self.var} = {self.value})"

class BinaryExprNode(ExprNode):
    """expr op expr (orExpr, andExpr, eqExpr, relExpr, addExpr, multExpr)"""
    def __init__(self, op: str, left: ExprNode, right: ExprNode):
        self.op = op
        self.left = left
        self.right = right

    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"

class UnaryExprNode(ExprNode):
    """op expr"""
    def __init__(self, op: str, expr: ExprNode):
        self.op = op
        self.expr = expr

    def __repr__(self):
        return f"({self.op}{self.expr})"

class CastExprNode(ExprNode):
    """'(' type ')' expr"""
    def __init__(self, type_name: str, expr: ExprNode):
        self.type_name = type_name
        self.expr = expr

    def __repr__(self):
        return f"(({self.type_name}) {self.expr})"

class FieldAccessNode(ExprNode):
    """expr '.' IDENT"""
    def __init__(self, obj: ExprNode, name: str):
        self.obj = obj
        self.name = name

    def __repr__(self):
        return f"{self.obj}.{self.name}"

class MethodCallNode(ExprNode):
    """expr '.' IDENT '(' args? ')'"""
    def __init__(self, obj: ExprNode, name: str, args: List[ExprNode]):
        self.obj = obj
        self.name = name
        self.args = args

    def __repr__(self):
        # Convertir chaque argument en chaîne de caractères
        args_str = map(str, self.args)
        # Joindre les arguments avec des virgules
        args_joined = ', '.join(args_str)
        return f"{self.obj}.{self.name}({args_joined})"
# ---

class CallExprNode(ExprNode):
    """IDENT '(' args? ')'"""
    def __init__(self, callee: ExprNode, args: List[ExprNode]):
        self.callee = callee
        self.args = args

    def __repr__(self):
        args_str = map(str, self.args)
        args_joined = ', '.join(args_str)
        return f"{self.callee}({args_joined})"

class NewExprNode(ExprNode):
    """'new' IDENT '(' args? ')'"""
    def __init__(self, class_name: str, args: List[ExprNode]):
        self.class_name = class_name
        self.args = args

    def __repr__(self):
        args_str = map(str, self.args)
        args_joined = ', '.join(args_str)
        return f"new {self.class_name}({args_joined})"

class IdentExprNode(ExprNode):
    """IDENT"""
    def __init__(self, name: str):
        self.name = name
    
    def __repr__(self):
        return self.name

class ThisExprNode(ExprNode):
    """'this'"""
    def __repr__(self):
        return "this"

class NullLiteralNode(ExprNode):
    """'null'"""
    def __repr__(self):
        return "null"

class IntLiteralNode(ExprNode):
    """INTEGER"""
    def __init__(self, value: int):
        self.value = value

    def __repr__(self):
        return str(self.value)

class StringLiteralNode(ExprNode):
    """STRING"""
    def __init__(self, value: str):
        self.value = value

    def __repr__(self):
        return f"\"{self.value}\""

class BoolLiteralNode(ExprNode):
    """'true' | 'false'"""
    def __init__(self, value: bool):
        self.value = value

    def __repr__(self):
        return "true" if self.value else "false"
    

# Instructions
class StmtNode(ASTNode):
    """Représente un noeud de base pour une instruction"""
    pass

class EmptyStmtNode(StmtNode):
    """';'"""
    def __repr__(self):
        return "Empty"

class ExprStmtNode(StmtNode):
    """expr ';'"""
    def __init__(self, expr: 'ExprNode'):
        self.expr = expr

    def __repr__(self):
        return f"Expr({self.expr})"

class VarDeclStmtNode(StmtNode):
    """type IDENT ('=' expr)? ';'"""
    def __init__(self, type_name: str, name: str, init: Optional['ExprNode'] = None):
        self.type_name = type_name
        self.name = name
        self.init = init

    def __repr__(self):
        return f"DeclarationVar(type={self.type_name}, name={self.name}, init={self.init})"

class IfStmtNode(StmtNode):
    """'if' '(' expr ')' stmt ('else' stmt)?"""
    def __init__(self, condition: 'ExprNode', then_branch: 'StmtNode', else_branch: Optional['StmtNode'] = None):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch

    def __repr__(self):
        return f"IF(cond={self.condition}, then={self.then_branch}, else={self.else_branch})"

class ForStmtNode(StmtNode):
    """'for' '(' (type IDENT '=' expr | ';') expr? ';' expr? ')' stmt"""
    def __init__(self, init: Optional['ExprNode'], condition: Optional['ExprNode'], update: Optional['ExprNode'], body: 'StmtNode'):
        self.init = init
        self.condition = condition
        self.update = update
        self.body = body

    def __repr__(self):
        return f"FOR(init={self.init}, cond={self.condition}, update={self.update}, body={self.body})"

class BlockStmtNode(StmtNode):
    """'{' stmt* '}'"""
    def __init__(self, statements: List['StmtNode']):
        self.statements = statements

    def __repr__(self):
        return f"BLOCK(n={len(self.statements)})"

class ReturnStmtNode(StmtNode):
    """'return' expr? ';'"""
    def __init__(self, expr: Optional['ExprNode']):
        self.expr = expr
        
    def __repr__(self):
        return f"RETURN({self.expr})"
