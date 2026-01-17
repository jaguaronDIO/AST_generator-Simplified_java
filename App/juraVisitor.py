# Generated from jura.g4 by ANTLR 4.13.2
from typing import List, Optional
from antlr4 import ParseTreeVisitor, TerminalNode
from juraParser import juraParser
from ast_nodes import *


"""
Chaque règle parser X devient une méthode ctx.X() (fait par ANTLR).
Si le nom de la règle est un mot clé Python, ANTLR le renomme avec un _ après. Exemple avec class : class_ => ctx.class_().
Les terminaux sont définis en majuscules (IDENT, INTEGER) donnent ctx.IDENT(), ctx.INTEGER()
"""

class JuraVisitor(ParseTreeVisitor):
    # Fichier
    def visitFile(self, ctx: juraParser.FileContext):
        """file : class_* class_Main ;"""
        # Grâce au contexte (ctx), on peut accéder aux enfants du noeud de l'arbre syntaxique
        classes = [self.visit(c) for c in ctx.class_()] # class_*
        if ctx.class_Main() is None:
            return None
        main_class = self.visit(ctx.class_Main())  # class_Main
        return FileNode(classes, main_class)  # retourne le noeud AST correspondant

    # Classe
    def visitClass(self, ctx: juraParser.ClassContext):
        """class : 'class' IDENT ('extends' IDENT)? '{' decl* '}' ;"""
        if ctx.IDENT(0) is None:
            return None
        name = ctx.IDENT(0).getText()  # IDENT (le premier de la règle)
        parent = None
        if ctx.IDENT(1):  # si il y a un deuxième IDENT (donc "extends IDENT")
            parent = ctx.IDENT(1).getText()
        declarations = [self.visit(d) for d in ctx.decl()] # decl*
        return ClassNode(name, parent, declarations)

    # Déclaration
    def visitDecl(self, ctx: juraParser.DeclContext):
        """decl : type IDENT ';'
                | constructor
                | method ;"""
        if ctx.type_() and ctx.IDENT():
            return FieldDeclNode(ctx.type_().getText(), ctx.IDENT().getText())
        if ctx.constructor():
            return self.visit(ctx.constructor())
        if ctx.method():
            return self.visit(ctx.method())
        return None

    # Constructeur
    def visitConstructor(self, ctx: juraParser.ConstructorContext):
        """constructor : IDENT '(' params? ')' '{' stmt* '}' ;"""
        if ctx.IDENT() is None:
            return None
        name = ctx.IDENT().getText()  # IDENT
        params = []
        if ctx.params():  # params?
            params = self.visit(ctx.params())
        body = [self.visit(s) for s in ctx.stmt()] # stmt*
        return ConstructorNode(name, params, body)

    # Méthode
    def visitMethod(self, ctx: juraParser.MethodContext):
        """method : (type | 'void') IDENT '(' params? ')' '{' stmt* '}' ;"""
        return_type = "void"
        if ctx.type_(): # type
            return_type = ctx.type_().getText()
        if ctx.IDENT() is None:
            return None
        name = ctx.IDENT().getText()  # IDENT
        params = []
        if ctx.params():  # params?
            params = self.visit(ctx.params())
        body = [self.visit(s) for s in ctx.stmt()]  # stmt*
        return MethodNode(return_type, name, params, body)

    # Paramètres
    def visitParams(self, ctx: juraParser.ParamsContext):
        """params : type IDENT (',' type IDENT)* ;"""
        params = []
        for i in range(len(ctx.type_())):  # pour chaque type/IDENT
            if ctx.type_(i) is None or ctx.IDENT(i) is None:
                params.append(None)
                continue
            t = ctx.type_(i).getText()  # type
            name = ctx.IDENT(i).getText()  # IDENT
            params.append(ParamNode(t, name))
        return params


    # Classe Main
    def visitClass_Main(self, ctx: juraParser.Class_MainContext):
        """class_Main : 'class' 'Main' '{' 'public' 'static' 'void' 'main' '(' 'String' IDENT '[' ']' ')' '{' stmt* '}' '}' ;"""
        if ctx.IDENT() is None:
            return None
        arg_name = ctx.IDENT().getText() # IDENT
        body = [self.visit(s) for s in ctx.stmt()] # stmt*
        return MainClassNode(arg_name, body)
    
    # Expressions
    def visitExpr(self, ctx: juraParser.ExprContext):
        """expr : expr : orExpr ('=' expr)? ;"""
        if ctx.getChildCount() == 3 and ctx.getChild(1).getText() == '=':  # si il y a une affectation
            var = self.visit(ctx.getChild(0))
            value = self.visit(ctx.getChild(2))
            return AssignExprNode(var, value)
        return self.visit(ctx.getChild(0))  # sinon c'est orExpr seuleument

    def create_nodes_binary(self, ctx) -> ExprNode:
        """Construction de l'arbre pour les expressions binaires avec opérateurs gauche-droite."""
        node = self.visit(ctx.getChild(0))
        i = 1
        while i < ctx.getChildCount():
            op = ctx.getChild(i).getText()    # Opérateur
            right = self.visit(ctx.getChild(i + 1))  # Opérande suivant
            node = BinaryExprNode(op, node, right)  # Création du noeud binaire
            i += 2  # skip opérateur + opérande
        return node

    # ----
    def visitOrExpr(self, ctx: juraParser.OrExprContext):
        """orExpr : andExpr ('||' andExpr)* ;"""
        return self.create_nodes_binary(ctx)

    def visitAndExpr(self, ctx: juraParser.AndExprContext):
        """andExpr : equalityExpr ('&&' equalityExpr)* ;"""
        return self.create_nodes_binary(ctx)

    def visitEqualityExpr(self, ctx: juraParser.EqualityExprContext):
        """equalityExpr : relationalExpr ('==' relationalExpr | '!=' relationalExpr)* ;"""
        return self.create_nodes_binary(ctx)

    def visitRelationalExpr(self, ctx: juraParser.RelationalExprContext):
        """relationalExpr : additiveExpr ('<' additiveExpr | '>' additiveExpr | '<=' additiveExpr | '>=' additiveExpr)* ;"""
        return self.create_nodes_binary(ctx)

    def visitAdditiveExpr(self, ctx: juraParser.AdditiveExprContext):
        """additiveExpr : multiplicativeExpr ('+' multiplicativeExpr | '-' multiplicativeExpr)* ;"""
        return self.create_nodes_binary(ctx)

    def visitMultiplicativeExpr(self, ctx: juraParser.MultiplicativeExprContext):
        """multiplicativeExpr : unaryExpr ('*' unaryExpr | '/' unaryExpr)* ;"""
        return self.create_nodes_binary(ctx)
    # ----

    def visitUnaryExpr(self, ctx: juraParser.UnaryExprContext):
        """unaryExpr : ('-' | '!') unaryExpr | castExpr ;"""
        if ctx.getChildCount() == 2: # si c'est - ou !
            op = ctx.getChild(0).getText()
            return UnaryExprNode(op, self.visit(ctx.getChild(1)))
        return self.visit(ctx.castExpr())  # sinon c'est un cast

    def visitCastExpr(self, ctx: juraParser.CastExprContext):
        """castExpr : '(' type ')' unaryExpr | pointExpr ;"""
        if ctx.type_() and ctx.unaryExpr():  # si c'est un cast
            type_name = ctx.type_().getText()
            expr = self.visit(ctx.unaryExpr())
            return CastExprNode(type_name, expr)
        return self.visit(ctx.pointExpr())  # sinon pointExpr

    def visitPointExpr(self, ctx: juraParser.PointExprContext):
        """pointExpr : finalExpr ('.' IDENT ('(' lexpr? ')')?)* ;"""
        base = self.visit(ctx.getChild(0))  # finalExpr
        i = 1
        n = ctx.getChildCount()
        while i < n:
            # '.' IDENT ('(' lexpr? ')')?
            i += 1 # '.'
            name = ctx.getChild(i).getText()  # IDENT
            i += 1  # IDENT
            if i < n and ctx.getChild(i).getText() == '(':  # on a '(' lexpr? ')'
                i += 1 # '('
                args = []
                # lexpr ?
                if i < n and ctx.getChild(i).getText() != ')':  # si il y a des arguments, donc lexpr
                    args = self.visit(ctx.getChild(i))
                    i += 1
                i += 1 # ')'
                base = MethodCallNode(base, name, args) # appel d'une méthode (a.méthode())
            else:
                # sinon c'est un accès à un champ (a.champ)
                base = FieldAccessNode(base, name)
        return base

    def visitFinalExpr(self, ctx: juraParser.FinalExprContext):
        """finalExpr : INTEGER
                      | STRING
                      | 'true'
                      | 'false'
                      | 'this'
                      | 'null'
                      | IDENT '(' lexpr? ')'
                      | 'new' IDENT '(' lexpr? ')'
                      | '(' expr ')' ;"""
        # INTEGER
        if ctx.INTEGER():
            return IntLiteralNode(int(ctx.INTEGER().getText()))
        # STRING
        if ctx.STRING():
            s = ctx.STRING().getText()
            s = s[1:-1] # enlever les guillemets
            return StringLiteralNode(s)
        # true/false/this/null/IDENT
        if ctx.getChildCount() == 1:
            t = ctx.getChild(0).getText()
            if t == 'true':
                return BoolLiteralNode(True)
            if t == 'false':
                return BoolLiteralNode(False)
            if t == 'this':
                return ThisExprNode()
            if t == 'null':
                return NullLiteralNode()
            if ctx.IDENT():
                return IdentExprNode(ctx.IDENT().getText())

        # IDENT '(' args? ')'
        if ctx.IDENT() and ctx.getChildCount() >= 3 and ctx.getChild(1).getText() == '(':
            name = ctx.IDENT().getText()
            args = []
            if ctx.getChildCount() == 4:  # il y a des arguments (lexpr)
                args = self.visit(ctx.getChild(2))
            return CallExprNode(IdentExprNode(name), args)

        # new IDENT '(' args? ')'
        if ctx.getChildCount() >= 4 and ctx.getChild(0).getText() == 'new':
            name = ctx.getChild(1).getText()
            args = []
            if ctx.getChildCount() == 5:  # il y a des arguments (args)
                args = self.visit(ctx.getChild(3))
            return NewExprNode(name, args)

        # '(' expr ')'
        if ctx.getChildCount() == 3 and ctx.getChild(0).getText() == '(':
            return self.visit(ctx.getChild(1))
        
        print("Erreur dans visitFinalExpr")
        return self.visitChildren(ctx)

    def visitLexpr(self, ctx: juraParser.LexprContext):
        """lexpr : expr
                  | expr ',' lexpr ;"""
        head = self.visit(ctx.expr())
        if ctx.lexpr():
            return [head] + self.visit(ctx.lexpr())
        else:
            return [head]

    # Instructions
    def visitEmptyStmt(self, ctx: juraParser.EmptyStmtContext):
        """stmt : ';' ;"""
        return EmptyStmtNode()

    def visitExprStmt(self, ctx: juraParser.ExprStmtContext):
        """stmt : expr ';' ;"""
        return ExprStmtNode(self.visit(ctx.expr()))

    def visitVarDeclStmt(self, ctx: juraParser.VarDeclStmtContext):
        """stmt : type IDENT ';' ;"""
        if ctx.type_() is None or ctx.IDENT() is None:
            return None
        type_name = ctx.type_().getText()
        var_name = ctx.IDENT().getText()
        return VarDeclStmtNode(type_name, var_name, None)

    def visitVarDeclAssignStmt(self, ctx: juraParser.VarDeclAssignStmtContext):
        """stmt : type IDENT '=' expr ';' ;"""
        if ctx.type_() is None or ctx.IDENT() is None:
            return None
        type_name = ctx.type_().getText()
        var_name = ctx.IDENT().getText()
        expr = self.visit(ctx.expr())
        return VarDeclStmtNode(type_name, var_name, expr)

    def visitIfStmt(self, ctx: juraParser.IfStmtContext):
        """stmt : 'if' '(' expr ')' stmt ;"""
        cond = self.visit(ctx.expr())  # expr
        then_branch = self.visit(ctx.stmt())  # stmt
        return IfStmtNode(cond, then_branch, None)

    def visitIfElseStmt(self, ctx: juraParser.IfElseStmtContext):
        """stmt : 'if' '(' expr ')' stmt 'else' stmt ;"""
        cond = self.visit(ctx.expr())  # expr
        then_branch = self.visit(ctx.stmt(0))  # stmt
        else_branch = self.visit(ctx.stmt(1))  # stmt
        return IfStmtNode(cond, then_branch, else_branch)

    def visitForStmt(self, ctx: juraParser.ForStmtContext):
        """stmt : 'for' '(' lexpr? ';' lexpr? ';' lexpr? ')' stmt ;"""
        exprs = ctx.expr()  # liste des expr dans le for
        init = self.visit(exprs[0]) if len(exprs) > 0 else None # première expr
        cond = self.visit(exprs[1]) if len(exprs) > 1 else None # deuxième expr
        update = self.visit(exprs[2]) if len(exprs) > 2 else None # troisième expr
        body = self.visit(ctx.stmt()) # stmt
        return ForStmtNode(init, cond, update, body)

    def visitBlockStmt(self, ctx: juraParser.BlockStmtContext):
        """stmt : '{' stmt* '}' ;"""
        L_stmt = [self.visit(s) for s in ctx.stmt()]
        return BlockStmtNode(L_stmt)

    def visitReturnStmt(self, ctx: juraParser.ReturnStmtContext):
        """stmt : 'return' expr? ';' ;"""
        exprs = None
        if ctx.expr():
            exprs = self.visit(ctx.expr())
        return ReturnStmtNode(exprs)