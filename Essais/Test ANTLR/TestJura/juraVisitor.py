# Generated from jura.g4 by ANTLR 4.13.2
from typing import List, Optional
from antlr4 import ParseTreeVisitor, TerminalNode
from juraParser import juraParser
from ast_nodes import *

class JuraVisitor(ParseTreeVisitor):
    # Fichier
    def visitFile(self, ctx: juraParser.FileContext):
        """file : class_* class_Main ;"""
        classes = [self.visit(c) for c in ctx.class_()] # class_*
        main_class = self.visit(ctx.class_Main())  # class_Main
        return FileNode(classes, main_class)

    # Classe
    def visitClass(self, ctx: juraParser.ClassContext):
        """class : 'class' IDENT ('extends' IDENT)? '{' decl* '}' ;"""
        name = ctx.IDENT(0).getText()  # IDENT
        parent = ctx.IDENT(1).getText() if ctx.IDENT(1) else None # extends IDENT?
        declarations = [self.visit(d) for d in ctx.decl()] # decl*
        return ClassNode(name, parent, declarations)

    # Déclaration
    def visitDecl(self, ctx: juraParser.DeclContext):
        """decl : type IDENT ';'
                | constructor
                | method ;"""
        # Dans le parser Python, la règle 'type' est nommée 'type_' pour éviter le conflit avec le mot réservé Python.
        if hasattr(ctx, 'type_') and ctx.type_() and ctx.IDENT():
            return FieldDeclNode(ctx.type_().getText(), ctx.IDENT().getText())
        if ctx.constructor():
            return self.visit(ctx.constructor())
        if ctx.method():
            return self.visit(ctx.method())
        return None

    # Constructeur
    def visitConstructor(self, ctx: juraParser.ConstructorContext):
        """constructor : IDENT '(' params? ')' '{' stmt* '}' ;"""
        name = ctx.IDENT().getText()  # IDENT
        params = self.visit(ctx.params()) if ctx.params() else [] # params?
        body = [self.visit(s) for s in ctx.stmt()] # stmt*
        return ConstructorNode(name, params, body)

    # Méthode
    def visitMethod(self, ctx: juraParser.MethodContext):
        """method : (type | 'void') IDENT '(' params? ')' '{' stmt* '}' ;"""
        return_type = ctx.type_().getText() if hasattr(ctx, 'type_') and ctx.type_() else None  # None => void 
        name = ctx.IDENT().getText()  # IDENT
        params = self.visit(ctx.params()) if ctx.params() else []  # params?
        body = [self.visit(s) for s in ctx.stmt()]  # stmt*
        return MethodNode(return_type, name, params, body)

    # Paramètres
    def visitParams(self, ctx: juraParser.ParamsContext):
        """params : type IDENT (',' type IDENT)* ;"""
        params = []
        type_name = ctx.type_().getText()  # type
        name = ctx.IDENT().getText()  # IDENT
        params.append(ParamNode(type_name, name))  # Premier paramètre
        if ctx.params():
            params.extend(self.visit(ctx.params()))  # Paramètres suivants
        return params

    # Classe Main
    def visitClass_Main(self, ctx: juraParser.Class_MainContext):
        """class_Main : 'class' IDENT '{' 'public' 'static' 'void' 'main' '(' 'String' 'args' '[' ']' ')' '{' stmt* '}' '}' ;"""
        arg_name = ctx.IDENT().getText() # IDENT
        body = [self.visit(s) for s in ctx.stmt()] # stmt*
        return MainClassNode(arg_name, body)

    # ----- Statements -----
    def visitEmptyStmt(self, ctx: juraParser.EmptyStmtContext):
        """emptyStmt : ';' ;"""
        return EmptyStmt()

    def visitExprStmt(self, ctx: juraParser.ExprStmtContext):
        """exprStmt : expr ';' ;"""
        return ExprStmt(self.visit(ctx.expr()))

    def visitVarDeclStmt(self, ctx: juraParser.VarDeclStmtContext):
        """varDeclStmt : type IDENT ';' ;"""
        return VarDeclStmt(ctx.type_().getText(), ctx.IDENT().getText(), None)

    def visitVarDeclAssignStmt(self, ctx: juraParser.VarDeclAssignStmtContext):
        """varDeclAssignStmt : type IDENT '=' expr ';' ;"""
        return VarDeclStmt(ctx.type_().getText(), ctx.IDENT().getText(), self.visit(ctx.expr()))

    def visitIfStmt(self, ctx: juraParser.IfStmtContext):
        """ifStmt : 'if' '(' expr ')' stmt ;"""
        cond = self.visit(ctx.expr())  # expr
        then_branch = self.visit(ctx.stmt())  # stmt
        return IfStmt(cond, then_branch, None)

    def visitIfElseStmt(self, ctx: juraParser.IfElseStmtContext):
        """ifElseStmt : 'if' '(' expr ')' stmt 'else' stmt ;"""
        cond = self.visit(ctx.expr())  # expr
        then_branch = self.visit(ctx.stmt(0))  # stmt
        else_branch = self.visit(ctx.stmt(1))  # stmt
        return IfStmt(cond, then_branch, else_branch)

    def visitForStmt(self, ctx: juraParser.ForStmtContext):
        """forStmt : 'for' '(' lexpr? ';' lexpr? ';' lexpr? ')' stmt ;"""
        exprs = ctx.expr()  # liste des expr dans le for
        init = self.visit(exprs[0]) if len(exprs) > 0 else None # premier expr
        cond = self.visit(exprs[1]) if len(exprs) > 1 else None # deuxième expr
        update = self.visit(exprs[2]) if len(exprs) > 2 else None # troisième expr
        body = self.visit(ctx.stmt()) # stmt
        return ForStmt(init, cond, update, body)

    def visitBlockStmt(self, ctx: juraParser.BlockStmtContext):
        """blockStmt : '{' stmt* '}' ;"""
        return BlockStmt([self.visit(s) for s in ctx.stmt()])

    def visitReturnStmt(self, ctx: juraParser.ReturnStmtContext):
        """returnStmt : 'return' expr? ';' ;"""
        return ReturnStmt(self.visit(ctx.expr()) if ctx.expr() else None)

    # ----- Expressions -----
    def visitExpr(self, ctx: juraParser.ExprContext):
        """expr : expr : orExpr ('=' expr)? ;"""
        if ctx.getChildCount() == 3 and ctx.getChild(1).getText() == '=':  # si il y a une affectation
            target = self.visit(ctx.getChild(0))
            value = self.visit(ctx.getChild(2))
            return AssignExpr(target, value)
        return self.visit(ctx.getChild(0))  # orExpr seul

    def _fold_binary(self, ctx) -> ExprNode:
        """Construction de l'arbre pour les expressions binaires avec opérateurs gauche-droite."""
        node = self.visit(ctx.getChild(0))
        i = 1
        while i < ctx.getChildCount():
            op = ctx.getChild(i).getText()    # Opérateur
            right = self.visit(ctx.getChild(i + 1))  # Opérande suivant
            node = BinaryExpr(op, node, right)  # Création du nœud binaire
            i += 2  # Saute l'opérateur et l'opérande
        return node

    def visitOrExpr(self, ctx: juraParser.OrExprContext):
        """orExpr : andExpr ('||' andExpr)* ;"""
        return self._fold_binary(ctx)

    def visitAndExpr(self, ctx: juraParser.AndExprContext):
        """andExpr : equalityExpr ('&&' equalityExpr)* ;"""
        return self._fold_binary(ctx)

    def visitEqualityExpr(self, ctx: juraParser.EqualityExprContext):
        """equalityExpr : relationalExpr ('==' relationalExpr | '!=' relationalExpr)* ;"""
        return self._fold_binary(ctx)

    def visitRelationalExpr(self, ctx: juraParser.RelationalExprContext):
        """relationalExpr : additiveExpr ('<' additiveExpr | '>' additiveExpr | '<=' additiveExpr | '>=' additiveExpr)* ;"""
        return self._fold_binary(ctx)

    def visitAdditiveExpr(self, ctx: juraParser.AdditiveExprContext):
        """additiveExpr : multiplicativeExpr ('+' multiplicativeExpr | '-' multiplicativeExpr)* ;"""
        return self._fold_binary(ctx)

    def visitMultiplicativeExpr(self, ctx: juraParser.MultiplicativeExprContext):
        """multiplicativeExpr : unaryExpr ('*' unaryExpr | '/' unaryExpr)* ;"""
        return self._fold_binary(ctx)

    def visitUnaryExpr(self, ctx: juraParser.UnaryExprContext):
        """unaryExpr : ('-' | '!') unaryExpr | castExpr ;"""
        if ctx.getChildCount() == 2:
            op = ctx.getChild(0).getText()
            return UnaryExpr(op, self.visit(ctx.getChild(1)))
        return self.visit(ctx.castExpr())

    def visitCastExpr(self, ctx: juraParser.CastExprContext):
        """castExpr : '(' type ')' unaryExpr | pointExpr ;"""
        if ctx.getChildCount() >= 4 and ctx.getChild(0).getText() == '(':
            # cast '(' type ')' unaryExpr
            type_name = ctx.type_().getText()
            expr = self.visit(ctx.unaryExpr())
            return CastExpr(type_name, expr)
        return self.visit(ctx.pointExpr())

    def visitPointExpr(self, ctx: juraParser.PointExprContext):
        """pointExpr : finalExpr ('.' IDENT ('(' lexpr? ')')?)* ;"""
        base = self.visit(ctx.getChild(0))  # finalExpr
        i = 1
        n = ctx.getChildCount()
        while i < n:
            # '.' IDENT ('(' lexpr? ')')?
            # '.'
            i += 1
            name = ctx.getChild(i).getText()  # IDENT
            i += 1
            if i < n and ctx.getChild(i).getText() == '(':
                i += 1
                args: List[ExprNode] = []
                # args présents ?
                if i < n and ctx.getChild(i).getText() != ')':
                    args = self.visit(ctx.getChild(i))
                    i += 1
                # ')'
                i += 1
                base = MethodCall(base, name, args)
            else:
                base = FieldAccess(base, name)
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
            return IntLiteral(int(ctx.INTEGER().getText()))
        # STRING
        if ctx.STRING():
            raw = ctx.STRING().getText()
            return StringLiteral(raw[1:-1])
        # true/false
        if ctx.getChildCount() == 1:
            t = ctx.getChild(0).getText()
            if t == 'true':
                return BoolLiteral(True)
            if t == 'false':
                return BoolLiteral(False)
            if t == 'this':
                return ThisExpr()
            if t == 'null':
                return NullLiteral()
            if ctx.IDENT():
                return IdentExpr(ctx.IDENT().getText())

        # IDENT '(' args? ')'
        if ctx.IDENT() and ctx.getChildCount() >= 3 and ctx.getChild(1).getText() == '(':
            name = ctx.IDENT().getText()
            args = []
            if ctx.getChildCount() == 4:
                args = self.visit(ctx.getChild(2))
            return CallExpr(IdentExpr(name), args)

        # new IDENT '(' args? ')'
        if ctx.getChildCount() >= 4 and ctx.getChild(0).getText() == 'new':
            name = ctx.getChild(1).getText()
            args = []
            if ctx.getChildCount() == 5:
                args = self.visit(ctx.getChild(3))
            return NewExpr(name, args)

        # '(' expr ')'
        if ctx.getChildCount() == 3 and ctx.getChild(0).getText() == '(':
            return self.visit(ctx.getChild(1))

        # Fallback
        return self.visitChildren(ctx)

    def visitLexpr(self, ctx: juraParser.LexprContext):
        """lexpr : expr | expr ',' lexpr ;"""
        head = self.visit(ctx.expr())
        if ctx.lexpr():
            return [head] + self.visit(ctx.lexpr())
        else:
            return [head]