# Generated from jura.g4 by ANTLR 4.13.1
from PrettyPrint import PrettyPrintTree

from antlr4 import *
if "." in __name__:
    from .juraParser import juraParser
else:
    from juraParser import juraParser

from nodes import *

# This class defines a complete listener for a parse tree produced by juraParser.
class juraListener(ParseTreeListener):

    def __init__(self):
        self.stack = []

    def get_stack(self):
        return self.stack

    # Enter a parse tree produced by juraParser#file.
    def enterFile(self, ctx:juraParser.FileContext):
        pass

    # Exit a parse tree produced by juraParser#file.
    def exitFile(self, ctx:juraParser.FileContext):
        pass


    # Enter a parse tree produced by juraParser#class.
    def enterClass(self, ctx:juraParser.ClassContext):
        pass

    # Exit a parse tree produced by juraParser#class.
    def exitClass(self, ctx:juraParser.ClassContext):
        if ctx.IDENT():
            class_name = ""
            class_extends = None
            declarations = None
            if (len(ctx.IDENT()) >= 1):
                class_name = IDENT(ctx.IDENT()[0].getText())
            if (len(ctx.IDENT()) >= 2):
                class_extends = IDENT(ctx.IDENT()[1].getText())
            # Obtenir les declarations
            declarations = []
            nb_decl = len(ctx.decl())
            for i in range(nb_decl):
                declarations.append(self.stack.pop())
            if len(declarations) == 0:
                declarations = None
            else:
                declarations.reverse()
            class_node = Class(class_name, class_extends, declarations)
            self.stack.append(class_node)
        else:
            print("[exitClass] The class isn't correct!")


    # Enter a parse tree produced by juraParser#decl.
    def enterDecl(self, ctx:juraParser.DeclContext):
        pass

    # Exit a parse tree produced by juraParser#decl.
    def exitDecl(self, ctx:juraParser.DeclContext):
        # if ctx.type_():
        #     print("type:", ctx.type_().getText())
        if ctx.IDENT():
            ident = IDENT(ctx.IDENT().getText())
            type = self.stack.pop()
            decl = VarDeclaration(type, ident)
            self.stack.append(decl)
            print("Added declaration:", type.value, ident.value)
        # else:
        #     print("[exitDecl] No ident given after type declaration!")
        if ctx.constructor():
            constructor = self.stack.pop()

            print("Added constructor:", constructor)
        if ctx.method():
            method = self.stack.pop()
            print("Added method:", method)
            self.stack.append(MethodDeclaration(method))


    # Enter a parse tree produced by juraParser#constructor.
    def enterConstructor(self, ctx:juraParser.ConstructorContext):
        pass

    # Exit a parse tree produced by juraParser#constructor.
    def exitConstructor(self, ctx:juraParser.ConstructorContext):
        if ctx.IDENT():
            print(self.stack)
            constructor_name = IDENT(ctx.IDENT().getText())
            params = None
            if ctx.params():
                params = self.stack.pop()
            statements = []
            while len(self.stack) != 0:
                statements.append(self.stack.pop())
            if len(statements) == 0:
                statements = None
            method = Constructor(constructor_name, params, statements)
            self.stack.append(method)


    # Enter a parse tree produced by juraParser#method.
    def enterMethod(self, ctx:juraParser.MethodContext):
        pass

    # Exit a parse tree produced by juraParser#method.
    def exitMethod(self, ctx:juraParser.MethodContext):
        if ctx.type_():
            type = self.stack.pop()
            print("Non void method! type:", type)
            #TODO
        else:
            print("-----void method-----")
            if ctx.IDENT():
                method_name = IDENT(ctx.IDENT().getText())

                statements = []
                reading_statements = len(self.stack) != 0
                print("stack:", self.stack)
                pt = PrettyPrintTree(get_children=lambda x: x.get_children(), get_val=lambda x: str(x))
                for item in self.stack:
                    pt(item)
                    print()
                nb_stmts = len(ctx.stmt())

                for i in range(nb_stmts):
                    statement = self.stack.pop()
                    statements.append(statement)

                if len(statements) == 0:
                    statements = None
                else:
                    statements.reverse()

                params = None
                if ctx.params():
                    params = self.stack.pop()

                method = Method("void", method_name, params, statements)
                self.stack.append(method)



    # Enter a parse tree produced by juraParser#params.
    def enterParams(self, ctx:juraParser.ParamsContext):
        pass

    # Exit a parse tree produced by juraParser#params.
    def exitParams(self, ctx:juraParser.ParamsContext):
        if ctx.IDENT():
            ident = IDENT(ctx.IDENT().getText())
            params = None
            if ctx.params():
                params = self.stack.pop()
            type = self.stack.pop()
            self.stack.append(Params(type, ident, params))
            print("Added params:", type.value, ident.value, params)


    # Enter a parse tree produced by juraParser#type.
    def enterType(self, ctx:juraParser.TypeContext):
        pass

    # Exit a parse tree produced by juraParser#type.
    def exitType(self, ctx:juraParser.TypeContext):
        if ctx.IDENT():
            val = IDENT(ctx.IDENT().getText())
        else:
            val = ctx.getText()

        self.stack.append(Type(val))
        print("Added type:", val)



    # Enter a parse tree produced by juraParser#class_Main.
    def enterClass_Main(self, ctx:juraParser.Class_MainContext):
        pass

    # Exit a parse tree produced by juraParser#class_Main.
    def exitClass_Main(self, ctx:juraParser.Class_MainContext):
        pass


    # Enter a parse tree produced by juraParser#AndExpr.
    def enterAndExpr(self, ctx:juraParser.AndExprContext):
        pass

    # Exit a parse tree produced by juraParser#AndExpr.
    def exitAndExpr(self, ctx:juraParser.AndExprContext):
        pass


    # Enter a parse tree produced by juraParser#StringExpr.
    def enterStringExpr(self, ctx:juraParser.StringExprContext):
        pass

    # Exit a parse tree produced by juraParser#StringExpr.
    def exitStringExpr(self, ctx:juraParser.StringExprContext):
        pass


    # Enter a parse tree produced by juraParser#IdentExpr.
    def enterIdentExpr(self, ctx:juraParser.IdentExprContext):
        pass

    # Exit a parse tree produced by juraParser#IdentExpr.
    def exitIdentExpr(self, ctx:juraParser.IdentExprContext):
        pass


    # Enter a parse tree produced by juraParser#MultDivModExpr.
    def enterMultDivModExpr(self, ctx:juraParser.MultDivModExprContext):
        pass

    # Exit a parse tree produced by juraParser#MultDivModExpr.
    def exitMultDivModExpr(self, ctx:juraParser.MultDivModExprContext):
        pass


    # Enter a parse tree produced by juraParser#TrueExpr.
    def enterTrueExpr(self, ctx:juraParser.TrueExprContext):
        pass

    # Exit a parse tree produced by juraParser#TrueExpr.
    def exitTrueExpr(self, ctx:juraParser.TrueExprContext):
        pass


    # Enter a parse tree produced by juraParser#ObjectMethodCallExpr.
    def enterObjectMethodCallExpr(self, ctx:juraParser.ObjectMethodCallExprContext):
        pass

    # Exit a parse tree produced by juraParser#ObjectMethodCallExpr.
    def exitObjectMethodCallExpr(self, ctx:juraParser.ObjectMethodCallExprContext):
        pass


    # Enter a parse tree produced by juraParser#InstanceofExpr.
    def enterInstanceofExpr(self, ctx:juraParser.InstanceofExprContext):
        pass

    # Exit a parse tree produced by juraParser#InstanceofExpr.
    def exitInstanceofExpr(self, ctx:juraParser.InstanceofExprContext):
        pass


    # Enter a parse tree produced by juraParser#PlusMinusExpr.
    def enterPlusMinusExpr(self, ctx:juraParser.PlusMinusExprContext):
        pass

    # Exit a parse tree produced by juraParser#PlusMinusExpr.
    def exitPlusMinusExpr(self, ctx:juraParser.PlusMinusExprContext):
        pass


    # Enter a parse tree produced by juraParser#RelationalExpr.
    def enterRelationalExpr(self, ctx:juraParser.RelationalExprContext):
        pass

    # Exit a parse tree produced by juraParser#RelationalExpr.
    def exitRelationalExpr(self, ctx:juraParser.RelationalExprContext):
        pass


    # Enter a parse tree produced by juraParser#PropertyAssignExpr.
    def enterPropertyAssignExpr(self, ctx:juraParser.PropertyAssignExprContext):
        pass

    # Exit a parse tree produced by juraParser#PropertyAssignExpr.
    def exitPropertyAssignExpr(self, ctx:juraParser.PropertyAssignExprContext):
        pass


    # Enter a parse tree produced by juraParser#UnaryExpr.
    def enterUnaryExpr(self, ctx:juraParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by juraParser#UnaryExpr.
    def exitUnaryExpr(self, ctx:juraParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by juraParser#OrExpr.
    def enterOrExpr(self, ctx:juraParser.OrExprContext):
        pass

    # Exit a parse tree produced by juraParser#OrExpr.
    def exitOrExpr(self, ctx:juraParser.OrExprContext):
        pass


    # Enter a parse tree produced by juraParser#FalseExpr.
    def enterFalseExpr(self, ctx:juraParser.FalseExprContext):
        pass

    # Exit a parse tree produced by juraParser#FalseExpr.
    def exitFalseExpr(self, ctx:juraParser.FalseExprContext):
        pass


    # Enter a parse tree produced by juraParser#NullExpr.
    def enterNullExpr(self, ctx:juraParser.NullExprContext):
        pass

    # Exit a parse tree produced by juraParser#NullExpr.
    def exitNullExpr(self, ctx:juraParser.NullExprContext):
        pass


    # Enter a parse tree produced by juraParser#AssignExpr.
    def enterAssignExpr(self, ctx:juraParser.AssignExprContext):
        pass

    # Exit a parse tree produced by juraParser#AssignExpr.
    def exitAssignExpr(self, ctx:juraParser.AssignExprContext):
        pass


    # Enter a parse tree produced by juraParser#IntegerExpr.
    def enterIntegerExpr(self, ctx:juraParser.IntegerExprContext):
        pass

    # Exit a parse tree produced by juraParser#IntegerExpr.
    def exitIntegerExpr(self, ctx:juraParser.IntegerExprContext):
        pass


    # Enter a parse tree produced by juraParser#EqualityExpr.
    def enterEqualityExpr(self, ctx:juraParser.EqualityExprContext):
        pass

    # Exit a parse tree produced by juraParser#EqualityExpr.
    def exitEqualityExpr(self, ctx:juraParser.EqualityExprContext):
        pass


    # Enter a parse tree produced by juraParser#NewExpr.
    def enterNewExpr(self, ctx:juraParser.NewExprContext):
        pass

    # Exit a parse tree produced by juraParser#NewExpr.
    def exitNewExpr(self, ctx:juraParser.NewExprContext):
        pass


    # Enter a parse tree produced by juraParser#FieldAccessExpr.
    def enterFieldAccessExpr(self, ctx:juraParser.FieldAccessExprContext):
        pass

    # Exit a parse tree produced by juraParser#FieldAccessExpr.
    def exitFieldAccessExpr(self, ctx:juraParser.FieldAccessExprContext):
        pass


    # Enter a parse tree produced by juraParser#ParenExpr.
    def enterParenExpr(self, ctx:juraParser.ParenExprContext):
        pass

    # Exit a parse tree produced by juraParser#ParenExpr.
    def exitParenExpr(self, ctx:juraParser.ParenExprContext):
        pass


    # Enter a parse tree produced by juraParser#ThisExpr.
    def enterThisExpr(self, ctx:juraParser.ThisExprContext):
        pass

    # Exit a parse tree produced by juraParser#ThisExpr.
    def exitThisExpr(self, ctx:juraParser.ThisExprContext):
        pass


    # Enter a parse tree produced by juraParser#MethodCallExpr.
    def enterMethodCallExpr(self, ctx:juraParser.MethodCallExprContext):
        pass

    # Exit a parse tree produced by juraParser#MethodCallExpr.
    def exitMethodCallExpr(self, ctx:juraParser.MethodCallExprContext):
        pass


    # Enter a parse tree produced by juraParser#binop.
    def enterBinop(self, ctx:juraParser.BinopContext):
        pass

    # Exit a parse tree produced by juraParser#binop.
    def exitBinop(self, ctx:juraParser.BinopContext):
        pass


    # Enter a parse tree produced by juraParser#lexpr.
    def enterLexpr(self, ctx:juraParser.LexprContext):
        pass

    # Exit a parse tree produced by juraParser#lexpr.
    def exitLexpr(self, ctx:juraParser.LexprContext):
        pass


    # Enter a parse tree produced by juraParser#EmptyStmt.
    def enterEmptyStmt(self, ctx:juraParser.EmptyStmtContext):
        pass

    # Exit a parse tree produced by juraParser#EmptyStmt.
    def exitEmptyStmt(self, ctx:juraParser.EmptyStmtContext):
        pass


    # Enter a parse tree produced by juraParser#ExprStmt.
    def enterExprStmt(self, ctx:juraParser.ExprStmtContext):
        pass

    # Exit a parse tree produced by juraParser#ExprStmt.
    def exitExprStmt(self, ctx:juraParser.ExprStmtContext):
        pass


    # Enter a parse tree produced by juraParser#VarDeclStmt.
    def enterVarDeclStmt(self, ctx:juraParser.VarDeclStmtContext):
        pass

    # Exit a parse tree produced by juraParser#VarDeclStmt.
    def exitVarDeclStmt(self, ctx:juraParser.VarDeclStmtContext):
        if ctx.IDENT():
            ident = IDENT(ctx.IDENT().getText())
            type = self.stack.pop()
            stmt = Statement() # [ident, type]
            self.stack.append(stmt)
            print("Added var declaration statement:", type.value, ident.value)


    # Enter a parse tree produced by juraParser#VarDeclAssignStmt.
    def enterVarDeclAssignStmt(self, ctx:juraParser.VarDeclAssignStmtContext):
        pass

    # Exit a parse tree produced by juraParser#VarDeclAssignStmt.
    def exitVarDeclAssignStmt(self, ctx:juraParser.VarDeclAssignStmtContext):
        pass


    # Enter a parse tree produced by juraParser#IfStmt.
    def enterIfStmt(self, ctx:juraParser.IfStmtContext):
        pass

    # Exit a parse tree produced by juraParser#IfStmt.
    def exitIfStmt(self, ctx:juraParser.IfStmtContext):
        pass


    # Enter a parse tree produced by juraParser#IfElseStmt.
    def enterIfElseStmt(self, ctx:juraParser.IfElseStmtContext):
        pass

    # Exit a parse tree produced by juraParser#IfElseStmt.
    def exitIfElseStmt(self, ctx:juraParser.IfElseStmtContext):
        pass


    # Enter a parse tree produced by juraParser#ForStmt.
    def enterForStmt(self, ctx:juraParser.ForStmtContext):
        pass

    # Exit a parse tree produced by juraParser#ForStmt.
    def exitForStmt(self, ctx:juraParser.ForStmtContext):
        pass


    # Enter a parse tree produced by juraParser#BlockStmt.
    def enterBlockStmt(self, ctx:juraParser.BlockStmtContext):
        pass

    # Exit a parse tree produced by juraParser#BlockStmt.
    def exitBlockStmt(self, ctx:juraParser.BlockStmtContext):
        pass


    # Enter a parse tree produced by juraParser#ReturnStmt.
    def enterReturnStmt(self, ctx:juraParser.ReturnStmtContext):
        pass

    # Exit a parse tree produced by juraParser#ReturnStmt.
    def exitReturnStmt(self, ctx:juraParser.ReturnStmtContext):
        expr = None
        if ctx.expr():
            expr = self.stack.pop()
        self.stack.append(Return(expr))
        print("Added return statement", expr)



del juraParser