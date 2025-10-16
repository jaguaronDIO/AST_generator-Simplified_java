# Generated from medium.g4 by ANTLR 4.13.1
from antlr4 import *

if "." in __name__:
    from .mediumParser import mediumParser
else:
    from mediumParser import mediumParser


class ASTNode:
    def __init__(self, type, value=None, left=None, right=None):
        self.type = type
        self.value = value
        self.left = left
        self.right = right

    def __str__(self):
        if self.type == "IDENTIFIER":
            return self.value
        elif self.type == "ASSIGN":
            return f"({self.left}={self.right})"
        elif self.type == "DEREF":
            return f"(*{self.left})"
        else:
            return f"<unknown node type: {self.type}>"


class mediumListener(ParseTreeListener):
    def __init__(self):
        self.ast = None
        self.stack = []

    def enterS_prime(self, ctx: mediumParser.S_primeContext):
        pass

    def exitS_prime(self, ctx: mediumParser.S_primeContext):
        self.ast = self.stack.pop()
        print(str(self.ast))

    def enterS(self, ctx: mediumParser.SContext):
        pass

    def exitS(self, ctx: mediumParser.SContext):
        if ctx.EQUAL():
            right = self.stack.pop()
            left = self.stack.pop()
            self.stack.append(ASTNode("ASSIGN", left=left, right=right))

    def enterG(self, ctx: mediumParser.GContext):
        pass

    def exitG(self, ctx: mediumParser.GContext):
        if ctx.MULT():
            d = self.stack.pop()
            self.stack.append(ASTNode("DEREF", left=d))
        elif ctx.IDF():
            self.stack.append(ASTNode("IDENTIFIER", value=ctx.IDF().getText()))

    def enterD(self, ctx: mediumParser.DContext):
        pass

    def exitD(self, ctx: mediumParser.DContext):
        pass


del mediumParser
