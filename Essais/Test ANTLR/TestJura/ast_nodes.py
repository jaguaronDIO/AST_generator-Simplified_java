from typing import List, Optional, Any

class ASTNode:
    """Classe de base pour tous les nœuds de l'AST"""
    pass

class FileNode(ASTNode):
    """Représente un fichier : class* class_Main"""
    def __init__(self, classes: List['ClassNode'], main_class: 'MainClassNode'):
        self.classes = classes
        self.main_class = main_class
    
    def __repr__(self):
        return f"File(classes={self.classes}, main={self.main_class})"

class ClassNode(ASTNode):
    """Représente une classe : 'class' IDENT ('extends' IDENT)? '{' decl* '}'"""
    def __init__(self, name: str, parent: Optional[str], declarations: List['DeclNode']):
        self.name = name
        self.parent = parent  # None si pas de parent (extends)
        self.declarations = declarations
    
    def __repr__(self):
        return f"Class(name={self.name}, parent={self.parent}, decls={self.declarations})"

class DeclNode(ASTNode):
    """Classe de base pour les déclarations"""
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
    def __init__(self, return_type: Optional[str], name: str, params: List['ParamNode'], body: List['StmtNode']):
        self.return_type = return_type  # None si void
        self.name = name
        self.params = params
        self.body = body
    
    def __repr__(self):
        rt = self.return_type if self.return_type is not None else "void"
        return f"Method(ret={rt}, name={self.name}, params={self.params})"

class ConstructorNode(DeclNode):
    """Représente un constructeur : IDENT '(' params? ')' '{' stmt* '}'"""
    def __init__(self, name: str, params: List['ParamNode'], body: List['StmtNode']):
        self.name = name
        self.params = params
        self.body = body
    
    def __repr__(self):
        return f"Constructor(name={self.name}, params={self.params})"

class ParamNode(ASTNode):
    """Représente un paramètre : type IDENT"""
    def __init__(self, type_name: str, name: str):
        self.type_name = type_name
        self.name = name
    
    def __repr__(self):
        return f"Param(type={self.type_name,}, name={self.name})"

class MainClassNode(ASTNode):
    """Représente la classe Main"""
    def __init__(self, arg_name: str, body: List['StmtNode']):
        self.arg_name = arg_name  # nom du paramètre String[]
        self.body = body
    
    def __repr__(self):
        return f"MainClass(arg={self.arg_name}, body={self.body})"

# Instructions
class StmtNode(ASTNode):
    """Classe de base pour les instructions"""
    pass

class EmptyStmt(StmtNode):
    def __repr__(self):
        return "Empty"

class ExprStmt(StmtNode):
    def __init__(self, expr: 'ExprNode'):
        self.expr = expr
    def __repr__(self):
        return f"Expr({self.expr})"

class VarDeclStmt(StmtNode):
    def __init__(self, type_name: str, name: str, init: Optional['ExprNode'] = None):
        self.type_name = type_name
        self.name = name
        self.init = init
    def __repr__(self):
        return f"DeclarationVar(type={self.type_name}, name={self.name}, init={self.init})"

class IfStmt(StmtNode):
    def __init__(self, condition: 'ExprNode', then_branch: 'StmtNode', else_branch: Optional['StmtNode'] = None):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch
    def __repr__(self):
        return f"IF(cond={self.condition}, then={self.then_branch}, else={self.else_branch})"

class ForStmt(StmtNode):
    def __init__(self, init: Optional['ExprNode'], condition: Optional['ExprNode'], update: Optional['ExprNode'], body: 'StmtNode'):
        self.init = init
        self.condition = condition
        self.update = update
        self.body = body
    def __repr__(self):
        return f"FOR(init={self.init}, cond={self.condition}, update={self.update}, body={self.body})"

class BlockStmt(StmtNode):
    def __init__(self, statements: List['StmtNode']):
        self.statements = statements
    def __repr__(self):
        return f"BLOCK(n={len(self.statements)})"

class ReturnStmt(StmtNode):
    def __init__(self, expr: Optional['ExprNode']):
        self.expr = expr
    def __repr__(self):
        return f"RETURN({self.expr})"

# Expressions
class ExprNode(ASTNode):
    pass

class AssignExpr(ExprNode):
    def __init__(self, target: ExprNode, value: ExprNode):
        self.target = target
        self.value = value
    def __repr__(self):
        return f"ASSIGN({self.target} = {self.value})"

class BinaryExpr(ExprNode):
    def __init__(self, op: str, left: ExprNode, right: ExprNode):
        self.op = op
        self.left = left
        self.right = right
    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"

class UnaryExpr(ExprNode):
    def __init__(self, op: str, expr: ExprNode):
        self.op = op
        self.expr = expr
    def __repr__(self):
        return f"({self.op}{self.expr})"

class CastExpr(ExprNode):
    def __init__(self, type_name: str, expr: ExprNode):
        self.type_name = type_name
        self.expr = expr
    def __repr__(self):
        return f"(({self.type_name}) {self.expr})"

class FieldAccess(ExprNode):
    def __init__(self, obj: ExprNode, name: str):
        self.obj = obj
        self.name = name
    def __repr__(self):
        return f"{self.obj}.{self.name}"

class MethodCall(ExprNode):
    def __init__(self, obj: ExprNode, name: str, args: List[ExprNode]):
        self.obj = obj
        self.name = name
        self.args = args
    def __repr__(self):
        return f"{self.obj}.{self.name}({', '.join(map(str, self.args))})"

class CallExpr(ExprNode):
    def __init__(self, callee: ExprNode, args: List[ExprNode]):
        self.callee = callee
        self.args = args
    def __repr__(self):
        return f"{self.callee}({', '.join(map(str, self.args))})"

class NewExpr(ExprNode):
    def __init__(self, class_name: str, args: List[ExprNode]):
        self.class_name = class_name
        self.args = args
    def __repr__(self):
        return f"new {self.class_name}({', '.join(map(str, self.args))})"

class IdentExpr(ExprNode):
    def __init__(self, name: str):
        self.name = name
    def __repr__(self):
        return self.name

class ThisExpr(ExprNode):
    def __repr__(self):
        return "this"

class NullLiteral(ExprNode):
    def __repr__(self):
        return "null"

class IntLiteral(ExprNode):
    def __init__(self, value: int):
        self.value = value
    def __repr__(self):
        return str(self.value)

class StringLiteral(ExprNode):
    def __init__(self, value: str):
        self.value = value
    def __repr__(self):
        return f"\"{self.value}\""

class BoolLiteral(ExprNode):
    def __init__(self, value: bool):
        self.value = value
    def __repr__(self):
        return "true" if self.value else "false"