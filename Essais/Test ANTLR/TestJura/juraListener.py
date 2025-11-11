# Generated from jura.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .juraParser import juraParser
else:
    from juraParser import juraParser

# This class defines a complete listener for a parse tree produced by juraParser.
class juraListener(ParseTreeListener):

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
        pass


    # Enter a parse tree produced by juraParser#decl.
    def enterDecl(self, ctx:juraParser.DeclContext):
        pass

    # Exit a parse tree produced by juraParser#decl.
    def exitDecl(self, ctx:juraParser.DeclContext):
        pass


    # Enter a parse tree produced by juraParser#constructor.
    def enterConstructor(self, ctx:juraParser.ConstructorContext):
        pass

    # Exit a parse tree produced by juraParser#constructor.
    def exitConstructor(self, ctx:juraParser.ConstructorContext):
        pass


    # Enter a parse tree produced by juraParser#method.
    def enterMethod(self, ctx:juraParser.MethodContext):
        pass

    # Exit a parse tree produced by juraParser#method.
    def exitMethod(self, ctx:juraParser.MethodContext):
        pass


    # Enter a parse tree produced by juraParser#params.
    def enterParams(self, ctx:juraParser.ParamsContext):
        pass

    # Exit a parse tree produced by juraParser#params.
    def exitParams(self, ctx:juraParser.ParamsContext):
        pass


    # Enter a parse tree produced by juraParser#type.
    def enterType(self, ctx:juraParser.TypeContext):
        pass

    # Exit a parse tree produced by juraParser#type.
    def exitType(self, ctx:juraParser.TypeContext):
        pass


    # Enter a parse tree produced by juraParser#class_Main.
    def enterClass_Main(self, ctx:juraParser.Class_MainContext):
        pass

    # Exit a parse tree produced by juraParser#class_Main.
    def exitClass_Main(self, ctx:juraParser.Class_MainContext):
        pass


    # Enter a parse tree produced by juraParser#expr.
    def enterExpr(self, ctx:juraParser.ExprContext):
        pass

    # Exit a parse tree produced by juraParser#expr.
    def exitExpr(self, ctx:juraParser.ExprContext):
        pass


    # Enter a parse tree produced by juraParser#orExpr.
    def enterOrExpr(self, ctx:juraParser.OrExprContext):
        pass

    # Exit a parse tree produced by juraParser#orExpr.
    def exitOrExpr(self, ctx:juraParser.OrExprContext):
        pass


    # Enter a parse tree produced by juraParser#andExpr.
    def enterAndExpr(self, ctx:juraParser.AndExprContext):
        pass

    # Exit a parse tree produced by juraParser#andExpr.
    def exitAndExpr(self, ctx:juraParser.AndExprContext):
        pass


    # Enter a parse tree produced by juraParser#equalityExpr.
    def enterEqualityExpr(self, ctx:juraParser.EqualityExprContext):
        pass

    # Exit a parse tree produced by juraParser#equalityExpr.
    def exitEqualityExpr(self, ctx:juraParser.EqualityExprContext):
        pass


    # Enter a parse tree produced by juraParser#relationalExpr.
    def enterRelationalExpr(self, ctx:juraParser.RelationalExprContext):
        pass

    # Exit a parse tree produced by juraParser#relationalExpr.
    def exitRelationalExpr(self, ctx:juraParser.RelationalExprContext):
        pass


    # Enter a parse tree produced by juraParser#additiveExpr.
    def enterAdditiveExpr(self, ctx:juraParser.AdditiveExprContext):
        pass

    # Exit a parse tree produced by juraParser#additiveExpr.
    def exitAdditiveExpr(self, ctx:juraParser.AdditiveExprContext):
        pass


    # Enter a parse tree produced by juraParser#multiplicativeExpr.
    def enterMultiplicativeExpr(self, ctx:juraParser.MultiplicativeExprContext):
        pass

    # Exit a parse tree produced by juraParser#multiplicativeExpr.
    def exitMultiplicativeExpr(self, ctx:juraParser.MultiplicativeExprContext):
        pass


    # Enter a parse tree produced by juraParser#unaryExpr.
    def enterUnaryExpr(self, ctx:juraParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by juraParser#unaryExpr.
    def exitUnaryExpr(self, ctx:juraParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by juraParser#castExpr.
    def enterCastExpr(self, ctx:juraParser.CastExprContext):
        pass

    # Exit a parse tree produced by juraParser#castExpr.
    def exitCastExpr(self, ctx:juraParser.CastExprContext):
        pass


    # Enter a parse tree produced by juraParser#pointExpr.
    def enterPointExpr(self, ctx:juraParser.PointExprContext):
        pass

    # Exit a parse tree produced by juraParser#pointExpr.
    def exitPointExpr(self, ctx:juraParser.PointExprContext):
        pass


    # Enter a parse tree produced by juraParser#finalExpr.
    def enterFinalExpr(self, ctx:juraParser.FinalExprContext):
        pass

    # Exit a parse tree produced by juraParser#finalExpr.
    def exitFinalExpr(self, ctx:juraParser.FinalExprContext):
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
        pass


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
        pass



del juraParser