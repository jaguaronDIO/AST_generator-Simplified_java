from graphviz import Digraph
from ast_nodes import *
import subprocess
import platform
import os

def ast_to_graph(ast, filename="ast_example"):
    """
    Permet de créer un PDF avec l'AST
    
    ast : un arbre AST
    filename : nom du fichier de sortie
    """
    # Utilisation de la bibliothèque graphviz
    graph = Digraph(comment="AST")
    graph.attr(rankdir='TB')  # Top to Bottom (arbre vertical)

    # Personnalisation des noeuds
    graph.attr('node', shape='box', style='rounded,filled', fillcolor='green')
    
    node_id = 0  # identifiant unique pour chaque noeud

    def add_node(node, parent_id=None):
        nonlocal node_id
        current_id = node_id
        node_id += 1

        if node is None:
            # ajouter un noeud rouge pour indiquer une erreur
            graph.node(str(current_id), "Error", fillcolor='red')
            if parent_id is not None:
                graph.edge(str(parent_id), str(current_id))
            return
        
        # Création du label (parent)
        label = type(node).__name__.removesuffix("Node")  # Label par défaut
        
        if isinstance(node, FileNode):
            label = "FILE"
            
        elif isinstance(node, ClassNode):
            label = f"Class\\n{node.name}"
            
        elif isinstance(node, FieldDeclNode):
            label = "VAR"
            
        elif isinstance(node, MethodNode):
            label = "METHOD"
            
        elif isinstance(node, ConstructorNode):
            label = "CONSTRUCTOR"
            
        elif isinstance(node, ParamNode):
            label = "PARAM"
            
        elif isinstance(node, MainClassNode):
            label = f"MainClass"
            
        elif isinstance(node, VarDeclStmtNode):
            label = "INIT"
            
        elif isinstance(node, ReturnStmtNode):
            label = "RETURN"
            
        elif isinstance(node, IfStmtNode):
            label = "IF"
            
        elif isinstance(node, ForStmtNode):
            label = "FOR"
            
        elif isinstance(node, BlockStmtNode):
            label = f"BLOCK"
            
        elif isinstance(node, ExprStmtNode):
            label = "EXPRESSION"
            
        elif isinstance(node, EmptyStmtNode):
            label = "Empty"
            
        elif isinstance(node, AssignExprNode):
            label = "ASSIGN"
            
        elif isinstance(node, BinaryExprNode):
            label = f"{node.op}"
            
        elif isinstance(node, UnaryExprNode):
            label = f"{node.op}"
            
        elif isinstance(node, CastExprNode):
            label = f"CAST"
            
        elif isinstance(node, FieldAccessNode):
            label = f"FIELDACCESS\\n{node.name}"
            
        elif isinstance(node, MethodCallNode):
            label = f"METHODCALL\\n{node.name}"
            
        elif isinstance(node, CallExprNode):
            label = "CALL"
            
        elif isinstance(node, NewExprNode):
            label = f"NEW\\n{node.class_name}"
            
        elif isinstance(node, IdentExprNode):
            label = f"{node.name}"
            
        elif isinstance(node, ThisExprNode):
            label = "This"
            
        elif isinstance(node, NullLiteralNode):
            label = "Null"
            
        elif isinstance(node, IntLiteralNode):
            label = f"Int\\n{node.value}"
            
        elif isinstance(node, StringLiteralNode):
            label = f"String\\n{node.value}"
            
        elif isinstance(node, BoolLiteralNode):
            label = "Bool\\n" + ("true" if node.value else "false")
        
        # Ajout du noeud parent avec son label
        graph.node(str(current_id), label)
        if parent_id is not None:  # tracer l'arête (vers le parent)
            graph.edge(str(parent_id), str(current_id))
        
        # ----------------------------------------------------

        # Traitement des enfants :
        # Traitement afin d'avoir une représentation graphique identique à celle fait en TD
        # FieldDeclNode (ajoute des 2 noeuds enfants pour le type et le nom)
        if isinstance(node, FieldDeclNode):
            type_id = node_id
            node_id += 1
            graph.node(str(type_id), f"{node.type_name}")
            graph.edge(str(current_id), str(type_id))
            
            name_id = node_id
            node_id += 1
            graph.node(str(name_id), f"{node.name}")
            graph.edge(str(current_id), str(name_id))
            return
        
        # ClassNode
        if isinstance(node, ClassNode):
            if node.parent:  # création du noeud "extends"
                extends_id = node_id
                node_id += 1
                graph.node(str(extends_id), "EXTENDS")
                graph.edge(str(current_id), str(extends_id))
                
                parent_name_id = node_id
                node_id += 1
                graph.node(str(parent_name_id), node.parent)
                graph.edge(str(extends_id), str(parent_name_id))
            
            # Séparer les attributs, constructeurs et méthodes
            fields = [d for d in node.declarations if isinstance(d, FieldDeclNode)]
            constructors = [d for d in node.declarations if isinstance(d, ConstructorNode)]
            methods = [d for d in node.declarations if isinstance(d, MethodNode)]
            
            # Créer un unique noeud ATTRS si des attributs existent
            if fields:
                attrs_id = node_id
                node_id += 1
                graph.node(str(attrs_id), "ATTRS")
                graph.edge(str(current_id), str(attrs_id))
                
                # Ajouter tous les attributs sous ce noeud ATTRS
                for field in fields:
                    add_node(field, attrs_id)
            
            # Créer un unique noeud CONSTS si des constructeurs existent
            if constructors:
                consts_id = node_id
                node_id += 1
                graph.node(str(consts_id), "CONSTRUCTORS")
                graph.edge(str(current_id), str(consts_id))
                
                # Ajouter tous les constructeurs sous ce noeud CONSTS
                for constructor in constructors:
                    add_node(constructor, consts_id)
            
            # Créer un unique noeud METHODS si des méthodes existent
            if methods:
                methods_id = node_id
                node_id += 1
                graph.node(str(methods_id), "METHODS")
                graph.edge(str(current_id), str(methods_id))
                
                # Ajouter toutes les méthodes sous ce noeud METHODS
                for method in methods:
                    add_node(method, methods_id)
            
            return
        
        # ConstructorNode
        if isinstance(node, ConstructorNode):          
            params = node.params
            body = node.body
            # Créer un unique noeud PARAMS si des paramètres existent
            if params:
                params_id = node_id
                node_id += 1
                graph.node(str(params_id), "PARAMS")
                graph.edge(str(current_id), str(params_id))
                
                # Ajouter tous les paramètres sous ce noeud PARAMS
                for p in params:
                    add_node(p, params_id)
            
            # Créer un unique noeud BODY si un corps existe
            if body:
                body_id = node_id
                node_id += 1
                graph.node(str(body_id), "BODY")
                graph.edge(str(current_id), str(body_id))
                
                # Ajouter tous les paramètres sous ce noeud PARAMS
                for stmt in body:
                    add_node(stmt, body_id)
            
            return
        
        # MethodNode
        if isinstance(node, MethodNode):
            name = node.name
            return_type = node.return_type        
            params = node.params
            body = node.body

            # Créer un noeud pour le type de retour
            return_type_id = node_id
            node_id += 1
            graph.node(str(return_type_id), f"{return_type}")
            graph.edge(str(current_id), str(return_type_id))

            # Créer un noeud pour le nom de la méthode
            name_id = node_id
            node_id += 1
            graph.node(str(name_id), f"{name}")
            graph.edge(str(current_id), str(name_id))

            # Créer un unique noeud PARAMS si des paramètres existent
            if params:
                params_id = node_id
                node_id += 1
                graph.node(str(params_id), "PARAMS")
                graph.edge(str(current_id), str(params_id))
                
                # Ajouter tous les paramètres sous ce noeud PARAMS
                for p in params:
                    add_node(p, params_id)
            
            # Créer un unique noeud BODY si un corps existe
            if body:
                body_id = node_id
                node_id += 1
                graph.node(str(body_id), "BODY")
                graph.edge(str(current_id), str(body_id))
                
                # Ajouter tous les paramètres sous ce noeud PARAMS
                for stmt in body:
                    add_node(stmt, body_id)
            
            return

        # ParamNode
        if isinstance(node, ParamNode):
            type_id = node_id
            node_id += 1
            graph.node(str(type_id), f"{node.type_name}")
            graph.edge(str(current_id), str(type_id))
            
            name_id = node_id
            node_id += 1
            graph.node(str(name_id), f"{node.name}")
            graph.edge(str(current_id), str(name_id))
            return
        
        # MainClassNode
        if isinstance(node, MainClassNode):
            param_id = node_id
            node_id += 1
            graph.node(str(param_id), "PARAM")
            graph.edge(str(current_id), str(param_id))

            arg_id = node_id
            node_id += 1
            graph.node(str(arg_id), f"{node.arg_name}")
            graph.edge(str(param_id), str(arg_id))
            
            body_id = node_id
            node_id += 1
            graph.node(str(body_id), "BODY")
            graph.edge(str(current_id), str(body_id))
            
            for stmt in node.body:
                add_node(stmt, body_id)
            return
        
        # CastExprNode
        if isinstance(node, CastExprNode):
            type_id = node_id
            node_id += 1
            graph.node(str(type_id), f"{node.type_name}")
            graph.edge(str(current_id), str(type_id))
            
        
        # VarDeclStmtNode
        if isinstance(node, VarDeclStmtNode):
            type_id = node_id
            node_id += 1
            graph.node(str(type_id), f"{node.type_name}")
            graph.edge(str(current_id), str(type_id))
            
            name_id = node_id
            node_id += 1
            graph.node(str(name_id), f"{node.name}")
            graph.edge(str(current_id), str(name_id))
            
            if node.init:
                init_id = node_id
                node_id += 1
                graph.node(str(init_id), "INIT")
                graph.edge(str(current_id), str(init_id))
                add_node(node.init, init_id)
            return
        
        # IfStmtNode
        if isinstance(node, IfStmtNode):
            # Condition
            cond_id = node_id
            node_id += 1
            graph.node(str(cond_id), "CONDITION")
            graph.edge(str(current_id), str(cond_id))
            add_node(node.condition, cond_id)
            
            # Then
            then_id = node_id
            node_id += 1
            graph.node(str(then_id), "THEN")
            graph.edge(str(current_id), str(then_id))
            add_node(node.then_branch, then_id)
            
            # Else (optionnel)
            if node.else_branch:
                else_id = node_id
                node_id += 1
                graph.node(str(else_id), "ELSE")
                graph.edge(str(current_id), str(else_id))
                add_node(node.else_branch, else_id)
            return
        
        # ForStmtNode
        if isinstance(node, ForStmtNode):
            # Init
            if node.init:
                init_id = node_id
                node_id += 1
                graph.node(str(init_id), "INIT")
                graph.edge(str(current_id), str(init_id))
                add_node(node.init, init_id)
            
            # Condition
            if node.condition:
                cond_id = node_id
                node_id += 1
                graph.node(str(cond_id), "CONDITION")
                graph.edge(str(current_id), str(cond_id))
                add_node(node.condition, cond_id)
            
            # Update
            if node.update:
                update_id = node_id
                node_id += 1
                graph.node(str(update_id), "UPDATE")
                graph.edge(str(current_id), str(update_id))
                add_node(node.update, update_id)
            
            # Body
            body_id = node_id
            node_id += 1
            graph.node(str(body_id), "BODY")
            graph.edge(str(current_id), str(body_id))
            add_node(node.body, body_id)
            return
        
        # ----------------------------------------------------

        # Traitement par défaut des enfants : parcours des attributs
        for attr in vars(node).values():
            if isinstance(attr, list):
                for item in attr:
                    # si None, c'est que c'est une erreur dans l'AST (affichée)
                    if isinstance(item, ASTNode) or item is None:
                        add_node(item, current_id)
            elif isinstance(attr, ASTNode):
                add_node(attr, current_id)





    add_node(ast)
    BASE_dir = os.path.dirname(__file__)
    filepath = os.path.join(BASE_dir, "Outputs", filename)
    output_path = graph.render(filepath, view=True, format="pdf")
    print(f"AST généré : {output_path}")
