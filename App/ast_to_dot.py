from graphviz import Digraph
from ast_nodes import *

def ast_to_dot(ast, filename="ast"):
    # Utilisation de la bibliothèque graphviz
    dot = Digraph(comment="AST")
    dot.attr(rankdir='TB')  # Top to Bottom

    # Personnalisation des noeuds
    dot.attr('node', shape='box', style='rounded,filled', fillcolor='lightblue')
    
    node_id = 0
    def format_label(node):
        # Base par défaut
        base = type(node).__name__.removesuffix("Node")

        if isinstance(node, FileNode):
            base = "File"

        elif isinstance(node, ClassNode):
            ext = f" extends {node.parent}" if node.parent else ""
            base = f"Class\\n{node.name}{ext}"

        elif isinstance(node, FieldDeclNode):
            base = f"{node.type_name}\\n {node.name}"

        elif isinstance(node, MethodNode):
            params = ", ".join(f"{p.type_name} {p.name}" for p in node.params)
            base = f"Methode\\n{node.return_type} {node.name}({params})"

        elif isinstance(node, ConstructorNode):
            params = ", ".join(f"{p.type_name} {p.name}" for p in node.params)
            base = f"Constructeur\\n{node.name}({params})"
        elif isinstance(node, ParamNode):
            base = f"Param\\n{node.type_name} {node.name}"

        elif isinstance(node, MainClassNode):
            base = f"MainClass\\n{node.arg_name}"

        elif isinstance(node, VarDeclStmtNode):
            init = f" = {node.init}" if node.init else ""
            base = f"VarDecl\\n{node.type_name} {node.name}{init}"

        elif isinstance(node, ReturnStmtNode):
            base = "Return"

        elif isinstance(node, IfStmtNode):
            base = f"If"

        elif isinstance(node, ForStmtNode):
            base = "For"

        elif isinstance(node, BlockStmtNode):
            base = f"Block\\n{len(node.statements)} stmt(s)"

        elif isinstance(node, ExprStmtNode):
            base = f"Expression"

        elif isinstance(node, EmptyStmtNode):
            base = "Empty"

        elif isinstance(node, AssignExprNode):
            base = "Assign"

        elif isinstance(node, BinaryExprNode):
            base = f"Binary\\n{node.op}"

        elif isinstance(node, UnaryExprNode):
            base = f"Unary\\n{node.op}"

        elif isinstance(node, CastExprNode):
            base = f"Cast\\n({node.type_name})"

        elif isinstance(node, FieldAccessNode):
            base = f"FieldAccess\\n{node.name}"

        elif isinstance(node, MethodCallNode):
            base = f"MethodCall\\n{node.name}"

        elif isinstance(node, CallExprNode):
            base = "Call"

        elif isinstance(node, NewExprNode):
            base = f"New\\n{node.class_name}"

        elif isinstance(node, IdentExprNode):
            base = f"Ident\\n{node.name}"

        elif isinstance(node, ThisExprNode):
            base = "This"

        elif isinstance(node, NullLiteralNode):
            base = "Null"

        elif isinstance(node, IntLiteralNode):
            base = f"Int\\n{node.value}"

        elif isinstance(node, StringLiteralNode):
            base = f"String\\n{node.value}"

        elif isinstance(node, BoolLiteralNode):
            base = "Bool\\n" + ("true" if node.value else "false")

        return base

    def add_node(node, parent_id=None):
        nonlocal node_id
        current_id = node_id
        label = format_label(node)
        dot.node(str(current_id), label)
        if parent_id is not None:  # si il y a un parent, on trace une arête
            dot.edge(str(parent_id), str(current_id))
        node_id += 1

        # Cas spécial If pour nommer les branches
        if isinstance(node, IfStmtNode):
            # Condition
            cond_label_id = node_id
            dot.node(str(cond_label_id), "Condition")
            dot.edge(str(current_id), str(cond_label_id))
            node_id += 1
            add_node(node.condition, cond_label_id)
            # Then
            then_label_id = node_id
            dot.node(str(then_label_id), "Then")
            dot.edge(str(current_id), str(then_label_id))
            node_id += 1
            add_node(node.then_branch, then_label_id)
            # Else (optionnel)
            if node.else_branch:
                else_label_id = node_id
                dot.node(str(else_label_id), "Else")
                dot.edge(str(current_id), str(else_label_id))
                node_id += 1
                add_node(node.else_branch, else_label_id)
            return


        # parcours des attributs de l'AST
        for attr in vars(node).values():
            if isinstance(attr, list): # si c'est une liste
                for item in attr:
                    if isinstance(item, ASTNode):
                        add_node(item, current_id)
            elif isinstance(attr, ASTNode):  # si c'est un noeud
                add_node(attr, current_id)

    add_node(ast)
    dot.render(filename, view=True, format="pdf")