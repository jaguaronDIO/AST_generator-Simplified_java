# Generated from medium.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .mediumParser import mediumParser
else:
    from mediumParser import mediumParser

from ast_nodes import AstNode, AssignmentNode, VariableNode, PointerNode


# This class defines a complete listener for a parse tree produced by mediumParser.
class mediumListener(ParseTreeListener):
    def __init__(self):
        self.ast_stack = [] # Pile pour construire l'AST

    def get_ast(self):
        # L'AST final devrait être le seul élément restant sur la pile
        return self.ast_stack[0] if self.ast_stack else None

    # Exit a parse tree produced by mediumParser#s.
    def exitS(self, ctx:mediumParser.SContext):
        # La règle 's' est une affectation: g = d
        # Les noeuds pour 'd' et 'g' sont sur la pile
        right_node = self.ast_stack.pop()
        left_node = self.ast_stack.pop()
        assignment_node = AssignmentNode(left_node, right_node)
        self.ast_stack.append(assignment_node)
        #print(f"Création du noeud d'affectation : {assignment_node}")

    # Exit a parse tree produced by mediumParser#d.
    def exitG(self, ctx:mediumParser.GContext):
            # On vérifie quelle alternative de la règle 'g' a été utilisée
            if ctx.IDF():
                # Alternative 'IDF': c'est une variable
                variable_name = ctx.IDF().getText()
                variable_node = VariableNode(variable_name)
                self.ast_stack.append(variable_node)
                #print(f"Création du noeud variable : {variable_node}")
            elif ctx.MULT():
                # Alternative 'MULT d': c'est un pointeur
                # Le noeud pour l'expression 'd' est déjà sur la pile
                expression_node = self.ast_stack.pop()
                pointer_node = PointerNode(expression_node)
                self.ast_stack.append(pointer_node)
                #print(f"Création du noeud pointeur : {pointer_node}")
        
    # Enter a parse tree produced by mediumParser#s_prime.
    def enterS_prime(self, ctx:mediumParser.S_primeContext):
        pass

    # Exit a parse tree produced by mediumParser#s_prime.
    def exitS_prime(self, ctx:mediumParser.S_primeContext):
        pass


del mediumParser