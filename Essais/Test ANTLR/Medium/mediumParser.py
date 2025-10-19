# Generated from medium.g4 by ANTLR 4.13.1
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
        4,1,4,27,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,1,0,1,1,1,1,1,1,
        1,1,1,1,1,1,3,1,18,8,1,1,2,1,2,1,2,3,2,23,8,2,1,3,1,3,1,3,0,0,4,
        0,2,4,6,0,0,24,0,8,1,0,0,0,2,17,1,0,0,0,4,22,1,0,0,0,6,24,1,0,0,
        0,8,9,3,2,1,0,9,10,5,0,0,1,10,1,1,0,0,0,11,12,3,4,2,0,12,13,5,1,
        0,0,13,14,3,6,3,0,14,15,6,1,-1,0,15,18,1,0,0,0,16,18,3,6,3,0,17,
        11,1,0,0,0,17,16,1,0,0,0,18,3,1,0,0,0,19,20,5,2,0,0,20,23,3,6,3,
        0,21,23,5,3,0,0,22,19,1,0,0,0,22,21,1,0,0,0,23,5,1,0,0,0,24,25,3,
        4,2,0,25,7,1,0,0,0,2,17,22
    ]

class mediumParser ( Parser ):

    grammarFileName = "medium.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'*'" ]

    symbolicNames = [ "<INVALID>", "EQUAL", "MULT", "IDF", "WS" ]

    RULE_s_prime = 0
    RULE_s = 1
    RULE_g = 2
    RULE_d = 3

    ruleNames =  [ "s_prime", "s", "g", "d" ]

    EOF = Token.EOF
    EQUAL=1
    MULT=2
    IDF=3
    WS=4

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None



        def reportError(self, msg):
            raise Exception(msg)



    class S_primeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def s(self):
            return self.getTypedRuleContext(mediumParser.SContext,0)


        def EOF(self):
            return self.getToken(mediumParser.EOF, 0)

        def getRuleIndex(self):
            return mediumParser.RULE_s_prime

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterS_prime" ):
                listener.enterS_prime(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitS_prime" ):
                listener.exitS_prime(self)




    def s_prime(self):

        localctx = mediumParser.S_primeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_s_prime)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.s()
            self.state = 9
            self.match(mediumParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def g(self):
            return self.getTypedRuleContext(mediumParser.GContext,0)


        def EQUAL(self):
            return self.getToken(mediumParser.EQUAL, 0)

        def d(self):
            return self.getTypedRuleContext(mediumParser.DContext,0)


        def getRuleIndex(self):
            return mediumParser.RULE_s

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterS" ):
                listener.enterS(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitS" ):
                listener.exitS(self)




    def s(self):

        localctx = mediumParser.SContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_s)
        try:
            self.state = 17
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,0,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 11
                self.g()
                self.state = 12
                self.match(mediumParser.EQUAL)
                self.state = 13
                self.d()
                 
                if hasattr(self, '_last_was_assign'): 
                  self.reportError("Multiple assignments not allowed") 
                  self._last_was_assign = True 

                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 16
                self.d()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MULT(self):
            return self.getToken(mediumParser.MULT, 0)

        def d(self):
            return self.getTypedRuleContext(mediumParser.DContext,0)


        def IDF(self):
            return self.getToken(mediumParser.IDF, 0)

        def getRuleIndex(self):
            return mediumParser.RULE_g

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterG" ):
                listener.enterG(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitG" ):
                listener.exitG(self)




    def g(self):

        localctx = mediumParser.GContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_g)
        try:
            self.state = 22
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 19
                self.match(mediumParser.MULT)
                self.state = 20
                self.d()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 21
                self.match(mediumParser.IDF)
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


    class DContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def g(self):
            return self.getTypedRuleContext(mediumParser.GContext,0)


        def getRuleIndex(self):
            return mediumParser.RULE_d

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterD" ):
                listener.enterD(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitD" ):
                listener.exitD(self)




    def d(self):

        localctx = mediumParser.DContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_d)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24
            self.g()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





