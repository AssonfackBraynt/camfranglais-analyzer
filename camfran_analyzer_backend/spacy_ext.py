# camfran_analyzer/spacy_ext.py

import spacy
from spacy.matcher import Matcher

nlp = spacy.load("en_core_web_sm")

matcher = Matcher(nlp.vocab)

PATTERNS = {
    "URGENT_MONEY": [
        [{"LOWER": "urgent"}, {"IS_DIGIT": True}, {"LOWER": {"IN": ["k", "k."]}}],
    ],
    "LIFE_FOR_PAYS": [
        [{"LOWER": "life"}, {"LOWER": "for"}, {"LOWER": "pays"}],
    ],
    "NETWORK_DI_DRAG": [
        [{"LOWER": "network"}, {"LOWER": "di"}, {"LOWER": "drag"}],
    ],
    "MAN_MUST_HUSTLE": [
        [{"LOWER": "man"}, {"LOWER": "must"}, {"LOWER": "hustle"}],
    ],
}

for name, patterns in PATTERNS.items():
    matcher.add(name, patterns)


def analyze_with_spacy(text: str) -> dict:
    doc = nlp(text)

    tokens = [
        {
            "text": tok.text,
            "lemma": tok.lemma_,
            "pos": tok.pos_,
            "dep": tok.dep_,
            "head": tok.head.text,
        }
        for tok in doc
    ]

    matches = []
    for match_id, start, end in matcher(doc):
        label = nlp.vocab[match_id].text
        span = doc[start:end]
        matches.append(
            {
                "label": label,
                "text": span.text,
                "start": span.start_char,
                "end": span.end_char,
            }
        )

    return {"text": text, "tokens": tokens, "matches": matches}
