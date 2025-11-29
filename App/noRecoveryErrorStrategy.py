from antlr4.error.ErrorStrategy import *


class ErrorRecoveryWithoutEating(DefaultErrorStrategy):
    def recover(self, recognizer, e):
        """
        Attempt single token insertion for rule-level errors.
        """
        # Try single token insertion
        if self.singleTokenInsertion(recognizer):
            # Report the error
            self.reportError(recognizer, e)
            # Consume the synthetic token
            recognizer.consume()
            return
    
    def recoverInline(self, recognizer):
        """
        Attempt single token insertion only.
        If insertion works, return the "inserted" token.
        Otherwise, raise an exception.
        """
        # Check if single token insertion is viable
        if self.singleTokenInsertion(recognizer):
            # Report the error (missing token)
            self.reportError(recognizer, InputMismatchException(recognizer))
            # Return a synthetic token of the expected type
            return self.getMissingSymbol(recognizer)
    
    def singleTokenDeletion(self, recognizer):
        """
        Disable single token deletion by always returning None
        """
        return None
    