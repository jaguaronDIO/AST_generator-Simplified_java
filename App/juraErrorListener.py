from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.Errors import NoViableAltException, InputMismatchException

# Table de contexte : (règle, token_précédent) -> tokens attendus
CONTEXT_TABLE = {
    # Dans decl : après type IDENT, on attend ;
    ("decl", "IDENT"): [";"],
    ("decl", "int"): ["IDENT"],
    ("decl", "boolean"): ["IDENT"],
    # Dans constructor/method : après params, on attend {
    ("constructor", ")"): ["{"],
    ("method", ")"): ["{"],
    # Dans params : après IDENT, on attend , ou )
    ("params", "IDENT"): [",", ")"],
    ("params", ","): ["type", "int", "boolean"],
    # Dans class : après }, on attend fin ou nouvelle classe
    ("class", "}"): ["}"],
    # Dans stmt (expressions) : après expr, on attend ;
    ("ExprStmt", "INTEGER"): [";"],
    ("ExprStmt", "IDENT"): [";"],
    ("ExprStmt", ")"): [";"],
    # Dans VarDeclStmt : après type IDENT, on attend ;
    ("VarDeclStmt", "IDENT"): [";"],
    ("VarDeclStmt", "int"): ["IDENT"],
    ("VarDeclStmt", "boolean"): ["IDENT"],
}


class JuraErrorListener(ErrorListener):
    """
    Error listener personnalisé
    """

    def __init__(self, input_text):
        super().__init__()
        self.errors = []
        self.lines = input_text.split("\n")

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """
        Appelé quand une erreur est détectée
        """

        # Stocke les infos de l'erreur trouvée dans l'attribut errors de l'error listener
        error_info = {
            "line": line,
            "column": column,
            "message": msg,
            "symbol": offendingSymbol,
        }
        self.errors.append(error_info)

        # Affiche l'erreur trouvée avec plusieurs détails
        self.display_error(line, column, msg, offendingSymbol, recognizer, e)

    def display_error(self, line, column, msg, offendingSymbol, recognizer, e):
        """
        Affiche les erreurs avec un maximum de détails
        """
        print(f"\n{'='*70}")
        print(f"Erreur détectée à la ligne {line} et la colonne {column+1}")
        print(f"{'='*70}")

        # Au cas où l'error listener soit complètement perdu
        if 0 < line <= len(self.lines):
            
            # Récupère la ligne où l'erreur à été détectée
            error_line = self.lines[line - 1]

            # affiche la ligne où l'erreur à été détectée avec son numéro
            line_prefix = f"  {line} | "
            print(f"\n{line_prefix}{error_line}")

            # créé le pointeur qui montre ou l'erreur à été détectée graphiqument
            pointer = " " * (len(line_prefix) + column) + "^"

            # Si il y a un token qui a provoqué l'erreur on va chercher à mettre des ^ tout en dessous de lui
            if offendingSymbol:
                symbol_text = offendingSymbol.text if offendingSymbol.text else "<EOF>"
                symbol_length = len(symbol_text) if symbol_text != "<EOF>" else 1

                if symbol_length > 1:
                    pointer = (
                        " " * (len(line_prefix) + column)
                        + "^"
                        + "~" * (symbol_length - 1)
                    )

            print(f"{pointer}")

            # On affiche les lignes précedentes et suivantes si elles existent
            if line > 1 and line - 1 <= len(self.lines):
                print(f"\n  Contexte:")
                print(f"  {line - 1} | {self.lines[line - 2]}")

            print(f"  {line} | {error_line}")

            if line < len(self.lines):
                print(f"  {line + 1} | {self.lines[line]}")

        # récupérer les tokens manquants possibles et les afficher
        if isinstance(recognizer, Parser):
            token_names = self.get_expected_tokens_from_context(recognizer, offendingSymbol)
            print(f"\n  Il manque l'un des tokens suivants: {' | '.join(token_names)}")
        
        # Affiche le message d'erreur antlr
        print(f"\n  Message d'erreur d'antlr : {msg}")

        print(f"{'='*70}\n")

    def get_expected_tokens_from_context(self, recognizer, offendingSymbol):
        """
        Déduit les tokens attendus en fonction :
        - de la règle courante (getRuleInvocationStack)
        - du token précédent
        """
        rule_stack = recognizer.getRuleInvocationStack()
        if not rule_stack:
            return []

        current_rule = rule_stack[0]
        previous_token_name = self.get_previous_token(recognizer, offendingSymbol)

        # Cherche la clé avec la table de contexte (règle, token_précédent)
        key = (current_rule, previous_token_name)

        if key in CONTEXT_TABLE:
            return CONTEXT_TABLE[key]
        
        print(f'{key} Non trouvé dans la table de contexte !')
        return []

    def get_previous_token(self, recognizer, offendingSymbol):
        """
        Récupère le nom symbolique du token parsé juste avant l'erreur
        """
        
        # Il y a eu un gros problème de la part d'antlr
        if not offendingSymbol:
            return None

        try:
            # récupère le token id du token où l'erreur à été détectée
            token_stream = recognizer._input
            error_index = offendingSymbol.tokenIndex
            if error_index > 0:
                # récupère le token id du token d'avant l'erreur
                previous_token = token_stream.get(error_index - 1)
                if previous_token:
                    token_type = previous_token.type

                    # Essaie les noms littéraux d'abord (ceux définis entre '' dans la grammaire)
                    if (
                        token_type < len(recognizer.literalNames)
                        and recognizer.literalNames[token_type]
                    ):
                        literal_name = recognizer.literalNames[token_type]
                        if literal_name != "<INVALID>":
                            return literal_name.strip("'\"")

                    # Puis les noms symboliques (ceux définis en majuscules dans la grammaire)
                    if (
                        token_type < len(recognizer.symbolicNames)
                        and recognizer.symbolicNames[token_type]
                    ):
                        symbolic_name = recognizer.symbolicNames[token_type]
                        if symbolic_name != "<INVALID>":
                            return symbolic_name

                    # Sinon retourne invalid car le token n'existe pas dans la grammaire
                    return "<INVALID>"
        except Exception:
            print("Nous n'avons pas réussi à récupérer le token précédant la règle")

        return None

    def has_errors(self):
        """Regarde si des erreurs ont été détectées"""
        return len(self.errors) > 0

    def get_error_summary(self):
        """Résumé des erreurs détectées"""
        if not self.has_errors():
            return "Aucune erreur trouvée."

        summary = f"\n{'='*70}\n"
        summary += f"Résumé: {len(self.errors)} erreurs trouvées \n"
        summary += f"{'='*70}\n"

        for i, error in enumerate(self.errors, 1):
            summary += f"\n{i}. Ligne {error['line']}, Colonne {error['column']+1} : {error['message']}\n"

        return summary
