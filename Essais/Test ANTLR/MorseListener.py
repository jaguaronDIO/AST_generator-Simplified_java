# Generated from Morse.g4 by ANTLR 4.13.1
from antlr4 import *
from MorseParser import MorseParser


# Base listener class
class MorseListener(ParseTreeListener):
    def enterMorse_code(self, ctx: MorseParser.Morse_codeContext):
        pass

    def exitMorse_code(self, ctx: MorseParser.Morse_codeContext):
        pass

    def enterLetter(self, ctx: MorseParser.LetterContext):
        pass

    def exitLetter(self, ctx: MorseParser.LetterContext):
        pass

    def enterDigit(self, ctx: MorseParser.DigitContext):
        pass

    def exitDigit(self, ctx: MorseParser.DigitContext):
        pass


# Morse code to text converter
class MorseToPythonString(MorseListener):
    def __init__(self):
        self.morse_to_char = {
            MorseParser.A: "a",
            MorseParser.B: "b",
            MorseParser.C: "c",
            MorseParser.D: "d",
            MorseParser.E: "e",
            MorseParser.F: "f",
            MorseParser.G: "g",
            MorseParser.H: "h",
            MorseParser.I: "i",
            MorseParser.J: "j",
            MorseParser.K: "k",
            MorseParser.L: "l",
            MorseParser.M: "m",
            MorseParser.N: "n",
            MorseParser.O: "o",
            MorseParser.P: "p",
            MorseParser.Q: "q",
            MorseParser.R: "r",
            MorseParser.S: "s",
            MorseParser.T: "t",
            MorseParser.U: "u",
            MorseParser.V: "v",
            MorseParser.W: "w",
            MorseParser.X: "x",
            MorseParser.Y: "y",
            MorseParser.Z: "z",
            MorseParser.ZERO: "0",
            MorseParser.ONE: "1",
            MorseParser.TWO: "2",
            MorseParser.THREE: "3",
            MorseParser.FOUR: "4",
            MorseParser.FIVE: "5",
            MorseParser.SIX: "6",
            MorseParser.SEVEN: "7",
            MorseParser.EIGHT: "8",
            MorseParser.NINE: "9",
        }

    def enterMorse_code(self, ctx: MorseParser.Morse_codeContext):
        print('( root', end="")

    def exitMorse_code(self, ctx: MorseParser.Morse_codeContext):
        print(')')

    def enterLetter(self, ctx: MorseParser.LetterContext):
        print('(')
        for child in ctx.getChildren():
            print(child, end=" ")
            # if child.symbol.type in self.morse_to_char:
            #     print(self.morse_to_char[child.symbol.type], end="")

    def enterDigit(self, ctx: MorseParser.DigitContext):
        for child in ctx.getChildren():
            print("(", child, ")", end=" ")
        # for child in ctx.getChildren():
        #     if child.symbol.type in self.morse_to_char:
        #         print(self.morse_to_char[child.symbol.type], end="")
