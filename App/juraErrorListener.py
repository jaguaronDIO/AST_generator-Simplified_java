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
        self.lines = input_text.split("\n")

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """
        Appelé quand une erreur est détectée
        """
        print(recognizer.getRuleInvocationStack())
        previous_token = self.get_previous_token(recognizer, offendingSymbol)
        if previous_token:
            print(f"  Token précédent: '{previous_token}'")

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
        print(f"Erreur grammaticale à la ligne {line} et la colonne {column+1}")
        print(f"{'='*70}")

        # Récupérer la ligne où il y a le problème (Les lignes commencent à 1)
        if 0 < line <= len(self.lines):
            error_line = self.lines[line - 1]

            # affiche la ligne à problème avec son numéro
            line_prefix = f"  {line} | "
            print(f"\n{line_prefix}{error_line}")

            # créé le pointeur qui montre ou l'erreur est graphiqument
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

            # On affiches les lignes précedentes et suivantes si elles existent
            if line > 1 and line - 1 <= len(self.lines):
                print(f"\n  Contexte:")
                print(f"  {line - 1} | {self.lines[line - 2]}")

            print(f"  {line} | {error_line}")

            if line < len(self.lines):
                print(f"  {line + 1} | {self.lines[line]}")

        # Affiche le message d'erreur antlr
        print(f"\n  Message d'erreur d'antlr : {msg}")

        if offendingSymbol:
            symbol_text = offendingSymbol.text if offendingSymbol.text else "<EOF>"
            print(f"  Token où l'erreur à été détectée: '{symbol_text}'")

        # ✨ NOUVELLE APPROCHE : déduire les tokens attendus via contexte
        if isinstance(recognizer, Parser):
            token_names = self.get_expected_tokens_from_context(recognizer, offendingSymbol)

            if token_names:
                # Convertit les noms en format lisible
                readable_names = []
                for name in token_names:
                    # Si c'est un token littéral (déjà avec quotes stripées), garder tel quel
                    if name in [";", "{", "}", "(", ")", "[", "]", ",", ".", "=", "==", "!="]:
                        readable_names.append(name)
                    else:
                        readable_names.append(name)

                print(f"Il manque l'un des tokens suivants: {' | '.join(readable_names)}")

            # Debug : affiche la pile de règles et token précédent
            rule_stack = recognizer.getRuleInvocationStack()
            previous = self.get_previous_token(recognizer, offendingSymbol)
            if rule_stack:
                print(f"  [Debug] Contexte: {' → '.join(rule_stack)}, Token précédent: {previous}")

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

        # Table de contexte : (règle, token_précédent) -> tokens attendus
        context_table = {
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

        # Cherche la clé (règle, token_précédent)
        key = (current_rule, previous_token_name)

        if key in context_table:
            return context_table[key]

        # Fallback : cherche juste par règle
        rule_defaults = {
            "decl": [";", "("],
            "constructor": ["{", "("],
            "method": ["{", "("],
            "params": [",", ")"],
            "stmt": [";", "{", "}"],
            "expr": [";", ",", ")", "}"],
            "class": ["}"],
        }

        if current_rule in rule_defaults:
            return rule_defaults[current_rule]

        return []

    def get_previous_token(self, recognizer, offendingSymbol):
        """
        Récupère le nom symbolique du token parsé juste avant l'erreur
        """
        if not isinstance(recognizer, Parser) or not offendingSymbol:
            return None

        try:
            token_stream = recognizer._input
            error_index = offendingSymbol.tokenIndex

            if error_index > 0:
                previous_token = token_stream.get(error_index - 1)

                if previous_token:
                    token_type = previous_token.type

                    # Essaie les noms littéraux d'abord
                    if (
                        token_type < len(recognizer.literalNames)
                        and recognizer.literalNames[token_type]
                    ):
                        literal_name = recognizer.literalNames[token_type]
                        if literal_name != "<INVALID>":
                            return literal_name.strip("'\"")

                    # Puis les noms symboliques
                    if (
                        token_type < len(recognizer.symbolicNames)
                        and recognizer.symbolicNames[token_type]
                    ):
                        symbolic_name = recognizer.symbolicNames[token_type]
                        if symbolic_name != "<INVALID>":
                            return symbolic_name

                    # Fallback : le texte du token
                    return previous_token.text
        except Exception:
            pass

        return None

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
            summary += f"\n{i}. Ligne {error['line']}, Colonne {error['column']+1} : {error['message']}\n"

        return summary
