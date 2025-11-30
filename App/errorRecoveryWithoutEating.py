from antlr4.error.ErrorStrategy import *


class ErrorRecoveryWithoutEating(DefaultErrorStrategy):
    def recover(self, recognizer, e):
        """
        Attempt single token insertion for rule-level errors.
        """
        # On réinsère le token attendu pour éviter les erreurs en cascades 
        # (on en réinsère pas plusieurs ce qui fait que il peut toujours y en avoir mais c'est trop compliqué sinon)
        if self.singleTokenInsertion(recognizer):
            # Report the error
            self.reportError(recognizer, e)
            # Consume the synthetic token
            recognizer.consume()
            return
        # Even if insertion fails, report and try to continue
        self.reportError(recognizer, e)
        # Try to sync to a safe point
        self.consumeUntil(recognizer, self.getErrorRecoverySet(recognizer))
    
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
        
        # If can't insert, report error and skip the unexpected token
        self.reportError(recognizer, InputMismatchException(recognizer))
        return self.getMissingSymbol(recognizer)
    
    def singleTokenDeletion(self, recognizer):
        """
        Disable single token deletion by always returning None
        """
        return None
    