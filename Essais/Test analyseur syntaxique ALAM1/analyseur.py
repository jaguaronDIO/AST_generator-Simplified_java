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

#######################
# Codage des non terminaux
# E codé par 10
# E' codé par 11
# T codé par 12
# T' codé par 13
# F codé par 14
#######################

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

Table_LL2 = {
    8: {10: [1], 12: [5], 14: [10]},  # équivaut à : si on lit 8 (une constante/nombre) et qu'on est en 10 (E) on applique la règle 1 (E -> TE'), etc 
    1: {11: [2], 13: [8]},
    2: {11: [3], 13: [8]},
    3: {13: [6]},
    4: {13: [7]},
    5: {10: [1], 12: [5], 14: [9]},
    6: {11: [4], 13: [8]},
    7: {11: [4], 13: [8]}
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
def analyserS_Iteratif(L_tokens):  # Pour LL(1)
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

def analyserS_Recursif(L_tokens):  # Pour LL(2)
    res = ""
    i = 0

    def Anna(NT):
        nonlocal i
        nonlocal res

        # Lookahead 1 et 2 (si disponible)
        tok1 = L_tokens[i][0] if i < len(L_tokens) else 7
        tok2 = L_tokens[i+1][0] if i+1 < len(L_tokens) else 7

        L_regle = None
        # Sinon on retombe sur la sélection classique selon tok1
        if tok1 in Table_LL2 and NT in Table_LL2[tok1]:
            L_regle = Table_LL2[tok1][NT]

        if L_regle is None:
            return False

        res_sauvegarde = res
        i_sauvegarde = i
        for r in L_regle:
            res = res_sauvegarde
            i = i_sauvegarde
            res += Dico_rules_text[r] + "\n"

            # Récursivement, appliquer la règle
            L_next = Dico_rules[r]
            L_next = L_next[::-1]  # pour appliquer dans le bon sens
            succes = True
            for n in L_next:
                if n in [1, 2, 3, 4, 5, 6, 7, 8]:  # terminaux
                    if i < len(L_tokens) and L_tokens[i][0] == n:
                        i += 1
                    else:
                        succes = False
                        break  # échec, on essaie la règle suivante
                else:  # non terminal
                    if not Anna(n):
                        succes = False
                        break  # échec, on essaie la règle suivante

            if succes:
                return True

        return False

    ok = Anna(10)  # démarrage avec l'axiome

    # Acceptation stricte si en fin de chaîne ($)
    if ok and i < len(L_tokens) and L_tokens[i][0] == 7:
        print(res)
        return True
    else:
        print(res + "Erreur ")
        return False

print(analyserS_Iteratif(L_tokens))
print(analyserS_Recursif(L_tokens))
