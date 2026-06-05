KEYWORDS = {"if", "else", "while", "for", "int", "float", "char", "return"}

OPERATORS = {"+", "-", "*", "/", "="}

SEPARATORS = {"(", ")", "{", "}", ";", ","}


def tokenize(code):

    i = 0

    while i < len(code):

        if code[i].isspace():
            i += 1
            continue

        # Identifier / Keyword
        if code[i].isalpha():

            lexeme = ""

            while i < len(code) and code[i].isalnum():
                lexeme += code[i]
                i += 1

            for j in range(len(lexeme) - 1):
                print(f"{lexeme[j]} -> {lexeme[j+1]}")

            if lexeme in KEYWORDS:
                print(f"{lexeme[-1]} -> KEYWORD")
            else:
                print(f"{lexeme[-1]} -> IDENTIFIER")

            print()

        # Number
        elif code[i].isdigit():

            lexeme = ""

            while i < len(code) and code[i].isdigit():
                lexeme += code[i]
                i += 1

            for j in range(len(lexeme) - 1):
                print(f"{lexeme[j]} -> {lexeme[j+1]}")

            print(f"{lexeme[-1]} -> NUMBER")
            print()

        # Operator
        elif code[i] in OPERATORS:

            print(f"{code[i]} -> OPERATOR\n")
            i += 1

        # Separator
        elif code[i] in SEPARATORS:

            print(f"{code[i]} -> SEPARATOR\n")
            i += 1

        else:

            print(f"{code[i]} -> UNKNOWN\n")
            i += 1


code = input("Enter source code: ")
tokenize(code)