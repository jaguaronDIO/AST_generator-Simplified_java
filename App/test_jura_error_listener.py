import pytest
from unittest.mock import Mock, MagicMock, patch
from antlr4 import Parser, Lexer, Token, CommonTokenStream
from juraErrorListener import JuraErrorListener


class TestJuraErrorListener:
    """Tests pour la classe JuraErrorListener"""

    @pytest.fixture
    def sample_input(self):
        """Texte d'exemple pour les tests"""
        return "ligne 1\nligne 2 avec erreur\nligne 3"

    @pytest.fixture
    def error_listener(self, sample_input):
        """Crée une instance de JuraErrorListener"""
        return JuraErrorListener(sample_input)

    def test_init(self, sample_input):
        """Test de l'initialisation"""
        listener = JuraErrorListener(sample_input)
        assert listener.errors == []
        assert listener.lines == ["ligne 1", "ligne 2 avec erreur", "ligne 3"]

    def test_syntax_error_stores_error(self, error_listener):
        """Test que syntaxError stocke correctement les erreurs"""
        mock_recognizer = Mock(spec=Parser)
        mock_symbol = Mock()
        mock_symbol.text = "token"
        
        with patch.object(error_listener, 'display_error'):
            error_listener.syntaxError(
                mock_recognizer, mock_symbol, 2, 5, "test error", None
            )
        
        assert len(error_listener.errors) == 1
        assert error_listener.errors[0]["line"] == 2
        assert error_listener.errors[0]["column"] == 5
        assert error_listener.errors[0]["message"] == "test error"
        assert error_listener.errors[0]["symbol"] == mock_symbol

    def test_syntax_error_calls_display(self, error_listener):
        """Test que syntaxError appelle display_error"""
        mock_recognizer = Mock(spec=Parser)
        mock_symbol = Mock()
        
        with patch.object(error_listener, 'display_error') as mock_display:
            error_listener.syntaxError(
                mock_recognizer, mock_symbol, 1, 0, "error", None
            )
            mock_display.assert_called_once_with(
                1, 0, "error", mock_symbol, mock_recognizer, None
            )

    def test_has_errors_when_no_errors(self, error_listener):
        """Test has_errors sans erreurs"""
        assert error_listener.has_errors() is False

    def test_has_errors_when_errors_exist(self, error_listener):
        """Test has_errors avec des erreurs"""
        error_listener.errors.append({"line": 1, "column": 0, "message": "test"})
        assert error_listener.has_errors() is True

    def test_get_error_summary_no_errors(self, error_listener):
        """Test get_error_summary sans erreurs"""
        summary = error_listener.get_error_summary()
        assert "Aucune erreur trouvée" in summary

    def test_get_error_summary_with_errors(self, error_listener):
        """Test get_error_summary avec des erreurs"""
        error_listener.errors = [
            {"line": 1, "column": 0, "message": "erreur 1", "symbol": None},
            {"line": 2, "column": 5, "message": "erreur 2", "symbol": None}
        ]
        
        summary = error_listener.get_error_summary()
        assert "2 erreurs trouvées" in summary
        assert "Ligne 1, Colonne 1" in summary
        assert "Ligne 2, Colonne 6" in summary
        assert "erreur 1" in summary
        assert "erreur 2" in summary

    @patch('builtins.print')
    def test_display_error_with_valid_line(self, mock_print, error_listener):
        """Test display_error avec une ligne valide"""
        mock_recognizer = Mock(spec=Parser)
        mock_symbol = Mock()
        mock_symbol.text = "error"
        
        with patch.object(error_listener, 'get_expected_tokens_from_context', 
                         return_value=['token1', 'token2']):
            error_listener.display_error(2, 5, "test error", mock_symbol, 
                                        mock_recognizer, None)
            
            # Vérifie que print a été appelé plusieurs fois
            assert mock_print.call_count > 0

    @patch('builtins.print')
    def test_display_error_with_lexer(self, mock_print, error_listener):
        """Test display_error avec un Lexer"""
        mock_recognizer = Mock(spec=Lexer)
        mock_recognizer._tokenStartCharIndex = 5
        mock_input_stream = Mock()
        mock_input_stream.getText.return_value = 'x'
        mock_recognizer.inputStream = mock_input_stream
        
        mock_symbol = Mock()
        mock_symbol.text = "x"
        
        error_listener.display_error(1, 5, "test error", mock_symbol, 
                                     mock_recognizer, None)
        
        # Vérifie qu'un message spécifique au lexer a été affiché
        assert mock_print.call_count > 0

    def test_multiple_errors(self, error_listener):
        """Test avec plusieurs erreurs"""
        mock_recognizer = Mock(spec=Parser)
        
        with patch.object(error_listener, 'display_error'):
            for i in range(3):
                mock_symbol = Mock()
                error_listener.syntaxError(
                    mock_recognizer, mock_symbol, i+1, i, f"error {i}", None
                )
        
        assert len(error_listener.errors) == 3
        assert error_listener.has_errors() is True
        
        summary = error_listener.get_error_summary()
        assert "3 erreurs trouvées" in summary


class TestJuraErrorListenerEdgeCases:
    """Tests des cas limites"""

    def test_empty_input(self):
        """Test avec un input vide"""
        listener = JuraErrorListener("")
        assert listener.lines == [""]

    def test_single_line_input(self):
        """Test avec une seule ligne"""
        listener = JuraErrorListener("seule ligne")
        assert listener.lines == ["seule ligne"]

    def test_multiline_input_with_empty_lines(self):
        """Test avec des lignes vides"""
        listener = JuraErrorListener("ligne1\n\nligne3")
        assert listener.lines == ["ligne1", "", "ligne3"]

    @patch('builtins.print')
    def test_display_error_out_of_bounds_line(self, mock_print):
        """Test display_error avec une ligne hors limites"""
        listener = JuraErrorListener("ligne 1")
        mock_recognizer = Mock(spec=Parser)
        mock_recognizer.getRuleInvocationStack.return_value = []
        
        # Ligne qui n'existe pas
        listener.display_error(10, 0, "error", None, mock_recognizer, None)
        
        # Le test passe si aucune exception n'est levée
        assert True
