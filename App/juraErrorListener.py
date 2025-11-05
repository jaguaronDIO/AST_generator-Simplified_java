from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.Errors import NoViableAltException, InputMismatchException

class JuraErrorListener(ErrorListener):
    """
    Error listener personnalisé
    """
    def __init__(self, input_text):
        super().__init__()
        self.errors = []
        self.lines = input_text.split('\n')
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """
        Appelé quand une erreur grammaticale est détectée
        """
    
        # Store error information
        error_info = {
            'line': line,
            'column': column,
            'message': msg,
            'symbol': offendingSymbol
        }
        self.errors.append(error_info)
        
        # Display the error with context
        self._display_error(line, column, msg, offendingSymbol)
    
    def _display_error(self, line, column, msg, offendingSymbol):
        """
        Affiche les erreurs avec un maximum de détails
        """
        print(f"\n{'='*70}")
        print(f"Erreur grammaticale à la ligne {line} et la colonne {column}")
        print(f"{'='*70}")
        
        # Get the problematic line (line numbers are 1-indexed)
        if 0 < line <= len(self.lines):
            error_line = self.lines[line - 1]
            
            # Display line with line number
            print(f"\n  {line} | {error_line}")
            
            # Create pointer to error position
            # Account for line number prefix length
            line_prefix = f"  {line} | "
            pointer = ' ' * (len(line_prefix) + column) + '^'
            
            # If we have the offending symbol, show it with more context
            if offendingSymbol:
                symbol_text = offendingSymbol.text if offendingSymbol.text else '<EOF>'
                symbol_length = len(symbol_text) if symbol_text != '<EOF>' else 1
                
                # Underline the entire symbol
                if symbol_length > 1:
                    pointer = ' ' * (len(line_prefix) + column) + '^' + '~' * (symbol_length - 1)
            
            print(f"{pointer}")
            
            # Show context: previous and next lines if available
            if line > 1 and line - 1 <= len(self.lines):
                print(f"\n  Contexte:")
                print(f"  {line - 1} | {self.lines[line - 2]}")
            
            print(f"  {line} | {error_line}")
            
            if line < len(self.lines):
                print(f"  {line + 1} | {self.lines[line]}")
        
        # Display error message
        print(f"\n  Message d'erreur d'antlr : {msg}")
        
        if offendingSymbol:
            symbol_text = offendingSymbol.text if offendingSymbol.text else '<EOF>'
            print(f"  Token problématique: '{symbol_text}'")
        
        print(f"{'='*70}\n")
    
    def has_errors(self):
        """Regarde si des erreurs ont été détectées"""
        return len(self.errors) > 0
    
    def get_error_summary(self):
        """Résumé des erreurs détectées"""
        if not self.has_errors():
            return "Aucune erreur trouvé."
        
        summary = f"\n{'='*70}\n"
        summary += f"Résumé: {len(self.errors)} erreurs trouvées \n"
        summary += f"{'='*70}\n"
        
        for i, error in enumerate(self.errors, 1):
            summary += f"\n{i}. Ligne {error['line']}, Colonne {error['column']} : {error['message']}\n"
        
        return summary