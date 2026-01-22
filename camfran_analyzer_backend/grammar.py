# camfran_analyzer/grammar.py

# Nonterminals
NONTERMINALS = ["S", "IMP", "STMT", "NP", "VP", "PP"]

# Terminals used in the parse table (abstract categories)
TERMINALS = ["V", "AUX", "ID", "NOUN", "PRON", "PREP", "$"]

# Grammar productions: A -> list of RHS alternatives (each RHS is list of symbols)
# This grammar supports:
#  - Statements:   NP VP         (e.g. "network di drag", "Eneo no cut light")
#  - Imperatives:  VP            (e.g. "take your bag", "drop me")
#  - NP:           ID | NOUN | PRON
#  - VP patterns (in the full GRAMMAR list):
#        V NP
#        V NP PP
#        AUX V
#        AUX V NP
#        AUX V PP
GRAMMAR = {
    "S":   [["IMP"], ["STMT"]],

    "IMP": [["VP"]],

    "STMT": [["NP", "VP"]],

    "NP":  [["ID"], ["NOUN"], ["PRON"]],

    "VP":  [
        ["V", "NP"],          # V NP
        ["V", "NP", "PP"],    # V NP PP
        ["AUX", "V"],         # AUX V
        ["AUX", "V", "NP"],   # AUX V NP
        ["AUX", "V", "PP"],   # AUX V PP
    ],

    "PP":  [["PREP", "NP"]],
}

# LL(1) parse table: M[nonterminal][terminal] = RHS.
# For LL(1) simplicity, we choose ONE representative production per lookahead.
PARSE_TABLE = {
    "S": {
        "V":   ["IMP"],       # Imperative starting with a verb
        "AUX": ["IMP"],
        "ID":  ["STMT"],      # Statement starting with NP
        "NOUN":["STMT"],
        "PRON":["STMT"],
    },
    "IMP": {
        "V":   ["VP"],
        "AUX": ["VP"],
    },
    "STMT": {
        "ID":   ["NP", "VP"],
        "NOUN": ["NP", "VP"],
        "PRON": ["NP", "VP"],
    },
    "NP": {
        "ID":   ["ID"],
        "NOUN": ["NOUN"],
        "PRON": ["PRON"],
    },
    # Representative VP rules for LL(1):
    #  - If we see V first, use V NP (imperative like "drop me").
    #  - If we see AUX first, use AUX V (statement core like "network di drag" after NP).
    "VP": {
        "V":   ["V", "NP"],
        "AUX": ["AUX", "V", "NP"],
    },
    "PP": {
        "PREP": ["PREP", "NP"],
    },
}
