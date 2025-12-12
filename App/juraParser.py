# Generated from jura.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,50,318,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,1,0,5,0,44,8,0,10,0,12,0,47,9,0,1,0,1,0,1,0,1,1,1,1,1,1,1,1,
        3,1,56,8,1,1,1,1,1,5,1,60,8,1,10,1,12,1,63,9,1,1,1,1,1,1,2,1,2,1,
        2,1,2,1,2,1,2,3,2,73,8,2,1,3,1,3,1,3,3,3,78,8,3,1,3,1,3,1,3,5,3,
        83,8,3,10,3,12,3,86,9,3,1,3,1,3,1,4,1,4,3,4,92,8,4,1,4,1,4,1,4,3,
        4,97,8,4,1,4,1,4,1,4,5,4,102,8,4,10,4,12,4,105,9,4,1,4,1,4,1,5,1,
        5,1,5,1,5,1,5,1,5,5,5,115,8,5,10,5,12,5,118,9,5,1,6,1,6,1,7,1,7,
        1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,5,7,137,8,7,
        10,7,12,7,140,9,7,1,7,1,7,1,7,1,8,1,8,1,8,3,8,148,8,8,1,9,1,9,1,
        9,5,9,153,8,9,10,9,12,9,156,9,9,1,10,1,10,1,10,5,10,161,8,10,10,
        10,12,10,164,9,10,1,11,1,11,1,11,5,11,169,8,11,10,11,12,11,172,9,
        11,1,12,1,12,1,12,5,12,177,8,12,10,12,12,12,180,9,12,1,13,1,13,1,
        13,5,13,185,8,13,10,13,12,13,188,9,13,1,14,1,14,1,14,5,14,193,8,
        14,10,14,12,14,196,9,14,1,15,1,15,1,15,3,15,201,8,15,1,16,1,16,1,
        16,1,16,1,16,1,16,3,16,209,8,16,1,17,1,17,1,17,1,17,1,17,3,17,216,
        8,17,1,17,3,17,219,8,17,5,17,221,8,17,10,17,12,17,224,9,17,1,18,
        1,18,1,18,1,18,1,18,1,18,1,18,1,18,1,18,3,18,235,8,18,1,18,3,18,
        238,8,18,1,18,1,18,1,18,1,18,3,18,244,8,18,1,18,1,18,1,18,1,18,1,
        18,3,18,251,8,18,1,19,1,19,1,19,1,19,1,19,3,19,258,8,19,1,20,1,20,
        1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,
        1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,1,20,
        1,20,1,20,1,20,3,20,291,8,20,1,20,1,20,3,20,295,8,20,1,20,1,20,3,
        20,299,8,20,1,20,1,20,1,20,1,20,5,20,305,8,20,10,20,12,20,308,9,
        20,1,20,1,20,1,20,3,20,313,8,20,1,20,3,20,316,8,20,1,20,0,0,21,0,
        2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,0,6,2,0,
        10,11,45,45,1,0,22,23,1,0,24,28,1,0,29,30,1,0,31,33,2,0,30,30,34,
        34,345,0,45,1,0,0,0,2,51,1,0,0,0,4,72,1,0,0,0,6,74,1,0,0,0,8,91,
        1,0,0,0,10,108,1,0,0,0,12,119,1,0,0,0,14,121,1,0,0,0,16,144,1,0,
        0,0,18,149,1,0,0,0,20,157,1,0,0,0,22,165,1,0,0,0,24,173,1,0,0,0,
        26,181,1,0,0,0,28,189,1,0,0,0,30,200,1,0,0,0,32,208,1,0,0,0,34,210,
        1,0,0,0,36,250,1,0,0,0,38,257,1,0,0,0,40,315,1,0,0,0,42,44,3,2,1,
        0,43,42,1,0,0,0,44,47,1,0,0,0,45,43,1,0,0,0,45,46,1,0,0,0,46,48,
        1,0,0,0,47,45,1,0,0,0,48,49,3,14,7,0,49,50,5,0,0,1,50,1,1,0,0,0,
        51,52,5,1,0,0,52,55,5,45,0,0,53,54,5,2,0,0,54,56,5,45,0,0,55,53,
        1,0,0,0,55,56,1,0,0,0,56,57,1,0,0,0,57,61,5,3,0,0,58,60,3,4,2,0,
        59,58,1,0,0,0,60,63,1,0,0,0,61,59,1,0,0,0,61,62,1,0,0,0,62,64,1,
        0,0,0,63,61,1,0,0,0,64,65,5,4,0,0,65,3,1,0,0,0,66,67,3,12,6,0,67,
        68,5,45,0,0,68,69,5,5,0,0,69,73,1,0,0,0,70,73,3,6,3,0,71,73,3,8,
        4,0,72,66,1,0,0,0,72,70,1,0,0,0,72,71,1,0,0,0,73,5,1,0,0,0,74,75,
        5,45,0,0,75,77,5,6,0,0,76,78,3,10,5,0,77,76,1,0,0,0,77,78,1,0,0,
        0,78,79,1,0,0,0,79,80,5,7,0,0,80,84,5,3,0,0,81,83,3,40,20,0,82,81,
        1,0,0,0,83,86,1,0,0,0,84,82,1,0,0,0,84,85,1,0,0,0,85,87,1,0,0,0,
        86,84,1,0,0,0,87,88,5,4,0,0,88,7,1,0,0,0,89,92,3,12,6,0,90,92,5,
        8,0,0,91,89,1,0,0,0,91,90,1,0,0,0,92,93,1,0,0,0,93,94,5,45,0,0,94,
        96,5,6,0,0,95,97,3,10,5,0,96,95,1,0,0,0,96,97,1,0,0,0,97,98,1,0,
        0,0,98,99,5,7,0,0,99,103,5,3,0,0,100,102,3,40,20,0,101,100,1,0,0,
        0,102,105,1,0,0,0,103,101,1,0,0,0,103,104,1,0,0,0,104,106,1,0,0,
        0,105,103,1,0,0,0,106,107,5,4,0,0,107,9,1,0,0,0,108,109,3,12,6,0,
        109,116,5,45,0,0,110,111,5,9,0,0,111,112,3,12,6,0,112,113,5,45,0,
        0,113,115,1,0,0,0,114,110,1,0,0,0,115,118,1,0,0,0,116,114,1,0,0,
        0,116,117,1,0,0,0,117,11,1,0,0,0,118,116,1,0,0,0,119,120,7,0,0,0,
        120,13,1,0,0,0,121,122,5,1,0,0,122,123,5,12,0,0,123,124,5,3,0,0,
        124,125,5,13,0,0,125,126,5,14,0,0,126,127,5,8,0,0,127,128,5,15,0,
        0,128,129,5,6,0,0,129,130,5,16,0,0,130,131,5,45,0,0,131,132,5,17,
        0,0,132,133,5,18,0,0,133,134,5,7,0,0,134,138,5,3,0,0,135,137,3,40,
        20,0,136,135,1,0,0,0,137,140,1,0,0,0,138,136,1,0,0,0,138,139,1,0,
        0,0,139,141,1,0,0,0,140,138,1,0,0,0,141,142,5,4,0,0,142,143,5,4,
        0,0,143,15,1,0,0,0,144,147,3,18,9,0,145,146,5,19,0,0,146,148,3,16,
        8,0,147,145,1,0,0,0,147,148,1,0,0,0,148,17,1,0,0,0,149,154,3,20,
        10,0,150,151,5,20,0,0,151,153,3,20,10,0,152,150,1,0,0,0,153,156,
        1,0,0,0,154,152,1,0,0,0,154,155,1,0,0,0,155,19,1,0,0,0,156,154,1,
        0,0,0,157,162,3,22,11,0,158,159,5,21,0,0,159,161,3,22,11,0,160,158,
        1,0,0,0,161,164,1,0,0,0,162,160,1,0,0,0,162,163,1,0,0,0,163,21,1,
        0,0,0,164,162,1,0,0,0,165,170,3,24,12,0,166,167,7,1,0,0,167,169,
        3,24,12,0,168,166,1,0,0,0,169,172,1,0,0,0,170,168,1,0,0,0,170,171,
        1,0,0,0,171,23,1,0,0,0,172,170,1,0,0,0,173,178,3,26,13,0,174,175,
        7,2,0,0,175,177,3,26,13,0,176,174,1,0,0,0,177,180,1,0,0,0,178,176,
        1,0,0,0,178,179,1,0,0,0,179,25,1,0,0,0,180,178,1,0,0,0,181,186,3,
        28,14,0,182,183,7,3,0,0,183,185,3,28,14,0,184,182,1,0,0,0,185,188,
        1,0,0,0,186,184,1,0,0,0,186,187,1,0,0,0,187,27,1,0,0,0,188,186,1,
        0,0,0,189,194,3,30,15,0,190,191,7,4,0,0,191,193,3,30,15,0,192,190,
        1,0,0,0,193,196,1,0,0,0,194,192,1,0,0,0,194,195,1,0,0,0,195,29,1,
        0,0,0,196,194,1,0,0,0,197,198,7,5,0,0,198,201,3,30,15,0,199,201,
        3,32,16,0,200,197,1,0,0,0,200,199,1,0,0,0,201,31,1,0,0,0,202,203,
        5,6,0,0,203,204,3,12,6,0,204,205,5,7,0,0,205,206,3,30,15,0,206,209,
        1,0,0,0,207,209,3,34,17,0,208,202,1,0,0,0,208,207,1,0,0,0,209,33,
        1,0,0,0,210,222,3,36,18,0,211,212,5,35,0,0,212,218,5,45,0,0,213,
        215,5,6,0,0,214,216,3,38,19,0,215,214,1,0,0,0,215,216,1,0,0,0,216,
        217,1,0,0,0,217,219,5,7,0,0,218,213,1,0,0,0,218,219,1,0,0,0,219,
        221,1,0,0,0,220,211,1,0,0,0,221,224,1,0,0,0,222,220,1,0,0,0,222,
        223,1,0,0,0,223,35,1,0,0,0,224,222,1,0,0,0,225,251,5,46,0,0,226,
        251,5,47,0,0,227,251,5,36,0,0,228,251,5,37,0,0,229,251,5,38,0,0,
        230,251,5,39,0,0,231,237,5,45,0,0,232,234,5,6,0,0,233,235,3,38,19,
        0,234,233,1,0,0,0,234,235,1,0,0,0,235,236,1,0,0,0,236,238,5,7,0,
        0,237,232,1,0,0,0,237,238,1,0,0,0,238,251,1,0,0,0,239,240,5,40,0,
        0,240,241,5,45,0,0,241,243,5,6,0,0,242,244,3,38,19,0,243,242,1,0,
        0,0,243,244,1,0,0,0,244,245,1,0,0,0,245,251,5,7,0,0,246,247,5,6,
        0,0,247,248,3,16,8,0,248,249,5,7,0,0,249,251,1,0,0,0,250,225,1,0,
        0,0,250,226,1,0,0,0,250,227,1,0,0,0,250,228,1,0,0,0,250,229,1,0,
        0,0,250,230,1,0,0,0,250,231,1,0,0,0,250,239,1,0,0,0,250,246,1,0,
        0,0,251,37,1,0,0,0,252,258,3,16,8,0,253,254,3,16,8,0,254,255,5,9,
        0,0,255,256,3,38,19,0,256,258,1,0,0,0,257,252,1,0,0,0,257,253,1,
        0,0,0,258,39,1,0,0,0,259,316,5,5,0,0,260,261,3,16,8,0,261,262,5,
        5,0,0,262,316,1,0,0,0,263,264,3,12,6,0,264,265,5,45,0,0,265,266,
        5,5,0,0,266,316,1,0,0,0,267,268,3,12,6,0,268,269,5,45,0,0,269,270,
        5,19,0,0,270,271,3,16,8,0,271,272,5,5,0,0,272,316,1,0,0,0,273,274,
        5,41,0,0,274,275,5,6,0,0,275,276,3,16,8,0,276,277,5,7,0,0,277,278,
        3,40,20,0,278,316,1,0,0,0,279,280,5,41,0,0,280,281,5,6,0,0,281,282,
        3,16,8,0,282,283,5,7,0,0,283,284,3,40,20,0,284,285,5,42,0,0,285,
        286,3,40,20,0,286,316,1,0,0,0,287,288,5,43,0,0,288,290,5,6,0,0,289,
        291,3,16,8,0,290,289,1,0,0,0,290,291,1,0,0,0,291,292,1,0,0,0,292,
        294,5,5,0,0,293,295,3,16,8,0,294,293,1,0,0,0,294,295,1,0,0,0,295,
        296,1,0,0,0,296,298,5,5,0,0,297,299,3,16,8,0,298,297,1,0,0,0,298,
        299,1,0,0,0,299,300,1,0,0,0,300,301,5,7,0,0,301,316,3,40,20,0,302,
        306,5,3,0,0,303,305,3,40,20,0,304,303,1,0,0,0,305,308,1,0,0,0,306,
        304,1,0,0,0,306,307,1,0,0,0,307,309,1,0,0,0,308,306,1,0,0,0,309,
        316,5,4,0,0,310,312,5,44,0,0,311,313,3,16,8,0,312,311,1,0,0,0,312,
        313,1,0,0,0,313,314,1,0,0,0,314,316,5,5,0,0,315,259,1,0,0,0,315,
        260,1,0,0,0,315,263,1,0,0,0,315,267,1,0,0,0,315,273,1,0,0,0,315,
        279,1,0,0,0,315,287,1,0,0,0,315,302,1,0,0,0,315,310,1,0,0,0,316,
        41,1,0,0,0,34,45,55,61,72,77,84,91,96,103,116,138,147,154,162,170,
        178,186,194,200,208,215,218,222,234,237,243,250,257,290,294,298,
        306,312,315
    ]

class juraParser ( Parser ):

    grammarFileName = "jura.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'class'", "'extends'", "'{'", "'}'", 
                     "';'", "'('", "')'", "'void'", "','", "'boolean'", 
                     "'int'", "'Main'", "'public'", "'static'", "'main'", 
                     "'String'", "'['", "']'", "'='", "'||'", "'&&'", "'=='", 
                     "'!='", "'<'", "'<='", "'>'", "'>='", "'instanceof'", 
                     "'+'", "'-'", "'*'", "'/'", "'%'", "'!'", "'.'", "'true'", 
                     "'false'", "'this'", "'null'", "'new'", "'if'", "'else'", 
                     "'for'", "'return'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "IDENT", "INTEGER", "STRING", "WS", "COMMENT", 
                      "BLOCK_COMMENT" ]

    RULE_file = 0
    RULE_class = 1
    RULE_decl = 2
    RULE_constructor = 3
    RULE_method = 4
    RULE_params = 5
    RULE_type = 6
    RULE_class_Main = 7
    RULE_expr = 8
    RULE_orExpr = 9
    RULE_andExpr = 10
    RULE_equalityExpr = 11
    RULE_relationalExpr = 12
    RULE_additiveExpr = 13
    RULE_multiplicativeExpr = 14
    RULE_unaryExpr = 15
    RULE_castExpr = 16
    RULE_pointExpr = 17
    RULE_finalExpr = 18
    RULE_lexpr = 19
    RULE_stmt = 20

    ruleNames =  [ "file", "class", "decl", "constructor", "method", "params", 
                   "type", "class_Main", "expr", "orExpr", "andExpr", "equalityExpr", 
                   "relationalExpr", "additiveExpr", "multiplicativeExpr", 
                   "unaryExpr", "castExpr", "pointExpr", "finalExpr", "lexpr", 
                   "stmt" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    T__34=35
    T__35=36
    T__36=37
    T__37=38
    T__38=39
    T__39=40
    T__40=41
    T__41=42
    T__42=43
    T__43=44
    IDENT=45
    INTEGER=46
    STRING=47
    WS=48
    COMMENT=49
    BLOCK_COMMENT=50

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class FileContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def class_Main(self):
            return self.getTypedRuleContext(juraParser.Class_MainContext,0)


        def EOF(self):
            return self.getToken(juraParser.EOF, 0)

        def class_(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ClassContext)
            else:
                return self.getTypedRuleContext(juraParser.ClassContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_file

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFile" ):
                listener.enterFile(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFile" ):
                listener.exitFile(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFile" ):
                return visitor.visitFile(self)
            else:
                return visitor.visitChildren(self)




    def file_(self):

        localctx = juraParser.FileContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_file)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 45
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 42
                    self.class_() 
                self.state = 47
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 48
            self.class_Main()
            self.state = 49
            self.match(juraParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClassContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(juraParser.IDENT)
            else:
                return self.getToken(juraParser.IDENT, i)

        def decl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.DeclContext)
            else:
                return self.getTypedRuleContext(juraParser.DeclContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_class

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClass" ):
                listener.enterClass(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClass" ):
                listener.exitClass(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClass" ):
                return visitor.visitClass(self)
            else:
                return visitor.visitChildren(self)




    def class_(self):

        localctx = juraParser.ClassContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_class)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 51
            self.match(juraParser.T__0)
            self.state = 52
            self.match(juraParser.IDENT)
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 53
                self.match(juraParser.T__1)
                self.state = 54
                self.match(juraParser.IDENT)


            self.state = 57
            self.match(juraParser.T__2)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372092160) != 0):
                self.state = 58
                self.decl()
                self.state = 63
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 64
            self.match(juraParser.T__3)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def constructor(self):
            return self.getTypedRuleContext(juraParser.ConstructorContext,0)


        def method(self):
            return self.getTypedRuleContext(juraParser.MethodContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_decl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDecl" ):
                listener.enterDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDecl" ):
                listener.exitDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDecl" ):
                return visitor.visitDecl(self)
            else:
                return visitor.visitChildren(self)




    def decl(self):

        localctx = juraParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_decl)
        try:
            self.state = 72
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 66
                self.type_()
                self.state = 67
                self.match(juraParser.IDENT)
                self.state = 68
                self.match(juraParser.T__4)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 70
                self.constructor()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 71
                self.method()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def params(self):
            return self.getTypedRuleContext(juraParser.ParamsContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.StmtContext)
            else:
                return self.getTypedRuleContext(juraParser.StmtContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_constructor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConstructor" ):
                listener.enterConstructor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConstructor" ):
                listener.exitConstructor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConstructor" ):
                return visitor.visitConstructor(self)
            else:
                return visitor.visitChildren(self)




    def constructor(self):

        localctx = juraParser.ConstructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_constructor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 74
            self.match(juraParser.IDENT)
            self.state = 75
            self.match(juraParser.T__5)
            self.state = 77
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372091904) != 0):
                self.state = 76
                self.params()


            self.state = 79
            self.match(juraParser.T__6)
            self.state = 80
            self.match(juraParser.T__2)
            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 277026464337000) != 0):
                self.state = 81
                self.stmt()
                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 87
            self.match(juraParser.T__3)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethodContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def params(self):
            return self.getTypedRuleContext(juraParser.ParamsContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.StmtContext)
            else:
                return self.getTypedRuleContext(juraParser.StmtContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_method

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMethod" ):
                listener.enterMethod(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMethod" ):
                listener.exitMethod(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMethod" ):
                return visitor.visitMethod(self)
            else:
                return visitor.visitChildren(self)




    def method(self):

        localctx = juraParser.MethodContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_method)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 91
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10, 11, 45]:
                self.state = 89
                self.type_()
                pass
            elif token in [8]:
                self.state = 90
                self.match(juraParser.T__7)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 93
            self.match(juraParser.IDENT)
            self.state = 94
            self.match(juraParser.T__5)
            self.state = 96
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372091904) != 0):
                self.state = 95
                self.params()


            self.state = 98
            self.match(juraParser.T__6)
            self.state = 99
            self.match(juraParser.T__2)
            self.state = 103
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 277026464337000) != 0):
                self.state = 100
                self.stmt()
                self.state = 105
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 106
            self.match(juraParser.T__3)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def type_(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.TypeContext)
            else:
                return self.getTypedRuleContext(juraParser.TypeContext,i)


        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(juraParser.IDENT)
            else:
                return self.getToken(juraParser.IDENT, i)

        def getRuleIndex(self):
            return juraParser.RULE_params

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParams" ):
                listener.enterParams(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParams" ):
                listener.exitParams(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParams" ):
                return visitor.visitParams(self)
            else:
                return visitor.visitChildren(self)




    def params(self):

        localctx = juraParser.ParamsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_params)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            self.type_()
            self.state = 109
            self.match(juraParser.IDENT)
            self.state = 116
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==9:
                self.state = 110
                self.match(juraParser.T__8)
                self.state = 111
                self.type_()
                self.state = 112
                self.match(juraParser.IDENT)
                self.state = 118
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def getRuleIndex(self):
            return juraParser.RULE_type

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterType" ):
                listener.enterType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitType" ):
                listener.exitType(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitType" ):
                return visitor.visitType(self)
            else:
                return visitor.visitChildren(self)




    def type_(self):

        localctx = juraParser.TypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 119
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372091904) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Class_MainContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.StmtContext)
            else:
                return self.getTypedRuleContext(juraParser.StmtContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_class_Main

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClass_Main" ):
                listener.enterClass_Main(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClass_Main" ):
                listener.exitClass_Main(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClass_Main" ):
                return visitor.visitClass_Main(self)
            else:
                return visitor.visitChildren(self)




    def class_Main(self):

        localctx = juraParser.Class_MainContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_class_Main)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            self.match(juraParser.T__0)
            self.state = 122
            self.match(juraParser.T__11)
            self.state = 123
            self.match(juraParser.T__2)
            self.state = 124
            self.match(juraParser.T__12)
            self.state = 125
            self.match(juraParser.T__13)
            self.state = 126
            self.match(juraParser.T__7)
            self.state = 127
            self.match(juraParser.T__14)
            self.state = 128
            self.match(juraParser.T__5)
            self.state = 129
            self.match(juraParser.T__15)
            self.state = 130
            self.match(juraParser.IDENT)
            self.state = 131
            self.match(juraParser.T__16)
            self.state = 132
            self.match(juraParser.T__17)
            self.state = 133
            self.match(juraParser.T__6)
            self.state = 134
            self.match(juraParser.T__2)
            self.state = 138
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 277026464337000) != 0):
                self.state = 135
                self.stmt()
                self.state = 140
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 141
            self.match(juraParser.T__3)
            self.state = 142
            self.match(juraParser.T__3)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orExpr(self):
            return self.getTypedRuleContext(juraParser.OrExprContext,0)


        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = juraParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_expr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 144
            self.orExpr()
            self.state = 147
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==19:
                self.state = 145
                self.match(juraParser.T__18)
                self.state = 146
                self.expr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.AndExprContext)
            else:
                return self.getTypedRuleContext(juraParser.AndExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_orExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrExpr" ):
                listener.enterOrExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrExpr" ):
                listener.exitOrExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpr" ):
                return visitor.visitOrExpr(self)
            else:
                return visitor.visitChildren(self)




    def orExpr(self):

        localctx = juraParser.OrExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_orExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 149
            self.andExpr()
            self.state = 154
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==20:
                self.state = 150
                self.match(juraParser.T__19)
                self.state = 151
                self.andExpr()
                self.state = 156
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def equalityExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.EqualityExprContext)
            else:
                return self.getTypedRuleContext(juraParser.EqualityExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_andExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndExpr" ):
                listener.enterAndExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndExpr" ):
                listener.exitAndExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpr" ):
                return visitor.visitAndExpr(self)
            else:
                return visitor.visitChildren(self)




    def andExpr(self):

        localctx = juraParser.AndExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_andExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 157
            self.equalityExpr()
            self.state = 162
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==21:
                self.state = 158
                self.match(juraParser.T__20)
                self.state = 159
                self.equalityExpr()
                self.state = 164
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EqualityExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relationalExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.RelationalExprContext)
            else:
                return self.getTypedRuleContext(juraParser.RelationalExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_equalityExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqualityExpr" ):
                listener.enterEqualityExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqualityExpr" ):
                listener.exitEqualityExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqualityExpr" ):
                return visitor.visitEqualityExpr(self)
            else:
                return visitor.visitChildren(self)




    def equalityExpr(self):

        localctx = juraParser.EqualityExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_equalityExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 165
            self.relationalExpr()
            self.state = 170
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==22 or _la==23:
                self.state = 166
                _la = self._input.LA(1)
                if not(_la==22 or _la==23):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 167
                self.relationalExpr()
                self.state = 172
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RelationalExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def additiveExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.AdditiveExprContext)
            else:
                return self.getTypedRuleContext(juraParser.AdditiveExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_relationalExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelationalExpr" ):
                listener.enterRelationalExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelationalExpr" ):
                listener.exitRelationalExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelationalExpr" ):
                return visitor.visitRelationalExpr(self)
            else:
                return visitor.visitChildren(self)




    def relationalExpr(self):

        localctx = juraParser.RelationalExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_relationalExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 173
            self.additiveExpr()
            self.state = 178
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 520093696) != 0):
                self.state = 174
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 520093696) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 175
                self.additiveExpr()
                self.state = 180
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AdditiveExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def multiplicativeExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.MultiplicativeExprContext)
            else:
                return self.getTypedRuleContext(juraParser.MultiplicativeExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_additiveExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAdditiveExpr" ):
                listener.enterAdditiveExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAdditiveExpr" ):
                listener.exitAdditiveExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAdditiveExpr" ):
                return visitor.visitAdditiveExpr(self)
            else:
                return visitor.visitChildren(self)




    def additiveExpr(self):

        localctx = juraParser.AdditiveExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_additiveExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 181
            self.multiplicativeExpr()
            self.state = 186
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==29 or _la==30:
                self.state = 182
                _la = self._input.LA(1)
                if not(_la==29 or _la==30):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 183
                self.multiplicativeExpr()
                self.state = 188
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultiplicativeExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.UnaryExprContext)
            else:
                return self.getTypedRuleContext(juraParser.UnaryExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_multiplicativeExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultiplicativeExpr" ):
                listener.enterMultiplicativeExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultiplicativeExpr" ):
                listener.exitMultiplicativeExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplicativeExpr" ):
                return visitor.visitMultiplicativeExpr(self)
            else:
                return visitor.visitChildren(self)




    def multiplicativeExpr(self):

        localctx = juraParser.MultiplicativeExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_multiplicativeExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 189
            self.unaryExpr()
            self.state = 194
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 15032385536) != 0):
                self.state = 190
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 15032385536) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 191
                self.unaryExpr()
                self.state = 196
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnaryExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpr(self):
            return self.getTypedRuleContext(juraParser.UnaryExprContext,0)


        def castExpr(self):
            return self.getTypedRuleContext(juraParser.CastExprContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_unaryExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnaryExpr" ):
                listener.enterUnaryExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnaryExpr" ):
                listener.exitUnaryExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpr" ):
                return visitor.visitUnaryExpr(self)
            else:
                return visitor.visitChildren(self)




    def unaryExpr(self):

        localctx = juraParser.UnaryExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_unaryExpr)
        self._la = 0 # Token type
        try:
            self.state = 200
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [30, 34]:
                self.enterOuterAlt(localctx, 1)
                self.state = 197
                _la = self._input.LA(1)
                if not(_la==30 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 198
                self.unaryExpr()
                pass
            elif token in [6, 36, 37, 38, 39, 40, 45, 46, 47]:
                self.enterOuterAlt(localctx, 2)
                self.state = 199
                self.castExpr()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CastExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def unaryExpr(self):
            return self.getTypedRuleContext(juraParser.UnaryExprContext,0)


        def pointExpr(self):
            return self.getTypedRuleContext(juraParser.PointExprContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_castExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCastExpr" ):
                listener.enterCastExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCastExpr" ):
                listener.exitCastExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCastExpr" ):
                return visitor.visitCastExpr(self)
            else:
                return visitor.visitChildren(self)




    def castExpr(self):

        localctx = juraParser.CastExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_castExpr)
        try:
            self.state = 208
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,19,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 202
                self.match(juraParser.T__5)
                self.state = 203
                self.type_()
                self.state = 204
                self.match(juraParser.T__6)
                self.state = 205
                self.unaryExpr()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 207
                self.pointExpr()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PointExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def finalExpr(self):
            return self.getTypedRuleContext(juraParser.FinalExprContext,0)


        def IDENT(self, i:int=None):
            if i is None:
                return self.getTokens(juraParser.IDENT)
            else:
                return self.getToken(juraParser.IDENT, i)

        def lexpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.LexprContext)
            else:
                return self.getTypedRuleContext(juraParser.LexprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_pointExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPointExpr" ):
                listener.enterPointExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPointExpr" ):
                listener.exitPointExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPointExpr" ):
                return visitor.visitPointExpr(self)
            else:
                return visitor.visitChildren(self)




    def pointExpr(self):

        localctx = juraParser.PointExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_pointExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 210
            self.finalExpr()
            self.state = 222
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==35:
                self.state = 211
                self.match(juraParser.T__34)
                self.state = 212
                self.match(juraParser.IDENT)
                self.state = 218
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==6:
                    self.state = 213
                    self.match(juraParser.T__5)
                    self.state = 215
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                        self.state = 214
                        self.lexpr()


                    self.state = 217
                    self.match(juraParser.T__6)


                self.state = 224
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FinalExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTEGER(self):
            return self.getToken(juraParser.INTEGER, 0)

        def STRING(self):
            return self.getToken(juraParser.STRING, 0)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def lexpr(self):
            return self.getTypedRuleContext(juraParser.LexprContext,0)


        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_finalExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFinalExpr" ):
                listener.enterFinalExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFinalExpr" ):
                listener.exitFinalExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFinalExpr" ):
                return visitor.visitFinalExpr(self)
            else:
                return visitor.visitChildren(self)




    def finalExpr(self):

        localctx = juraParser.FinalExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_finalExpr)
        self._la = 0 # Token type
        try:
            self.state = 250
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [46]:
                self.enterOuterAlt(localctx, 1)
                self.state = 225
                self.match(juraParser.INTEGER)
                pass
            elif token in [47]:
                self.enterOuterAlt(localctx, 2)
                self.state = 226
                self.match(juraParser.STRING)
                pass
            elif token in [36]:
                self.enterOuterAlt(localctx, 3)
                self.state = 227
                self.match(juraParser.T__35)
                pass
            elif token in [37]:
                self.enterOuterAlt(localctx, 4)
                self.state = 228
                self.match(juraParser.T__36)
                pass
            elif token in [38]:
                self.enterOuterAlt(localctx, 5)
                self.state = 229
                self.match(juraParser.T__37)
                pass
            elif token in [39]:
                self.enterOuterAlt(localctx, 6)
                self.state = 230
                self.match(juraParser.T__38)
                pass
            elif token in [45]:
                self.enterOuterAlt(localctx, 7)
                self.state = 231
                self.match(juraParser.IDENT)
                self.state = 237
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==6:
                    self.state = 232
                    self.match(juraParser.T__5)
                    self.state = 234
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                        self.state = 233
                        self.lexpr()


                    self.state = 236
                    self.match(juraParser.T__6)


                pass
            elif token in [40]:
                self.enterOuterAlt(localctx, 8)
                self.state = 239
                self.match(juraParser.T__39)
                self.state = 240
                self.match(juraParser.IDENT)
                self.state = 241
                self.match(juraParser.T__5)
                self.state = 243
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                    self.state = 242
                    self.lexpr()


                self.state = 245
                self.match(juraParser.T__6)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 9)
                self.state = 246
                self.match(juraParser.T__5)
                self.state = 247
                self.expr()
                self.state = 248
                self.match(juraParser.T__6)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LexprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def lexpr(self):
            return self.getTypedRuleContext(juraParser.LexprContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_lexpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLexpr" ):
                listener.enterLexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLexpr" ):
                listener.exitLexpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLexpr" ):
                return visitor.visitLexpr(self)
            else:
                return visitor.visitChildren(self)




    def lexpr(self):

        localctx = juraParser.LexprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_lexpr)
        try:
            self.state = 257
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,27,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 252
                self.expr()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 253
                self.expr()
                self.state = 254
                self.match(juraParser.T__8)
                self.state = 255
                self.lexpr()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return juraParser.RULE_stmt

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class IfStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def stmt(self):
            return self.getTypedRuleContext(juraParser.StmtContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStmt" ):
                listener.enterIfStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStmt" ):
                listener.exitIfStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)


    class ExprStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExprStmt" ):
                listener.enterExprStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExprStmt" ):
                listener.exitExprStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprStmt" ):
                return visitor.visitExprStmt(self)
            else:
                return visitor.visitChildren(self)


    class IfElseStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.StmtContext)
            else:
                return self.getTypedRuleContext(juraParser.StmtContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfElseStmt" ):
                listener.enterIfElseStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfElseStmt" ):
                listener.exitIfElseStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfElseStmt" ):
                return visitor.visitIfElseStmt(self)
            else:
                return visitor.visitChildren(self)


    class VarDeclStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarDeclStmt" ):
                listener.enterVarDeclStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarDeclStmt" ):
                listener.exitVarDeclStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarDeclStmt" ):
                return visitor.visitVarDeclStmt(self)
            else:
                return visitor.visitChildren(self)


    class BlockStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.StmtContext)
            else:
                return self.getTypedRuleContext(juraParser.StmtContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlockStmt" ):
                listener.enterBlockStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlockStmt" ):
                listener.exitBlockStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlockStmt" ):
                return visitor.visitBlockStmt(self)
            else:
                return visitor.visitChildren(self)


    class EmptyStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEmptyStmt" ):
                listener.enterEmptyStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEmptyStmt" ):
                listener.exitEmptyStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEmptyStmt" ):
                return visitor.visitEmptyStmt(self)
            else:
                return visitor.visitChildren(self)


    class ForStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def stmt(self):
            return self.getTypedRuleContext(juraParser.StmtContext,0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForStmt" ):
                listener.enterForStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForStmt" ):
                listener.exitForStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)


    class ReturnStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturnStmt" ):
                listener.enterReturnStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturnStmt" ):
                listener.exitReturnStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStmt" ):
                return visitor.visitReturnStmt(self)
            else:
                return visitor.visitChildren(self)


    class VarDeclAssignStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)
        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarDeclAssignStmt" ):
                listener.enterVarDeclAssignStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarDeclAssignStmt" ):
                listener.exitVarDeclAssignStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarDeclAssignStmt" ):
                return visitor.visitVarDeclAssignStmt(self)
            else:
                return visitor.visitChildren(self)



    def stmt(self):

        localctx = juraParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_stmt)
        self._la = 0 # Token type
        try:
            self.state = 315
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                localctx = juraParser.EmptyStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 259
                self.match(juraParser.T__4)
                pass

            elif la_ == 2:
                localctx = juraParser.ExprStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 260
                self.expr()
                self.state = 261
                self.match(juraParser.T__4)
                pass

            elif la_ == 3:
                localctx = juraParser.VarDeclStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 263
                self.type_()
                self.state = 264
                self.match(juraParser.IDENT)
                self.state = 265
                self.match(juraParser.T__4)
                pass

            elif la_ == 4:
                localctx = juraParser.VarDeclAssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 267
                self.type_()
                self.state = 268
                self.match(juraParser.IDENT)
                self.state = 269
                self.match(juraParser.T__18)
                self.state = 270
                self.expr()
                self.state = 271
                self.match(juraParser.T__4)
                pass

            elif la_ == 5:
                localctx = juraParser.IfStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 273
                self.match(juraParser.T__40)
                self.state = 274
                self.match(juraParser.T__5)
                self.state = 275
                self.expr()
                self.state = 276
                self.match(juraParser.T__6)
                self.state = 277
                self.stmt()
                pass

            elif la_ == 6:
                localctx = juraParser.IfElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 279
                self.match(juraParser.T__40)
                self.state = 280
                self.match(juraParser.T__5)
                self.state = 281
                self.expr()
                self.state = 282
                self.match(juraParser.T__6)
                self.state = 283
                self.stmt()
                self.state = 284
                self.match(juraParser.T__41)
                self.state = 285
                self.stmt()
                pass

            elif la_ == 7:
                localctx = juraParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 287
                self.match(juraParser.T__42)
                self.state = 288
                self.match(juraParser.T__5)
                self.state = 290
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                    self.state = 289
                    self.expr()


                self.state = 292
                self.match(juraParser.T__4)
                self.state = 294
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                    self.state = 293
                    self.expr()


                self.state = 296
                self.match(juraParser.T__4)
                self.state = 298
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                    self.state = 297
                    self.expr()


                self.state = 300
                self.match(juraParser.T__6)
                self.state = 301
                self.stmt()
                pass

            elif la_ == 8:
                localctx = juraParser.BlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 302
                self.match(juraParser.T__2)
                self.state = 306
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 277026464337000) != 0):
                    self.state = 303
                    self.stmt()
                    self.state = 308
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 309
                self.match(juraParser.T__3)
                pass

            elif la_ == 9:
                localctx = juraParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 310
                self.match(juraParser.T__43)
                self.state = 312
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 248439162011712) != 0):
                    self.state = 311
                    self.expr()


                self.state = 314
                self.match(juraParser.T__4)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





