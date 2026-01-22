# camfran_analyzer/lexer.py
import re
from typing import List
from .tokens import (
    Token, TokenType, AUX_WORDS, PRON_WORDS, PREP_WORDS, CONJ_WORDS,
    ADV_WORDS, ADJ_WORDS, PARTICLE_WORDS, TIME_WORDS, SLANG_MULTI,
    VERB_WORDS, NOUN_WORDS, MONEY_PATTERNS, looks_like_id
)

PUNCT_CHARS = ",.?!:;"

def _split_raw_tokens(line: str) -> List[str]:
    # Separate punctuation as standalone tokens
    tokens = []
    current = ""
    for ch in line:
        if ch.isspace():
            if current:
                tokens.append(current)
                current = ""
        elif ch in PUNCT_CHARS:
            if current:
                tokens.append(current)
                current = ""
            tokens.append(ch)
        else:
            current += ch
    if current:
        tokens.append(current)
    return tokens

def _match_multiword_slang(words: List[str], i: int):
    """
    Try to match multi-word slang expressions starting at index i.
    Returns (lexeme, new_index) or (None, i) if no match.
    """
    # Try lengths 4,3,2
    max_len = min(4, len(words) - i)
    for length in range(max_len, 1, -1):
        candidate = " ".join(words[i:i+length])
        if candidate in SLANG_MULTI:
            return candidate, i + length
    return None, i

def _is_money(word: str) -> bool:
    # Examples: 5k, 500, 8am, 8:30
    if re.fullmatch(r"\d+[kK]", word):
        return True
    if re.fullmatch(r"\d+", word):
        return True
    if re.fullmatch(r"\d+:\d+", word):
        return True
    if re.fullmatch(r"\d+(am|pm)", word):
        return True
    return False

def _classify_single_word(word: str) -> TokenType:
    lower = word.lower()

    if word in PUNCT_CHARS:
        return TokenType.PUNCT

    if _is_money(word):
        return TokenType.MONEY

    if word in TIME_WORDS:
        return TokenType.TIME

    if lower in AUX_WORDS:
        return TokenType.AUX

    if word in PRON_WORDS or lower in PRON_WORDS:
        return TokenType.PRON

    if lower in PREP_WORDS:
        return TokenType.PREP

    if lower in CONJ_WORDS:
        return TokenType.CONJ

    if lower in ADV_WORDS:
        return TokenType.ADV

    if lower in ADJ_WORDS:
        return TokenType.ADJ

    if word in PARTICLE_WORDS or lower in PARTICLE_WORDS:
        return TokenType.PARTICLE

    if lower in VERB_WORDS:
        return TokenType.VERB

    if lower in NOUN_WORDS:
        return TokenType.NOUN

    if looks_like_id(word):
        return TokenType.ID

    return TokenType.UNKNOWN

def tokenize_line(line: str, line_no: int = 1) -> List[Token]:
    """
    Tokenize a single sentence line from the corpus.
    Returns a list of Token objects ending with EOF.
    """
    raw_tokens = _split_raw_tokens(line.strip())
    tokens: List[Token] = []
    i = 0

    while i < len(raw_tokens):
        word = raw_tokens[i]

        # Try multi-word slang first
        slang, new_i = _match_multiword_slang(raw_tokens, i)
        if slang is not None:
            tokens.append(Token(TokenType.SLANG, slang, line_no, i))
            i = new_i
            continue

        # Single word classification
        ttype = _classify_single_word(word)
        tokens.append(Token(ttype, word, line_no, i))
        i += 1

    tokens.append(Token(TokenType.EOF, "", line_no, len(raw_tokens)))
    return tokens

def tokenize_file(path: str) -> List[List[Token]]:
    sentences: List[List[Token]] = []
    with open(path, encoding="utf-8") as f:
        for idx, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            sentences.append(tokenize_line(line, line_no=idx))
    return sentences
