grammar medium; // grammaire un peu plus complète pour tester les erreurs et la construction d'AST

@parser::members {
    def reportError(self, msg):
        raise Exception(msg)
}

// grammaire

s_prime : s ;

s : g EQUAL d    { if hasattr(self, '_last_was_assign'):
                     self.reportError("Multiple assignments not allowed") 
                   self._last_was_assign = True }
  | d ;

g : MULT d | IDF;
d : g;

// tokens

EQUAL : '=';
MULT : '*'; 
IDF : [a-z]+;

WS : [ \t\r\n]+ -> skip ;