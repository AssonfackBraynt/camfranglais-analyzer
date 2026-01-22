# scripts/run_parser.py
from camfran_analyzer.lexer import tokenize_line
from camfran_analyzer.parser import parse_tokens

def main():
    text = input("Enter sentence: ")
    tokens = tokenize_line(text, line_no=1)
    accepted, trace = parse_tokens(tokens, with_trace=True)
    for step in trace:
        print(f"Stack: {step['stack']}, Input: {step['input']}, Action: {step['action']}")
    print("ACCEPTED" if accepted else "REJECTED")

if __name__ == "__main__":
    main()
