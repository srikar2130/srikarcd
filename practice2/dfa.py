KEYWORDS = {
    "if", "else", "while", "for", "int", "float",
    "char", "return", "break", "continue", "void"
}

OPERATORS = {
    "+", "-", "*", "/", "=", "<", ">", "!"
}

DOUBLE_OPERATORS = {
    "==", "!=", "<=", ">=", "++", "--"
}

SEPARATORS = {
    "(", ")", "{", "}", "[", "]", ";", ",", ":"
}

def tokenize_with_dfa(source_code):
    i = 0
    n = len(source_code)

    while i < n:

        ch = source_code[i]

        # IDENTIFIER / KEYWORD
        if ch.isalpha() or ch == "_":

            state = "q0"
            lexeme = ""

            print(f"\nStart DFA for IDENTIFIER at {state}")

            while i < n and (source_code[i].isalnum() or source_code[i] == "_"):
                print(f"{state} --{source_code[i]}--> q1")
                state = "q1"
                lexeme += source_code[i]
                i += 1

            if lexeme in KEYWORDS:
                print(f"Accepting State: KEYWORD ({lexeme})")
            else:
                print(f"Accepting State: IDENTIFIER ({lexeme})")

        # NUMBER
        elif ch.isdigit():

            state = "q0"
            lexeme = ""

            print(f"\nStart DFA for NUMBER at {state}")

            while i < n and source_code[i].isdigit():
                print(f"{state} --{source_code[i]}--> q2")
                state = "q2"
                lexeme += source_code[i]
                i += 1

            print(f"Accepting State: NUMBER ({lexeme})")

        # STRING
        elif ch == '"':

            print("\nq0 --\"--> q_str")

            lexeme = '"'
            i += 1

            while i < n and source_code[i] != '"':
                lexeme += source_code[i]
                i += 1

            if i < n:
                lexeme += '"'
                i += 1

            print(f"Accepting State: STRING ({lexeme})")

        # COMMENTS
        elif ch == '/' and i + 1 < n and source_code[i + 1] == '/':

            lexeme = "//"
            i += 2

            while i < n and source_code[i] != '\n':
                lexeme += source_code[i]
                i += 1

            print(f"\nAccepting State: COMMENT ({lexeme})")

        # DOUBLE OPERATORS
        elif i + 1 < n and source_code[i:i+2] in DOUBLE_OPERATORS:

            op = source_code[i:i+2]

            print(f"\nq0 --{op}--> q_op")
            print(f"Accepting State: OPERATOR ({op})")

            i += 2

        # SINGLE OPERATORS
        elif ch in OPERATORS:

            print(f"\nq0 --{ch}--> q_op")
            print(f"Accepting State: OPERATOR ({ch})")

            i += 1

        # SEPARATORS
        elif ch in SEPARATORS:

            print(f"\nq0 --{ch}--> q_sep")
            print(f"Accepting State: SEPARATOR ({ch})")

            i += 1

        # WHITESPACE
        elif ch.isspace():

            i += 1

        # UNKNOWN
        else:

            print(f"\nq0 --{ch}--> q_err")
            print(f"Accepting State: UNKNOWN ({ch})")

            i += 1


source_code = """
int main() {
    int a = 10;
    if(a >= 5) {
        a++;
        // sample comment
        return a;
    }
}
"""

tokenize_with_dfa(source_code)