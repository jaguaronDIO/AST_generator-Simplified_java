import re
import json

from xdg.Locale import regex


def get_regex_id(regs: dict[str, int], text: str) -> int|None:
    result = -1
    for regex in regs.keys():
        if bool(re.match(regex, text)):
            if result < 0:
                result = regs[regex]
            else:
                raise Exception(f"Multiple matches for token {text}, got match with {result} and {regs[regex]}, and possibly more")
    return result

class Analayzer():
    def __init__(self, text: str, terminals: dict[str, dict]):
        self.grimoire, self.lexicon, self.tokens = {}, [], []
        self.text = text
        self.terminals = terminals
        self.operators = list(terminals["operators"].keys())

    def add_token(self, value: str):
        code = -1
        token_value = -1
        # On effectue les regex pour avoir l'id du type de token
        code = get_regex_id(terminals["identifiers"], value)
        if code > 0:
            # On l'ajoute au lexique
            if value not in self.lexicon:
                self.lexicon.append(value)
            token_value = self.lexicon.index(value)
        elif code < 0:
            code = get_regex_id(terminals["constants"], value)
            if code > 0:
                token_value = int(value)
        token = (code, token_value)
        # On ajoute le token
        self.tokens.append(token)

    def analyze(self) -> [dict, dict, list]:
        new_word = True # True if the next char found is part of a new word
        value = ""

        for char in text:
            if char in self.operators:
                # Lorsqu'on croise un opérateur, c'est la fin du mot
                if value:
                    self.add_token(value)
                # Réinitialisation des variables propres au token
                new_word = True
                value = ""
                # Ajout du token d'opérateur
                self.tokens.append((0, terminals["operators"][char]))
            else:
                # Construction du mot à tokeniser
                value += char
                if new_word:
                    new_word = False
        if not new_word:
            if value:
                self.add_token(value)

        return self.grimoire, self.lexicon, self.tokens

if __name__ == "__main__":
    with open("terminals.json") as terminals_file:
        terminals = json.load(terminals_file)
        with open("text.txt") as text_file:
            text = text_file.read()
            text = text.strip("\n")
            print("Analyzing following text:", text)
            analyzer = Analayzer(text, terminals)
            analyzer.analyze()
            print("Tokens: ", analyzer.tokens)