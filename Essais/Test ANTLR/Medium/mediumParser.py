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
        4,1,5,35,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,1,0,1,1,1,1,1,1,
        1,1,1,1,1,1,3,1,18,8,1,1,2,1,2,1,2,3,2,23,8,2,1,2,1,2,1,2,5,2,28,
        8,2,10,2,12,2,31,9,2,1,3,1,3,1,3,0,1,4,4,0,2,4,6,0,0,33,0,8,1,0,
        0,0,2,17,1,0,0,0,4,22,1,0,0,0,6,32,1,0,0,0,8,9,3,2,1,0,9,10,5,0,
        0,1,10,1,1,0,0,0,11,12,3,4,2,0,12,13,5,1,0,0,13,14,3,6,3,0,14,15,
        6,1,-1,0,15,18,1,0,0,0,16,18,3,6,3,0,17,11,1,0,0,0,17,16,1,0,0,0,
        18,3,1,0,0,0,19,20,6,2,-1,0,20,23,5,3,0,0,21,23,5,4,0,0,22,19,1,
        0,0,0,22,21,1,0,0,0,23,29,1,0,0,0,24,25,10,3,0,0,25,26,5,2,0,0,26,
        28,3,6,3,0,27,24,1,0,0,0,28,31,1,0,0,0,29,27,1,0,0,0,29,30,1,0,0,
        0,30,5,1,0,0,0,31,29,1,0,0,0,32,33,3,4,2,0,33,7,1,0,0,0,3,17,22,
        29
    ]

class mediumParser ( Parser ):

    grammarFileName = "medium.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'*'" ]

    symbolicNames = [ "<INVALID>", "EQUAL", "MULT", "IDF", "NB", "WS" ]

    RULE_s_prime = 0
    RULE_s = 1
    RULE_g = 2
    RULE_d = 3

    ruleNames =  [ "s_prime", "s", "g", "d" ]

    EOF = Token.EOF
    EQUAL=1
    MULT=2
    IDF=3
    NB=4
    WS=5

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
                self.g(0)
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

        def IDF(self):
            return self.getToken(mediumParser.IDF, 0)

        def NB(self):
            return self.getToken(mediumParser.NB, 0)

        def g(self):
            return self.getTypedRuleContext(mediumParser.GContext,0)


        def MULT(self):
            return self.getToken(mediumParser.MULT, 0)

        def d(self):
            return self.getTypedRuleContext(mediumParser.DContext,0)


        def getRuleIndex(self):
            return mediumParser.RULE_g

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterG" ):
                listener.enterG(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitG" ):
                listener.exitG(self)



    def g(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = mediumParser.GContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 4
        self.enterRecursionRule(localctx, 4, self.RULE_g, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 22
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.state = 20
                self.match(mediumParser.IDF)
                pass
            elif token in [4]:
                self.state = 21
                self.match(mediumParser.NB)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 29
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = mediumParser.GContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_g)
                    self.state = 24
                    if not self.precpred(self._ctx, 3):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                    self.state = 25
                    self.match(mediumParser.MULT)
                    self.state = 26
                    self.d() 
                self.state = 31
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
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
            self.state = 32
            self.g(0)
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
        self._predicates[2] = self.g_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def g_sempred(self, localctx:GContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 3)
         




