import pytest
from unittest.mock import Mock, MagicMock, patch
from antlr4 import Parser, Lexer, Token, CommonTokenStream, InputStream
from juraListener import juraListener
from juraLexer import juraLexer
from juraParser import juraParser
from juraErrorListener import JuraErrorListener
from Test.test import success, errors
from errorRecoveryWithoutEating import *

class TestJuraCases:
    """Tests avec des use-cases définis dans tests/tests.py"""

    @pytest.mark.nondestructive
    @pytest.mark.parametrize("item",success)
    def test_success_on_valid_samples(self, item):
        text = item[0]
        lexer = juraLexer(InputStream(text))
        lexer.removeErrorListeners()

        error_listener = JuraErrorListener(text)
        lexer.addErrorListener(error_listener)

        stream = CommonTokenStream(lexer)
        parser = juraParser(stream)
        parser.removeErrorListeners()
        parser.addErrorListener(error_listener)

        parser._errHandler = ErrorRecoveryWithoutEating()

        tree = parser.file_()

        assert error_listener.has_errors() == False


    @pytest.mark.nondestructive
    @pytest.mark.parametrize("item",errors)
    def test_stackquestion(self, item):
        text=item[0]
        lexer = juraLexer(InputStream(text))
        lexer.removeErrorListeners()

        error_listener = JuraErrorListener(text)
        lexer.addErrorListener(error_listener)

        stream = CommonTokenStream(lexer)
        parser = juraParser(stream)
        parser.removeErrorListeners()
        parser.addErrorListener(error_listener)

        parser._errHandler = ErrorRecoveryWithoutEating()

        tree = parser.file_()

        assert error_listener.has_errors() == True
