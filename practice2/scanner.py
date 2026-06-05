import re

keywords = {
    "if", "else", "for", "while", "def", "class",
    "return", "import", "from", "try", "except"
}

token_specification = [
    ("NUMBER", r"\d+(\.\d+)?"),
    ("STRING", r'"[^"]*"'),
    ("ID", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR", r"==|!=|<=|>=|=|\+|-|\*|/|<|>"),
    ("DELIMITER", r"[(){}\[\]:,.;]"),
    ("SKIP", r"[ \t\n]+"),
    ("MISMATCH", r"."),
]

tok_regex = "|".join(
    f"(?P<{name}>{pattern})"
    for name, pattern in token_specification
)

code = open("sample.py").read()

for match in re.finditer(tok_regex, code):
    kind = match.lastgroup
    value = match.group()

    if kind == "ID" and value in keywords:
        print("KEYWORD   :", value)
    elif kind == "SKIP":
        continue
    else:
        print(f"{kind:10}: {value}")