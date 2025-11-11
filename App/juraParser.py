# Generated from jura.g4 by ANTLR 4.13.1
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
        4,1,55,274,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,1,0,5,0,26,8,0,10,
        0,12,0,29,9,0,1,0,1,0,1,0,1,1,1,1,1,1,1,1,3,1,38,8,1,1,1,1,1,5,1,
        42,8,1,10,1,12,1,45,9,1,1,1,1,1,1,2,1,2,1,2,1,2,1,2,1,2,3,2,55,8,
        2,1,3,1,3,1,3,3,3,60,8,3,1,3,1,3,1,3,5,3,65,8,3,10,3,12,3,68,9,3,
        1,3,1,3,1,4,1,4,3,4,74,8,4,1,4,1,4,1,4,3,4,79,8,4,1,4,1,4,1,4,5,
        4,84,8,4,10,4,12,4,87,9,4,1,4,1,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,3,5,99,8,5,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,
        1,7,1,7,1,7,1,7,5,7,118,8,7,10,7,12,7,121,9,7,1,7,1,7,1,7,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,141,8,
        8,1,8,1,8,1,8,1,8,1,8,3,8,148,8,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,
        8,157,8,8,1,8,1,8,1,8,1,8,3,8,163,8,8,1,8,1,8,1,8,1,8,1,8,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,196,8,8,1,8,1,8,1,8,1,8,5,
        8,202,8,8,10,8,12,8,205,9,8,1,9,1,9,1,10,1,10,1,10,1,10,1,10,3,10,
        214,8,10,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,
        1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,
        1,11,1,11,1,11,1,11,1,11,1,11,1,11,3,11,247,8,11,1,11,1,11,3,11,
        251,8,11,1,11,1,11,3,11,255,8,11,1,11,1,11,1,11,1,11,5,11,261,8,
        11,10,11,12,11,264,9,11,1,11,1,11,1,11,3,11,269,8,11,1,11,3,11,272,
        8,11,1,11,0,1,16,12,0,2,4,6,8,10,12,14,16,18,20,22,0,6,2,0,10,11,
        45,45,1,0,28,30,2,0,27,27,31,31,1,0,32,35,1,0,37,38,2,0,27,35,37,
        40,313,0,27,1,0,0,0,2,33,1,0,0,0,4,54,1,0,0,0,6,56,1,0,0,0,8,73,
        1,0,0,0,10,98,1,0,0,0,12,100,1,0,0,0,14,102,1,0,0,0,16,162,1,0,0,
        0,18,206,1,0,0,0,20,213,1,0,0,0,22,271,1,0,0,0,24,26,3,2,1,0,25,
        24,1,0,0,0,26,29,1,0,0,0,27,25,1,0,0,0,27,28,1,0,0,0,28,30,1,0,0,
        0,29,27,1,0,0,0,30,31,3,14,7,0,31,32,5,0,0,1,32,1,1,0,0,0,33,34,
        5,1,0,0,34,37,5,45,0,0,35,36,5,2,0,0,36,38,5,45,0,0,37,35,1,0,0,
        0,37,38,1,0,0,0,38,39,1,0,0,0,39,43,5,3,0,0,40,42,3,4,2,0,41,40,
        1,0,0,0,42,45,1,0,0,0,43,41,1,0,0,0,43,44,1,0,0,0,44,46,1,0,0,0,
        45,43,1,0,0,0,46,47,5,4,0,0,47,3,1,0,0,0,48,49,3,12,6,0,49,50,5,
        45,0,0,50,51,5,5,0,0,51,55,1,0,0,0,52,55,3,6,3,0,53,55,3,8,4,0,54,
        48,1,0,0,0,54,52,1,0,0,0,54,53,1,0,0,0,55,5,1,0,0,0,56,57,5,45,0,
        0,57,59,5,6,0,0,58,60,3,10,5,0,59,58,1,0,0,0,59,60,1,0,0,0,60,61,
        1,0,0,0,61,62,5,7,0,0,62,66,5,3,0,0,63,65,3,22,11,0,64,63,1,0,0,
        0,65,68,1,0,0,0,66,64,1,0,0,0,66,67,1,0,0,0,67,69,1,0,0,0,68,66,
        1,0,0,0,69,70,5,4,0,0,70,7,1,0,0,0,71,74,3,12,6,0,72,74,5,8,0,0,
        73,71,1,0,0,0,73,72,1,0,0,0,74,75,1,0,0,0,75,76,5,45,0,0,76,78,5,
        6,0,0,77,79,3,10,5,0,78,77,1,0,0,0,78,79,1,0,0,0,79,80,1,0,0,0,80,
        81,5,7,0,0,81,85,5,3,0,0,82,84,3,22,11,0,83,82,1,0,0,0,84,87,1,0,
        0,0,85,83,1,0,0,0,85,86,1,0,0,0,86,88,1,0,0,0,87,85,1,0,0,0,88,89,
        5,4,0,0,89,9,1,0,0,0,90,91,3,12,6,0,91,92,5,45,0,0,92,99,1,0,0,0,
        93,94,3,12,6,0,94,95,5,45,0,0,95,96,5,9,0,0,96,97,3,10,5,0,97,99,
        1,0,0,0,98,90,1,0,0,0,98,93,1,0,0,0,99,11,1,0,0,0,100,101,7,0,0,
        0,101,13,1,0,0,0,102,103,5,1,0,0,103,104,5,12,0,0,104,105,5,3,0,
        0,105,106,5,13,0,0,106,107,5,14,0,0,107,108,5,8,0,0,108,109,5,15,
        0,0,109,110,5,6,0,0,110,111,5,16,0,0,111,112,5,45,0,0,112,113,5,
        17,0,0,113,114,5,18,0,0,114,115,5,7,0,0,115,119,5,3,0,0,116,118,
        3,22,11,0,117,116,1,0,0,0,118,121,1,0,0,0,119,117,1,0,0,0,119,120,
        1,0,0,0,120,122,1,0,0,0,121,119,1,0,0,0,122,123,5,4,0,0,123,124,
        5,4,0,0,124,15,1,0,0,0,125,126,6,8,-1,0,126,163,5,46,0,0,127,163,
        5,52,0,0,128,163,5,19,0,0,129,163,5,20,0,0,130,131,5,6,0,0,131,132,
        3,16,8,0,132,133,5,7,0,0,133,163,1,0,0,0,134,163,5,21,0,0,135,163,
        5,22,0,0,136,163,5,45,0,0,137,138,5,45,0,0,138,140,5,6,0,0,139,141,
        3,20,10,0,140,139,1,0,0,0,140,141,1,0,0,0,141,142,1,0,0,0,142,163,
        5,7,0,0,143,144,5,25,0,0,144,145,5,45,0,0,145,147,5,6,0,0,146,148,
        3,20,10,0,147,146,1,0,0,0,147,148,1,0,0,0,148,149,1,0,0,0,149,163,
        5,7,0,0,150,157,5,26,0,0,151,157,5,27,0,0,152,153,5,6,0,0,153,154,
        3,12,6,0,154,155,5,7,0,0,155,157,1,0,0,0,156,150,1,0,0,0,156,151,
        1,0,0,0,156,152,1,0,0,0,157,158,1,0,0,0,158,163,3,16,8,9,159,160,
        5,45,0,0,160,161,5,24,0,0,161,163,3,16,8,1,162,125,1,0,0,0,162,127,
        1,0,0,0,162,128,1,0,0,0,162,129,1,0,0,0,162,130,1,0,0,0,162,134,
        1,0,0,0,162,135,1,0,0,0,162,136,1,0,0,0,162,137,1,0,0,0,162,143,
        1,0,0,0,162,156,1,0,0,0,162,159,1,0,0,0,163,203,1,0,0,0,164,165,
        10,13,0,0,165,166,5,23,0,0,166,167,5,45,0,0,167,168,5,24,0,0,168,
        202,3,16,8,14,169,170,10,8,0,0,170,171,7,1,0,0,171,202,3,16,8,9,
        172,173,10,7,0,0,173,174,7,2,0,0,174,202,3,16,8,8,175,176,10,6,0,
        0,176,177,7,3,0,0,177,202,3,16,8,7,178,179,10,4,0,0,179,180,7,4,
        0,0,180,202,3,16,8,5,181,182,10,3,0,0,182,183,5,39,0,0,183,202,3,
        16,8,4,184,185,10,2,0,0,185,186,5,40,0,0,186,202,3,16,8,3,187,188,
        10,14,0,0,188,189,5,23,0,0,189,202,5,45,0,0,190,191,10,11,0,0,191,
        192,5,23,0,0,192,193,5,45,0,0,193,195,5,6,0,0,194,196,3,20,10,0,
        195,194,1,0,0,0,195,196,1,0,0,0,196,197,1,0,0,0,197,202,5,7,0,0,
        198,199,10,5,0,0,199,200,5,36,0,0,200,202,3,12,6,0,201,164,1,0,0,
        0,201,169,1,0,0,0,201,172,1,0,0,0,201,175,1,0,0,0,201,178,1,0,0,
        0,201,181,1,0,0,0,201,184,1,0,0,0,201,187,1,0,0,0,201,190,1,0,0,
        0,201,198,1,0,0,0,202,205,1,0,0,0,203,201,1,0,0,0,203,204,1,0,0,
        0,204,17,1,0,0,0,205,203,1,0,0,0,206,207,7,5,0,0,207,19,1,0,0,0,
        208,214,3,16,8,0,209,210,3,16,8,0,210,211,5,9,0,0,211,212,3,16,8,
        0,212,214,1,0,0,0,213,208,1,0,0,0,213,209,1,0,0,0,214,21,1,0,0,0,
        215,272,5,5,0,0,216,217,3,16,8,0,217,218,5,5,0,0,218,272,1,0,0,0,
        219,220,3,12,6,0,220,221,5,45,0,0,221,222,5,5,0,0,222,272,1,0,0,
        0,223,224,3,12,6,0,224,225,5,45,0,0,225,226,5,24,0,0,226,227,3,16,
        8,0,227,228,5,5,0,0,228,272,1,0,0,0,229,230,5,41,0,0,230,231,5,6,
        0,0,231,232,3,16,8,0,232,233,5,7,0,0,233,234,3,22,11,0,234,272,1,
        0,0,0,235,236,5,41,0,0,236,237,5,6,0,0,237,238,3,16,8,0,238,239,
        5,7,0,0,239,240,3,22,11,0,240,241,5,42,0,0,241,242,3,22,11,0,242,
        272,1,0,0,0,243,244,5,43,0,0,244,246,5,6,0,0,245,247,3,16,8,0,246,
        245,1,0,0,0,246,247,1,0,0,0,247,248,1,0,0,0,248,250,5,5,0,0,249,
        251,3,16,8,0,250,249,1,0,0,0,250,251,1,0,0,0,251,252,1,0,0,0,252,
        254,5,5,0,0,253,255,3,16,8,0,254,253,1,0,0,0,254,255,1,0,0,0,255,
        256,1,0,0,0,256,257,5,7,0,0,257,272,3,22,11,0,258,262,5,3,0,0,259,
        261,3,22,11,0,260,259,1,0,0,0,261,264,1,0,0,0,262,260,1,0,0,0,262,
        263,1,0,0,0,263,265,1,0,0,0,264,262,1,0,0,0,265,272,5,4,0,0,266,
        268,5,44,0,0,267,269,3,16,8,0,268,267,1,0,0,0,268,269,1,0,0,0,269,
        270,1,0,0,0,270,272,5,5,0,0,271,215,1,0,0,0,271,216,1,0,0,0,271,
        219,1,0,0,0,271,223,1,0,0,0,271,229,1,0,0,0,271,235,1,0,0,0,271,
        243,1,0,0,0,271,258,1,0,0,0,271,266,1,0,0,0,272,23,1,0,0,0,25,27,
        37,43,54,59,66,73,78,85,98,119,140,147,156,162,195,201,203,213,246,
        250,254,262,268,271
    ]

class juraParser ( Parser ):

    grammarFileName = "jura.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'class'", "'extends'", "'{'", "'}'", 
                     "';'", "'('", "')'", "'void'", "','", "'boolean'", 
                     "'int'", "'Main'", "'public'", "'static'", "'main'", 
                     "'String'", "'['", "']'", "'true'", "'false'", "'this'", 
                     "'null'", "'.'", "'='", "'new'", "'!'", "'-'", "'*'", 
                     "'/'", "'%'", "'+'", "'<'", "'<='", "'>'", "'>='", 
                     "'instanceof'", "'=='", "'!='", "'&&'", "'||'", "'if'", 
                     "'else'", "'for'", "'return'", "<INVALID>", "<INVALID>", 
                     "'_'", "<INVALID>", "<INVALID>", "'0'" ]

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
                      "<INVALID>", "IDENT", "INTEGER", "UNDERSCORE", "DIGIT", 
                      "ALPHA", "ZERO", "ONE_TO_NINE", "STRING", "WS", "COMMENT", 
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
    RULE_binop = 9
    RULE_lexpr = 10
    RULE_stmt = 11

    ruleNames =  [ "file", "class", "decl", "constructor", "method", "params", 
                   "type", "class_Main", "expr", "binop", "lexpr", "stmt" ]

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
    UNDERSCORE=47
    DIGIT=48
    ALPHA=49
    ZERO=50
    ONE_TO_NINE=51
    STRING=52
    WS=53
    COMMENT=54
    BLOCK_COMMENT=55

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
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

        # def IDENT(self):
        #     return self.getToken(juraParser.IDENT, 0)



    def file_(self):

        localctx = juraParser.FileContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_file)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 27
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 24
                    self.class_() 
                self.state = 29
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 30
            self.class_Main()
            self.state = 31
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




    def class_(self):

        localctx = juraParser.ClassContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_class)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 33
            self.match(juraParser.T__0)
            self.state = 34
            self.match(juraParser.IDENT)
            self.state = 37
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 35
                self.match(juraParser.T__1)
                self.state = 36
                self.match(juraParser.IDENT)


            self.state = 39
            self.match(juraParser.T__2)
            self.state = 43
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372092160) != 0):
                self.state = 40
                self.decl()
                self.state = 45
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 46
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




    def decl(self):

        localctx = juraParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_decl)
        try:
            self.state = 54
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 48
                self.type_()
                self.state = 49
                self.match(juraParser.IDENT)
                self.state = 50
                self.match(juraParser.T__4)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 52
                self.constructor()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 53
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




    def constructor(self):

        localctx = juraParser.ConstructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_constructor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            self.match(juraParser.IDENT)
            self.state = 57
            self.match(juraParser.T__5)
            self.state = 59
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372091904) != 0):
                self.state = 58
                self.params()


            self.state = 61
            self.match(juraParser.T__6)
            self.state = 62
            self.match(juraParser.T__2)
            self.state = 66
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4637740288707688) != 0):
                self.state = 63
                self.stmt()
                self.state = 68
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 69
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




    def method(self):

        localctx = juraParser.MethodContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_method)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10, 11, 45]:
                self.state = 71
                self.type_()
                pass
            elif token in [8]:
                self.state = 72
                self.match(juraParser.T__7)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 75
            self.match(juraParser.IDENT)
            self.state = 76
            self.match(juraParser.T__5)
            self.state = 78
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 35184372091904) != 0):
                self.state = 77
                self.params()


            self.state = 80
            self.match(juraParser.T__6)
            self.state = 81
            self.match(juraParser.T__2)
            self.state = 85
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4637740288707688) != 0):
                self.state = 82
                self.stmt()
                self.state = 87
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 88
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

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def params(self):
            return self.getTypedRuleContext(juraParser.ParamsContext,0)


        def getRuleIndex(self):
            return juraParser.RULE_params

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParams" ):
                listener.enterParams(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParams" ):
                listener.exitParams(self)




    def params(self):

        localctx = juraParser.ParamsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_params)
        try:
            self.state = 98
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 90
                self.type_()
                self.state = 91
                self.match(juraParser.IDENT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 93
                self.type_()
                self.state = 94
                self.match(juraParser.IDENT)
                self.state = 95
                self.match(juraParser.T__8)
                self.state = 96
                self.params()
                pass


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




    def type_(self):

        localctx = juraParser.TypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 100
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




    def class_Main(self):

        localctx = juraParser.Class_MainContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_class_Main)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 102
            self.match(juraParser.T__0)
            self.state = 103
            self.match(juraParser.T__11)
            self.state = 104
            self.match(juraParser.T__2)
            self.state = 105
            self.match(juraParser.T__12)
            self.state = 106
            self.match(juraParser.T__13)
            self.state = 107
            self.match(juraParser.T__7)
            self.state = 108
            self.match(juraParser.T__14)
            self.state = 109
            self.match(juraParser.T__5)
            self.state = 110
            self.match(juraParser.T__15)
            self.state = 111
            self.match(juraParser.IDENT)
            self.state = 112
            self.match(juraParser.T__16)
            self.state = 113
            self.match(juraParser.T__17)
            self.state = 114
            self.match(juraParser.T__6)
            self.state = 115
            self.match(juraParser.T__2)
            self.state = 119
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4637740288707688) != 0):
                self.state = 116
                self.stmt()
                self.state = 121
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 122
            self.match(juraParser.T__3)
            self.state = 123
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


        def getRuleIndex(self):
            return juraParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class AndExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndExpr" ):
                listener.enterAndExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndExpr" ):
                listener.exitAndExpr(self)


    class StringExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(juraParser.STRING, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStringExpr" ):
                listener.enterStringExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStringExpr" ):
                listener.exitStringExpr(self)


    class IdentExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentExpr" ):
                listener.enterIdentExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentExpr" ):
                listener.exitIdentExpr(self)


    class MultDivModExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultDivModExpr" ):
                listener.enterMultDivModExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultDivModExpr" ):
                listener.exitMultDivModExpr(self)


    class TrueExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTrueExpr" ):
                listener.enterTrueExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTrueExpr" ):
                listener.exitTrueExpr(self)


    class ObjectMethodCallExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)
        def lexpr(self):
            return self.getTypedRuleContext(juraParser.LexprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterObjectMethodCallExpr" ):
                listener.enterObjectMethodCallExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitObjectMethodCallExpr" ):
                listener.exitObjectMethodCallExpr(self)


    class InstanceofExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstanceofExpr" ):
                listener.enterInstanceofExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstanceofExpr" ):
                listener.exitInstanceofExpr(self)


    class PlusMinusExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPlusMinusExpr" ):
                listener.enterPlusMinusExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPlusMinusExpr" ):
                listener.exitPlusMinusExpr(self)


    class RelationalExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelationalExpr" ):
                listener.enterRelationalExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelationalExpr" ):
                listener.exitRelationalExpr(self)


    class PropertyAssignExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropertyAssignExpr" ):
                listener.enterPropertyAssignExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropertyAssignExpr" ):
                listener.exitPropertyAssignExpr(self)


    class UnaryExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def type_(self):
            return self.getTypedRuleContext(juraParser.TypeContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnaryExpr" ):
                listener.enterUnaryExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnaryExpr" ):
                listener.exitUnaryExpr(self)


    class OrExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrExpr" ):
                listener.enterOrExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrExpr" ):
                listener.exitOrExpr(self)


    class FalseExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFalseExpr" ):
                listener.enterFalseExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFalseExpr" ):
                listener.exitFalseExpr(self)


    class NullExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNullExpr" ):
                listener.enterNullExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNullExpr" ):
                listener.exitNullExpr(self)


    class AssignExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)
        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignExpr" ):
                listener.enterAssignExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignExpr" ):
                listener.exitAssignExpr(self)


    class IntegerExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INTEGER(self):
            return self.getToken(juraParser.INTEGER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIntegerExpr" ):
                listener.enterIntegerExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIntegerExpr" ):
                listener.exitIntegerExpr(self)


    class EqualityExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqualityExpr" ):
                listener.enterEqualityExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqualityExpr" ):
                listener.exitEqualityExpr(self)


    class NewExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)
        def lexpr(self):
            return self.getTypedRuleContext(juraParser.LexprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNewExpr" ):
                listener.enterNewExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNewExpr" ):
                listener.exitNewExpr(self)


    class FieldAccessExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFieldAccessExpr" ):
                listener.enterFieldAccessExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFieldAccessExpr" ):
                listener.exitFieldAccessExpr(self)


    class ParenExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(juraParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenExpr" ):
                listener.enterParenExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenExpr" ):
                listener.exitParenExpr(self)


    class ThisExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterThisExpr" ):
                listener.enterThisExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitThisExpr" ):
                listener.exitThisExpr(self)


    class MethodCallExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a juraParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENT(self):
            return self.getToken(juraParser.IDENT, 0)
        def lexpr(self):
            return self.getTypedRuleContext(juraParser.LexprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMethodCallExpr" ):
                listener.enterMethodCallExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMethodCallExpr" ):
                listener.exitMethodCallExpr(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = juraParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 16
        self.enterRecursionRule(localctx, 16, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 162
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,14,self._ctx)
            if la_ == 1:
                localctx = juraParser.IntegerExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 126
                self.match(juraParser.INTEGER)
                pass

            elif la_ == 2:
                localctx = juraParser.StringExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 127
                self.match(juraParser.STRING)
                pass

            elif la_ == 3:
                localctx = juraParser.TrueExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 128
                self.match(juraParser.T__18)
                pass

            elif la_ == 4:
                localctx = juraParser.FalseExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 129
                self.match(juraParser.T__19)
                pass

            elif la_ == 5:
                localctx = juraParser.ParenExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 130
                self.match(juraParser.T__5)
                self.state = 131
                self.expr(0)
                self.state = 132
                self.match(juraParser.T__6)
                pass

            elif la_ == 6:
                localctx = juraParser.ThisExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 134
                self.match(juraParser.T__20)
                pass

            elif la_ == 7:
                localctx = juraParser.NullExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 135
                self.match(juraParser.T__21)
                pass

            elif la_ == 8:
                localctx = juraParser.IdentExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 136
                self.match(juraParser.IDENT)
                pass

            elif la_ == 9:
                localctx = juraParser.MethodCallExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 137
                self.match(juraParser.IDENT)
                self.state = 138
                self.match(juraParser.T__5)
                self.state = 140
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 139
                    self.lexpr()


                self.state = 142
                self.match(juraParser.T__6)
                pass

            elif la_ == 10:
                localctx = juraParser.NewExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 143
                self.match(juraParser.T__24)
                self.state = 144
                self.match(juraParser.IDENT)
                self.state = 145
                self.match(juraParser.T__5)
                self.state = 147
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 146
                    self.lexpr()


                self.state = 149
                self.match(juraParser.T__6)
                pass

            elif la_ == 11:
                localctx = juraParser.UnaryExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 156
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [26]:
                    self.state = 150
                    self.match(juraParser.T__25)
                    pass
                elif token in [27]:
                    self.state = 151
                    self.match(juraParser.T__26)
                    pass
                elif token in [6]:
                    self.state = 152
                    self.match(juraParser.T__5)
                    self.state = 153
                    self.type_()
                    self.state = 154
                    self.match(juraParser.T__6)
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 158
                self.expr(9)
                pass

            elif la_ == 12:
                localctx = juraParser.AssignExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 159
                self.match(juraParser.IDENT)
                self.state = 160
                self.match(juraParser.T__23)
                self.state = 161
                self.expr(1)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 203
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,17,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 201
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,16,self._ctx)
                    if la_ == 1:
                        localctx = juraParser.PropertyAssignExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 164
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 165
                        self.match(juraParser.T__22)
                        self.state = 166
                        self.match(juraParser.IDENT)
                        self.state = 167
                        self.match(juraParser.T__23)
                        self.state = 168
                        self.expr(14)
                        pass

                    elif la_ == 2:
                        localctx = juraParser.MultDivModExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 169
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 170
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1879048192) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 171
                        self.expr(9)
                        pass

                    elif la_ == 3:
                        localctx = juraParser.PlusMinusExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 172
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 173
                        _la = self._input.LA(1)
                        if not(_la==27 or _la==31):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 174
                        self.expr(8)
                        pass

                    elif la_ == 4:
                        localctx = juraParser.RelationalExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 175
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 176
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 64424509440) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 177
                        self.expr(7)
                        pass

                    elif la_ == 5:
                        localctx = juraParser.EqualityExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 178
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 179
                        _la = self._input.LA(1)
                        if not(_la==37 or _la==38):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 180
                        self.expr(5)
                        pass

                    elif la_ == 6:
                        localctx = juraParser.AndExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 181
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 182
                        self.match(juraParser.T__38)
                        self.state = 183
                        self.expr(4)
                        pass

                    elif la_ == 7:
                        localctx = juraParser.OrExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 184
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 185
                        self.match(juraParser.T__39)
                        self.state = 186
                        self.expr(3)
                        pass

                    elif la_ == 8:
                        localctx = juraParser.FieldAccessExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 187
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 188
                        self.match(juraParser.T__22)
                        self.state = 189
                        self.match(juraParser.IDENT)
                        pass

                    elif la_ == 9:
                        localctx = juraParser.ObjectMethodCallExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 190
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 191
                        self.match(juraParser.T__22)
                        self.state = 192
                        self.match(juraParser.IDENT)
                        self.state = 193
                        self.match(juraParser.T__5)
                        self.state = 195
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                            self.state = 194
                            self.lexpr()


                        self.state = 197
                        self.match(juraParser.T__6)
                        pass

                    elif la_ == 10:
                        localctx = juraParser.InstanceofExprContext(self, juraParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 198
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 199
                        self.match(juraParser.T__35)
                        self.state = 200
                        self.type_()
                        pass

             
                self.state = 205
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,17,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class BinopContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return juraParser.RULE_binop

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBinop" ):
                listener.enterBinop(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBinop" ):
                listener.exitBinop(self)




    def binop(self):

        localctx = juraParser.BinopContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_binop)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 206
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2130169561088) != 0)):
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


    class LexprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(juraParser.ExprContext)
            else:
                return self.getTypedRuleContext(juraParser.ExprContext,i)


        def getRuleIndex(self):
            return juraParser.RULE_lexpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLexpr" ):
                listener.enterLexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLexpr" ):
                listener.exitLexpr(self)




    def lexpr(self):

        localctx = juraParser.LexprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_lexpr)
        try:
            self.state = 213
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,18,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 208
                self.expr(0)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 209
                self.expr(0)
                self.state = 210
                self.match(juraParser.T__8)
                self.state = 211
                self.expr(0)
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



    def stmt(self):

        localctx = juraParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_stmt)
        self._la = 0 # Token type
        try:
            self.state = 271
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                localctx = juraParser.EmptyStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 215
                self.match(juraParser.T__4)
                pass

            elif la_ == 2:
                localctx = juraParser.ExprStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 216
                self.expr(0)
                self.state = 217
                self.match(juraParser.T__4)
                pass

            elif la_ == 3:
                localctx = juraParser.VarDeclStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 219
                self.type_()
                self.state = 220
                self.match(juraParser.IDENT)
                self.state = 221
                self.match(juraParser.T__4)
                pass

            elif la_ == 4:
                localctx = juraParser.VarDeclAssignStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 223
                self.type_()
                self.state = 224
                self.match(juraParser.IDENT)
                self.state = 225
                self.match(juraParser.T__23)
                self.state = 226
                self.expr(0)
                self.state = 227
                self.match(juraParser.T__4)
                pass

            elif la_ == 5:
                localctx = juraParser.IfStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 229
                self.match(juraParser.T__40)
                self.state = 230
                self.match(juraParser.T__5)
                self.state = 231
                self.expr(0)
                self.state = 232
                self.match(juraParser.T__6)
                self.state = 233
                self.stmt()
                pass

            elif la_ == 6:
                localctx = juraParser.IfElseStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 235
                self.match(juraParser.T__40)
                self.state = 236
                self.match(juraParser.T__5)
                self.state = 237
                self.expr(0)
                self.state = 238
                self.match(juraParser.T__6)
                self.state = 239
                self.stmt()
                self.state = 240
                self.match(juraParser.T__41)
                self.state = 241
                self.stmt()
                pass

            elif la_ == 7:
                localctx = juraParser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 243
                self.match(juraParser.T__42)
                self.state = 244
                self.match(juraParser.T__5)
                self.state = 246
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 245
                    self.expr(0)


                self.state = 248
                self.match(juraParser.T__4)
                self.state = 250
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 249
                    self.expr(0)


                self.state = 252
                self.match(juraParser.T__4)
                self.state = 254
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 253
                    self.expr(0)


                self.state = 256
                self.match(juraParser.T__6)
                self.state = 257
                self.stmt()
                pass

            elif la_ == 8:
                localctx = juraParser.BlockStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 258
                self.match(juraParser.T__2)
                self.state = 262
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4637740288707688) != 0):
                    self.state = 259
                    self.stmt()
                    self.state = 264
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 265
                self.match(juraParser.T__3)
                pass

            elif la_ == 9:
                localctx = juraParser.ReturnStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 266
                self.match(juraParser.T__43)
                self.state = 268
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4609152986382400) != 0):
                    self.state = 267
                    self.expr(0)


                self.state = 270
                self.match(juraParser.T__4)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[8] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 8)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 2)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 14)
         

            if predIndex == 8:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 9:
                return self.precpred(self._ctx, 5)
         




