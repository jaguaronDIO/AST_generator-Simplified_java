from graphviz import Digraph
from ast_nodes import ASTNode

# Généré par IA ###################################################################""

def ast_to_dot(ast, filename="ast"):
    dot = Digraph(comment="AST")
    node_id = 0

    def add_node(node, parent_id=None):
        nonlocal node_id
        my_id = node_id
        label = type(node).__name__.removesuffix("Node")
        # Ajoute des infos utiles
        if hasattr(node, "name"):
            label += f"\\n{getattr(node, 'name')}"
        elif hasattr(node, "arg_name"):
            label += f"\\n{getattr(node, 'arg_name')}"
        elif hasattr(node, "value"):
            label += f"\\n{getattr(node, 'value')}"
        dot.node(str(my_id), label)
        if parent_id is not None:
            dot.edge(str(parent_id), str(my_id))
        node_id += 1

        # Parcours récursif des attributs de type ASTNode ou liste d'ASTNode
        for attr in vars(node).values():
            if isinstance(attr, list):
                for item in attr:
                    if isinstance(item, ASTNode):
                        add_node(item, my_id)
            elif isinstance(attr, ASTNode):
                add_node(attr, my_id)

    add_node(ast)
    dot.render(filename, view=True, format="pdf")
#####################################################################################