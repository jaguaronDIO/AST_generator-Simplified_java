# (3+2)/3*45

# + codé par 1
# - codé par 2
# * codé par 3
# / codé par 4
# ( codé par 5
# ) codé par 6
# $ codé par 7
# constante par 8

L_tokens = [(5, 0), (8, 3), (1, 0), (8, 2), (6, 0), (4, 0), (8, 3), (3, 0), (8, 45)]
res = ""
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
    8: {10: 1, 12: 5, 14: 10},
    1: {11: 2, 13: 8},
    2: {11: 3, 13: 8},
    3: {13: 6},
    4: {13: 7},
    5: {10: 1, 12: 5, 14: 9},
    6: {11: 4, 13: 8},
    7: {11: 4, 13: 8}
}

Dico_regles = {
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


def analyseur(L_tokens):
    global res
    pile = [10]  # axiome
    i = 0
    while len(pile) > 0:
        sommet = pile[-1]
        token = L_tokens[i][0]
        if sommet == token:
            pile.pop()
            i += 1
        else:
            if sommet in Table_LL1[token]:
                regle = Table_LL1[token][sommet]
                res += Dico_regles[regle] + "\n"
                pile.pop()
                if regle == 1:
                    pile.append(11)
                    pile.append(12)
                elif regle == 2:
                    pile.append(11)
                    pile.append(12)
                    pile.append(1)
                elif regle == 3:
                    pile.append(11)
                    pile.append(12)
                    pile.append(2)
                elif regle == 4:
                    pass
                elif regle == 5:
                    pile.append(13)
                    pile.append(14)
                elif regle == 6:
                    pile.append(13)
                    pile.append(14)
                    pile.append(3)
                elif regle == 7:
                    pile.append(13)
                    pile.append(14)
                    pile.append(4)
                elif regle == 8:
                    pass
                elif regle == 9:
                    pile.append(6)
                    pile.append(10)
                    pile.append(5)
                elif regle == 10:
                    pile.append(8)  # constante
            else:
                res += "Erreur "
                return res
    return res
                


print(analyseur(L_tokens))