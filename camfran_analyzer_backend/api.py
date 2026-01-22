# camfran_analyzer/api.py
from flask import Flask, request, jsonify
from flask_cors import CORS

from .lexer import tokenize_line
from .parser import parse_tokens
from .spacy_ext import analyze_with_spacy

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

def tokens_to_json(tokens):
    return [
        {
            "type": t.type.value,
            "lexeme": t.lexeme,
            "line": t.line,
            "column": t.column,
        }
        for t in tokens
    ]

def guess_origin(word: str) -> str:
    w = word.lower()
    pidgin = {"massa", "dey", "na", "kwata", "bendskin", "wahala"}
    french = {"quartier", "embouteillage", "miondo", "ndole"}
    if w in pidgin:
        return "PIDGIN"
    if w in french:
        return "FRENCH"
    return "ENGLISH"


def compute_language_type(lex_list):
    langs = {item["origin"] for item in lex_list}
    order = [l for l in ["PIDGIN", "ENGLISH", "FRENCH"] if l in langs]
    return " + ".join(order) if order else "Unknown"


def simple_translation_stub(sentence: str, lex_list):
    # For now just echo; later you can make it smarter
    return sentence


@app.route("/api/lex", methods=["POST"])
def api_lex():
    data = request.get_json(force=True)
    sentence = data.get("sentence", "")
    tokens = tokenize_line(sentence, line_no=1)
    return jsonify({"tokens": tokens_to_json(tokens)})

@app.route("/api/parse", methods=["POST"])
def api_parse():
    data = request.get_json(force=True)
    sentence = data.get("sentence", "")
    tokens = tokenize_line(sentence, line_no=1)
    accepted, trace = parse_tokens(tokens, with_trace=True)
    return jsonify({
        "accepted": accepted,
        "tokens": tokens_to_json(tokens),
        "trace": trace,
    })

@app.route("/api/health", methods=["GET"])
def api_health():
    return jsonify({"status": "ok"})

@app.route("/api/spacy", methods=["POST"])
def spacy_endpoint():
    data = request.get_json(force=True) or {}
    sentence = data.get("sentence", "")
    result = analyze_with_spacy(sentence)
    return jsonify(result)

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(force=True) or {}
    sentence = data.get("sentence", "").strip()

    # 1) lexical analysis (reuse existing lexer)
    tokens = tokenize_line(sentence, line_no=1)

    lexical_analysis = []
    for t in tokens:
        if t.type.value == "EOF":
            continue
        lexical_analysis.append({
            "lexeme": t.lexeme,
            "type": t.type.value,          # e.g. NOUN, VERB, AUX
            "origin": guess_origin(t.lexeme),
        })

    # 2) token frequency
    freq = {}
    for item in lexical_analysis:
        freq[item["lexeme"]] = freq.get(item["lexeme"], 0) + 1
    token_frequency = [
        {"lexeme": k, "count": v} for k, v in freq.items()
    ]

    # 3) syntactic analysis (reuse existing parser)
    accepted, trace = parse_tokens(tokens, with_trace=True)
    syntactic = {
        "accepted": bool(accepted),
        "message": (
            "Sentence conforms to the CFG rules for Urban Yaoundé Communication."
            if accepted
            else "Sentence does not conform to the CFG rules for Urban Yaoundé Communication."
        ),
    }

    # 4) spaCy extension
    spacy_result = analyze_with_spacy(sentence)

    # 5) higher-level fields for the frontend cards
    language_type = compute_language_type(lexical_analysis)
    translation = simple_translation_stub(sentence, lexical_analysis)

    return jsonify({
        "sentence": sentence,
        "language_type": language_type,
        "translation": translation,
        "lexical_analysis": lexical_analysis,
        "token_frequency": token_frequency,
        "syntactic": syntactic,
        "spacy": spacy_result,
        "trace": trace,          # optional, if frontend ever needs it
    })


if __name__ == "__main__":
    app.run(debug=True)
