# Fichier pour définir les classes des noeuds de l'AST

# Comme en TD où on a transformé les règles en arbre

class AstNode:
    """Classe de base pour tous les noeuds de l'AST."""
    pass

class AssignmentNode(AstNode):
    """noeud pour une affectation (ex: a = b)."""
    def __init__(self, left, right):
        self.left = left
        self.right = right
    
    def __repr__(self):
        return f"Assignment({self.left} = {self.right})"

class VariableNode(AstNode):
    """noeud pour un identifiant de variable (ex: a)."""
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Var({self.name})"

class PointerNode(AstNode):
    """noeud pour un déréférencement de pointeur (ex: *a)."""
    def __init__(self, expression):
        self.expression = expression

    def __repr__(self):
        return f"Pointer(*{self.expression})"