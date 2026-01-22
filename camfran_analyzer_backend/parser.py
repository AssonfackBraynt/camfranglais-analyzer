# camfran_analyzer/parser.py
from typing import List, Tuple, Dict, Any
from .tokens import Token, TokenType
from .grammar import PARSE_TABLE

TERMINAL_SYMBOLS = {"V", "AUX", "ID", "NOUN", "PRON", "PREP", "$"}

def token_to_terminal(tok: Token) -> str:
    """
    Map a Token to a grammar terminal symbol.
    """
    if tok.type == TokenType.VERB:
        return "V"
    if tok.type == TokenType.AUX:
        return "AUX"
    if tok.type == TokenType.ID:
        return "ID"
    if tok.type == TokenType.NOUN:
        return "NOUN"
    if tok.type == TokenType.PRON:
        return "PRON"
    if tok.type == TokenType.PREP:
        return "PREP"
    if tok.type == TokenType.EOF:
        return "$"

    # Everything else (PARTICLE, SLANG, MONEY, TIME, UNKNOWN, etc.)
    # is outside the grammar domain. The parser will reject when it sees this.
    return "UNKNOWN"

def parse_tokens(tokens: List[Token], with_trace: bool = False) -> Tuple[bool, List[Dict[str, Any]]]:
    """
    LL(1) table-driven parser.
    tokens: list ending with EOF token.
    Returns (accepted: bool, trace: list of steps).
    """
    input_terms = [token_to_terminal(t) for t in tokens]
    if input_terms[-1] != "$":
        input_terms.append("$")

    stack = ["$", "S"]
    ip = 0
    trace: List[Dict[str, Any]] = []

    while True:
        X = stack[-1]
        a = input_terms[ip]

        trace.append({
            "stack": stack.copy(),
            "input": input_terms[ip:],
            "action": "",
        })

        if X == "$" and a == "$":
            trace[-1]["action"] = "ACCEPT"
            return True, trace

        # X is a terminal
        if X in TERMINAL_SYMBOLS:
            if X == a:
                stack.pop()
                ip += 1
                trace[-1]["action"] = f"match {a}"
                continue
            else:
                trace[-1]["action"] = f"error: expected {X}, got {a}"
                return False, trace

        # UNKNOWN in input always leads to error (word not in grammar domain)
        if a == "UNKNOWN":
            trace[-1]["action"] = f"error: unknown token {tokens[ip].lexeme}"
            return False, trace

        # X is a nonterminal
        table_row = PARSE_TABLE.get(X, {})
        production = table_row.get(a)

        if production is None:
            trace[-1]["action"] = f"error: no rule for ({X}, {a})"
            return False, trace

        stack.pop()
        for symbol in reversed(production):
            stack.append(symbol)

        trace[-1]["action"] = f"{X} -> {' '.join(production)}"

def parse_sentence(tokens: List[Token]) -> bool:
    accepted, _ = parse_tokens(tokens, with_trace=False)
    return accepted
