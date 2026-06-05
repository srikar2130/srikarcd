keywords = {
    "if", "else", "for", "while", "def", "class",
    "return", "import", "from", "try", "except"
}

operators = {
    "+", "-", "*", "/", "=", "==",
    "<", ">", "<=", ">=", "!="
}

delimiters = {
    "(", ")", "{", "}", "[", "]",
    ",", ";", ":"
}

code = """
x = 10
if x > 5:
    print("Hello")
"""

tokens = code.split()

for token in tokens:

    if token in keywords:
        print("KEYWORD    :", token)

    elif token in operators:
        print("OPERATOR   :", token)

    elif token in delimiters:
        print("DELIMITER  :", token)

    elif token.isdigit():
        print("NUMBER     :", token)

    elif token[0].isalpha() or token[0] == '_':
        print("IDENTIFIER :", token)

    else:
        print("UNKNOWN    :", token)