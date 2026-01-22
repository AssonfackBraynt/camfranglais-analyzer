# scripts/run_lexer.py
from camfran_analyzer.lexer import tokenize_file

def main():
    sentences = tokenize_file("camfran_analyzer/data/corpus.txt")
    for sent_idx, tokens in enumerate(sentences, start=1):
        print(f"Sentence {sent_idx}:")
        for t in tokens:
            print(f"  {t.type.value:<8} {t.lexeme}")
        print()

if __name__ == "__main__":
    main()
