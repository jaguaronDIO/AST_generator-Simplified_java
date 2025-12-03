from antlr4.error.ErrorStrategy import *


class ErrorRecoveryWithoutEating(DefaultErrorStrategy):
    def recover(self, recognizer, e):
        """
        Essaie de skipper un token en cas d'erreur sinon en skip plusieurs
        """
        # On fait croire au parser que le token qui a provoqué l'erreur était, en fait, un token valide dans la règle
        if self.singleTokenInsertion(recognizer): # regarde si passer un seul token va régler l'erreur 
            self.reportError(recognizer, e) # active la methode syntaxError de chaque errorListener enregistré
            recognizer.consume() # Skip le token actuel
            return
       
        self.reportError(recognizer, e)  # Même si passer un seul token ne suffit pas on active quand même les errorListener
        self.consumeUntil(recognizer, self.getErrorRecoverySet(recognizer)) # On passe les tokens jusqu'a terminer la règle actuelle
    
    def recoverInline(self, recognizer):
        """
        Insère un faux token pour que le parser soit tranquille
        """
        
        # active la methode syntaxError de chaque errorListener enregistré en spécifiant que ce n'est pas le bon token qui est trouvé 
        self.reportError(recognizer, InputMismatchException(recognizer))
        # renvoie le token que le parser aurait bien aimé avoir pour qu'il continue son parsing serein
        return self.getMissingSymbol(recognizer)
    
    def singleTokenDeletion(self, recognizer):
        """
        Ne supprime pas les tokens quand il y a une erreur
        """
        return None
    