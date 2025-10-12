# Analyseur syntaxique descendant (LL1) - Essai

# + codé par 1
# - codé par 2
# * codé par 3
# / codé par 4
# ( codé par 5
# ) codé par 6
# $ codé par 7
# constante par 8
D_linked = {1 : "+", 2: "-", 3: "*", 4: "/", 5: "(", 6: ")", 7: "$", 8: "constante"}

# on récupère la liste des tokens depuis l'analyse lexicale
# (3+2)/3*45 (exemple)
L_tokens = [(5, 0), (8, 3), (1, 0), (8, 2), (6, 0), (4, 0), (8, 3), (3, 0), (8, 45)]

L_tokens.append((7, 0))  # symbole de fin

# Grammaire
# E -> TE'  r1
# E'-> +TE' | -TE' | ε  r2 r3 r4
# T -> FT' r5
# T'-> *FT' | /FT' | ε  r6 r7 r8
# F -> (E) | nb (constante) r9 r10

# Codage des non terminaux
# E codé par 10
# E' codé par 11
# T codé par 12
# T' codé par 13
# F codé par 14

Table_LL1 = {
    8: {10: 1, 12: 5, 14: 10},  # équivaut à : si on lit 8 (une constante/nombre) et qu'on est en 10 (E) on applique la règle 1 (E -> TE'), etc 
    1: {11: 2, 13: 8},
    2: {11: 3, 13: 8},
    3: {13: 6},
    4: {13: 7},
    5: {10: 1, 12: 5, 14: 9},
    6: {11: 4, 13: 8},
    7: {11: 4, 13: 8}
}

Dico_rules = {
    1: [11, 12],
    2: [11, 12, 1],
    3: [11, 12, 2],
    4: [],
    5: [13, 14],
    6: [13, 14, 3],
    7: [13, 14, 4],
    8: [],
    9: [6, 10, 5],
    10: [8]
}

Dico_rules_text = {
    1: "E -> TE'",
    2: "E'-> +TE'",
    3: "E'-> -TE'",
    4: "E'-> ε",
    5: "T -> FT'",
    6: "T'-> *FT'",
    7: "T'-> /FT'",
    8: "T'-> ε",
    9: "F -> (E)",
    10: "F -> nb"
}

# ------------------------------------------------------------
def analyserS_Iteratif(L_tokens):
    stack = [10]  # démarrage avec l'axiome
    i = 0
    res = ""
    while len(stack) > 0:
        top = stack[-1]  # sommet de la pile
        token = L_tokens[i][0]  # token courant du texte lu
        if top == token:  # token = sommet terminal de la pile = on passe au token suivant
            stack.pop()
            i += 1
        else:
            if top in Table_LL1[token]:
                regle = Table_LL1[token][top]
                res += Dico_rules_text[regle] + "\n"
                stack.pop()  # on dépile le sommet et on le remplace avec les éléments de la règle
                L_n_term = Dico_rules[regle]
                for n in L_n_term:
                    stack.append(n)
            else:
                res += "Erreur "
                return res
    return res
# ------------------------------------------------------------

def analyserS_Recursif(L_tokens):
    res = ""
    i = 0

    def E():
        nonlocal i
        nonlocal res
        res += "E -> TE'\n"
        T()
        E_()

    def E_():
        nonlocal i
        nonlocal res
        token = L_tokens[i][0]
        if token == 1:  # +
            res += "E'-> +TE'\n"
            i += 1
            T()
            E_()
        elif token == 2:  # -
            res += "E'-> -TE'\n"
            i += 1
            T()
            E_()
        elif token in [6, 7]:  # ) ou $
            res += "E'-> ε\n"
        else:
            res += "Erreur "
            raise Exception("Erreur")

    def T():
        nonlocal i
        nonlocal res
        res += "T -> FT'\n"
        F()
        T_()

    def T_():
        nonlocal i
        nonlocal res
        token = L_tokens[i][0]
        if token == 3:  # *
            res += "T'-> *FT'\n"
            i += 1
            F()
            T_()
        elif token == 4:  # /
            res += "T'-> /FT'\n"
            i += 1
            F()
            T_()
        elif token in [1, 2, 6, 7]:  # + - ) ou $
            res += "T'-> ε\n"
        else:
            res += "Erreur "
            raise Exception("Erreur")

    def F():
        nonlocal i
        nonlocal res
        token = L_tokens[i][0]
        if token == 5:  # (
            res += "F -> (E)\n"
            i += 1
            E()
            if L_tokens[i][0] == 6:  # )
                i += 1
            else:
                res += "Erreur "
                raise Exception("Erreur")
        elif token == 8:  # constante
            res += "F -> nb\n"
            i += 1
        else:
            res += "Erreur "
            raise Exception("Erreur")

    E()
    
    return res           

print(analyserS_Iteratif(L_tokens))
print(analyserS_Recursif(L_tokens))
