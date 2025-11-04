from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.Errors import NoViableAltException, InputMismatchException

class JuraErrorListener(ErrorListener):
    """
    Custom error listener for Jura parser that displays
    errors with context and visual indicators
    """
    def __init__(self, input_text):
        super().__init__()
        self.errors = []
        self.lines = input_text.split('\n')
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """
        Called when a syntax error is detected
        """
        
        # vérification de si c'est une erreur
        if isinstance(recognizer, Lexer):
            print("Non reconnu par le lexer")
        elif isinstance(recognizer, Parser):
            print("Non reconnu par la grammaire")
            
        exception_type = type(e).__name__
        print(f"Exception type: {exception_type}")
        
        if isinstance(e, NoViableAltException):
            print("Parser couldn't find a valid path")
            # e.startToken - where the problem started
            # e.offendingToken - the problematic token
            
        elif isinstance(e, InputMismatchException):
            print("Token didn't match what was expected")
            # e.offendingToken - the wrong token
            
        # Access the offending token from exception
        if hasattr(e, 'offendingToken'):
            print(f"Problematic token: {e.offendingToken.text}")
    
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
        Display error with visual indicator showing exact position
        """
        print(f"\n{'='*70}")
        print(f"SYNTAX ERROR at line {line}, column {column}")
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
                print(f"\n  Context:")
                print(f"  {line - 1} | {self.lines[line - 2]}")
            
            print(f"  {line} | {error_line}")
            
            if line < len(self.lines):
                print(f"  {line + 1} | {self.lines[line]}")
        
        # Display error message
        print(f"\n  Error: {msg}")
        
        if offendingSymbol:
            symbol_text = offendingSymbol.text if offendingSymbol.text else '<EOF>'
            print(f"  Problematic token: '{symbol_text}'")
        
        print(f"{'='*70}\n")
    
    def has_errors(self):
        """Check if any errors were detected"""
        return len(self.errors) > 0
    
    def get_error_summary(self):
        """Get a summary of all errors"""
        if not self.has_errors():
            return "No errors found."
        
        summary = f"\n{'='*70}\n"
        summary += f"SUMMARY: Found {len(self.errors)} error(s)\n"
        summary += f"{'='*70}\n"
        
        for i, error in enumerate(self.errors, 1):
            summary += f"\n{i}. Line {error['line']}:{error['column']} - {error['message']}\n"
        
        return summary