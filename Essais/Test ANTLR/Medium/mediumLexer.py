# Generated from medium.g4 by ANTLR 4.13.1
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,5,37,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,1,0,1,0,1,
        1,1,1,1,2,4,2,17,8,2,11,2,12,2,18,1,3,1,3,1,3,5,3,24,8,3,10,3,12,
        3,27,9,3,3,3,29,8,3,1,4,4,4,32,8,4,11,4,12,4,33,1,4,1,4,0,0,5,1,
        1,3,2,5,3,7,4,9,5,1,0,4,1,0,97,122,1,0,49,57,1,0,48,57,3,0,9,10,
        13,13,32,32,40,0,1,1,0,0,0,0,3,1,0,0,0,0,5,1,0,0,0,0,7,1,0,0,0,0,
        9,1,0,0,0,1,11,1,0,0,0,3,13,1,0,0,0,5,16,1,0,0,0,7,28,1,0,0,0,9,
        31,1,0,0,0,11,12,5,61,0,0,12,2,1,0,0,0,13,14,5,42,0,0,14,4,1,0,0,
        0,15,17,7,0,0,0,16,15,1,0,0,0,17,18,1,0,0,0,18,16,1,0,0,0,18,19,
        1,0,0,0,19,6,1,0,0,0,20,29,5,48,0,0,21,25,7,1,0,0,22,24,7,2,0,0,
        23,22,1,0,0,0,24,27,1,0,0,0,25,23,1,0,0,0,25,26,1,0,0,0,26,29,1,
        0,0,0,27,25,1,0,0,0,28,20,1,0,0,0,28,21,1,0,0,0,29,8,1,0,0,0,30,
        32,7,3,0,0,31,30,1,0,0,0,32,33,1,0,0,0,33,31,1,0,0,0,33,34,1,0,0,
        0,34,35,1,0,0,0,35,36,6,4,0,0,36,10,1,0,0,0,5,0,18,25,28,33,1,6,
        0,0
    ]

class mediumLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    EQUAL = 1
    MULT = 2
    IDF = 3
    NB = 4
    WS = 5

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'='", "'*'" ]

    symbolicNames = [ "<INVALID>",
            "EQUAL", "MULT", "IDF", "NB", "WS" ]

    ruleNames = [ "EQUAL", "MULT", "IDF", "NB", "WS" ]

    grammarFileName = "medium.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


