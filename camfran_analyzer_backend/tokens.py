# camfran_analyzer/tokens.py
from enum import Enum
from dataclasses import dataclass

class TokenType(Enum):
    ID = "ID"
    NOUN = "NOUN"
    PRON = "PRON"
    AUX = "AUX"
    VERB = "VERB"
    SLANG = "SLANG"
    ADV = "ADV"
    ADJ = "ADJ"
    PREP = "PREP"
    CONJ = "CONJ"
    PARTICLE = "PARTICLE"
    MONEY = "MONEY"
    TIME = "TIME"
    PUNCT = "PUNCT"
    UNKNOWN = "UNKNOWN"
    EOF = "EOF"

@dataclass
class Token:
    type: TokenType
    lexeme: str
    line: int
    column: int

# Simple lexicon lists (add more as needed, from your corpus)
AUX_WORDS = {"don", "di", "go", "no", "fit", "wan", "nova", "know"}

PRON_WORDS = {"I", "i", "you", "we", "me", "my", "your", "ei", "dem", "that", "all", "person"}

PREP_WORDS = {"for", "before", "after", "like", "pass", "since"}

CONJ_WORDS = {"cuz", "if", "but", "and", "as", "so"}

ADV_WORDS = {"first", "over", "small", "just", "elan-elan", "ever", "today", "last"}

ADJ_WORDS = {"white", "dirty", "last-minute", "ready", "easy", "sharp"}

PARTICLE_WORDS = {
    "hmm", "ohh", "nor", "aabeg", "aa", "massa",
    "na", "no", "no be", "no vex", "oya", "ok", "hahaha",
    "Ahh", "Abeg"
}

TIME_WORDS = {"morning", "today", "Sunday", "night", "days", "last", "before"}

MONEY_PATTERNS = {"k", "K"}

SLANG_MULTI = [
    "quick quick",
    "jam for road",
    "over dey",
    "urgent 5k",
    "water doesn't kill",
    "short term memory",
    "fall Shock",
    "bus-burst socks",
    "no wahala",
    "life for pays",
    "man must hustle",
]

VERB_WORDS = {
    "full", "carry-am", "wash", "reach", "jam", "drag", "call", "vex", "pass",
    "upload", "fail", "rush", "cut", "submit", "cry", "see", "trowe", "trek",
    "sleep", "fear", "catch", "solve", "move", "off", "lock", "drop", "take",
    "pray", "get", "arrange", "complain", "think", "follow", "start",
}

NOUN_WORDS = {
    "galons", "tap", "house", "toilet", "road", "embouteillage", "network",
    "assignment", "rain", "bike", "petrol", "taxi", "light", "quarter",
    "sock", "socks", "chair", "skul", "course", "bench", "exam", "hunger",
    "chop", "bread", "beans", "tea", "ndole", "miondo", "campus", "bag",
    "TV", "match", "life", "pays", "degree", "transport", "alarm", "cyber",
    "belle", "topic", "grammar", "platform", "scripts",
}

# Helper: quick check if a word looks like a proper name (start uppercase)
def looks_like_id(word: str) -> bool:
    return len(word) > 0 and word[0].isupper()
