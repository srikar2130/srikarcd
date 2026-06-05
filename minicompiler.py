import re

# -----------------------------
# GLOBALS
# -----------------------------
KEYWORDS = {"int", "float"}
tokens = []
symbol_table = {}
tac = []
temp_count = 1


# -----------------------------
# LEXER (DFA STYLE)
# -----------------------------
def lexer(code):
    global tokens
    tokens = []

    i = 0
    while i < len(code):
        if code[i].isspace():
            i += 1
            continue

        # IDENTIFIER / KEYWORD
        if code[i].isalpha():
            start = i
            while i < len(code) and (code[i].isalnum() or code[i] == "_"):
                i += 1
            word = code[start:i]

            if word in KEYWORDS:
                tokens.append(("KEYWORD", word))
            else:
                tokens.append(("IDENTIFIER", word))

        # NUMBER
        elif code[i].isdigit():
            start = i
            while i < len(code) and code[i].isdigit():
                i += 1
            tokens.append(("NUMBER", code[start:i]))

        # OPERATORS
        elif code[i] in "+-*/=":
            tokens.append(("OPERATOR", code[i]))
            i += 1

        # SYMBOLS
        elif code[i] in ";()":
            tokens.append(("SYMBOL", code[i]))
            i += 1

        else:
            raise Exception(f"Invalid character: {code[i]}")


# -----------------------------
# PARSER (LL1 - Recursive)
# -----------------------------
class Parser:
    def __init__(self):
        self.pos = 0

    def current(self):
        if self.pos < len(tokens):
            return tokens[self.pos]
        return ("EOF", "EOF")

    def eat(self, ttype=None, val=None):
        tok = self.current()

        if ttype and tok[0] != ttype:
            raise Exception(f"Expected {ttype}, got {tok}")

        if val and tok[1] != val:
            raise Exception(f"Expected {val}, got {tok}")

        self.pos += 1
        return tok

    def program(self):
        while self.current()[0] != "EOF":
            self.statement()
    def statement(self):
        self.eat("KEYWORD")
        var = self.eat("IDENTIFIER")[1]

        if var in symbol_table:
            raise Exception(f"Redeclaration: {var}")

        # Case 1: int a;
        if self.current()[1] == ";":
            self.eat("SYMBOL", ";")
            symbol_table[var] = None

        # Case 2: int a = expr;
        elif self.current()[1] == "=":
            self.eat("OPERATOR", "=")
            expr_val = self.expr()
            self.eat("SYMBOL", ";")

            symbol_table[var] = expr_val
            tac.append(f"{var} = {expr_val}")

        else:
            raise Exception("Expected ';' or '='")
    def expr(self):
        left = self.term()

        while self.current()[1] in {"+", "-"}:
            op = self.eat("OPERATOR")[1]
            right = self.term()

            global temp_count
            temp = f"t{temp_count}"
            temp_count += 1

            tac.append(f"{temp} = {left} {op} {right}")
            left = temp

        return left

    def term(self):
        left = self.factor()

        while self.current()[1] in {"*", "/"}:
            op = self.eat("OPERATOR")[1]
            right = self.factor()

            global temp_count
            temp = f"t{temp_count}"
            temp_count += 1

            tac.append(f"{temp} = {left} {op} {right}")
            left = temp

        return left

    def factor(self):
        tok = self.current()

        if tok[0] == "NUMBER":
            return self.eat("NUMBER")[1]

        elif tok[0] == "IDENTIFIER":
            return self.eat("IDENTIFIER")[1]

        elif tok[1] == "(":
            self.eat("SYMBOL", "(")
            val = self.expr()
            self.eat("SYMBOL", ")")
            return val

        else:
            raise Exception("Invalid expression")


# -----------------------------
# OPTIMIZATION
# -----------------------------
def optimize():
    optimized = []

    for line in tac:
        match = re.match(r'(t\d+) = (\d+) ([+\-*/]) (\d+)', line)

        if match:
            temp, a, op, b = match.groups()
            result = eval(f"{a}{op}{b}")
            optimized.append(f"{temp} = {result}")
        else:
            optimized.append(line)

    return optimized


# -----------------------------
# TARGET CODE
# -----------------------------
def generate_target(code):
    asm = []

    for line in code:
        left, right = line.split("=")
        left = left.strip()
        right = right.strip()

        parts = right.split()

        if len(parts) == 1:
            asm.append(f"MOV {left}, {parts[0]}")

        else:
            a, op, b = parts

            asm.append(f"MOV R1, {a}")

            if op == "+":
                asm.append(f"ADD R1, {b}")
            elif op == "-":
                asm.append(f"SUB R1, {b}")
            elif op == "*":
                asm.append(f"MUL R1, {b}")
            elif op == "/":
                asm.append(f"DIV R1, {b}")

            asm.append(f"MOV {left}, R1")

    return asm


# -----------------------------
# MAIN
# -----------------------------
def main():
    global symbol_table, tac, temp_count

    n = int(input("Enter number of lines: "))
    lines = [input() for _ in range(n)]

    code = "\n".join(lines)

    try:
        lexer(code)

        parser = Parser()
        parser.program()

        optimized = optimize()
        asm = generate_target(optimized)

        print("\nTOKENS:")
        for t in tokens:
            print(t)

        print("\nSYMBOL TABLE:")
        for k, v in symbol_table.items():
            print(k, "=", v)

        print("\nTHREE ADDRESS CODE:")
        for i in tac:
            print(i)

        print("\nOPTIMIZED CODE:")
        for i in optimized:
            print(i)

        print("\nTARGET CODE:")
        for i in asm:
            print(i)

        print("\nCompilation Successful")

    except Exception as e:
        print("Error:", e)


main()