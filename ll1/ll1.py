from collections import defaultdict

# ==========================================================
# LL(1) GRAMMAR
# ==========================================================

grammar = {
    "E": [["T", "E'"]],
    "E'": [["+", "T", "E'"], ["ε"]],
    "T": [["F", "T'"]],
    "T'": [["*", "F", "T'"], ["ε"]],
    "F": [["(", "E", ")"], ["id"]]
}

start_symbol = "E"

non_terminals = set(grammar.keys())

terminals = set()

for prods in grammar.values():
    for prod in prods:
        for sym in prod:
            if sym not in non_terminals and sym != "ε":
                terminals.add(sym)

terminals.add("$")

# ==========================================================
# FIRST
# ==========================================================

FIRST = defaultdict(set)

for t in terminals:
    FIRST[t] = {t}

FIRST["ε"] = {"ε"}


def first_of_string(symbols):

    result = set()

    if len(symbols) == 0:
        result.add("ε")
        return result

    for symbol in symbols:

        result |= (FIRST[symbol] - {"ε"})

        if "ε" not in FIRST[symbol]:
            return result

    result.add("ε")

    return result


def compute_first():

    changed = True

    while changed:

        changed = False

        for head, productions in grammar.items():

            for prod in productions:

                before = len(FIRST[head])

                if prod == ["ε"]:

                    FIRST[head].add("ε")

                else:

                    FIRST[head] |= first_of_string(prod)

                if len(FIRST[head]) > before:

                    changed = True


compute_first()

# ==========================================================
# FOLLOW
# ==========================================================

FOLLOW = defaultdict(set)

FOLLOW[start_symbol].add("$")


def compute_follow():

    changed = True

    while changed:

        changed = False

        for head, productions in grammar.items():

            for prod in productions:

                for i, B in enumerate(prod):

                    if B not in grammar:
                        continue

                    beta = prod[i + 1:]

                    before = len(FOLLOW[B])

                    first_beta = first_of_string(beta)

                    FOLLOW[B] |= (first_beta - {"ε"})

                    if "ε" in first_beta or len(beta) == 0:

                        FOLLOW[B] |= FOLLOW[head]

                    if len(FOLLOW[B]) > before:

                        changed = True


compute_follow()

# ==========================================================
# LL(1) TABLE
# ==========================================================

TABLE = defaultdict(dict)

for head, productions in grammar.items():

    for prod in productions:

        first_prod = first_of_string(prod)

        for terminal in (first_prod - {"ε"}):

            TABLE[head][terminal] = prod

        if "ε" in first_prod:

            for terminal in FOLLOW[head]:

                TABLE[head][terminal] = prod

# ==========================================================
# PRINT FIRST
# ==========================================================

def print_first():

    print("\n========== FIRST ==========\n")

    for nt in grammar:

        print(f"FIRST({nt}) = {FIRST[nt]}")


# ==========================================================
# PRINT FOLLOW
# ==========================================================

def print_follow():

    print("\n========== FOLLOW ==========\n")

    for nt in grammar:

        print(f"FOLLOW({nt}) = {FOLLOW[nt]}")


# ==========================================================
# PRINT TABLE
# ==========================================================

def print_table():

    terminal_order = ["id", "+", "*", "(", ")", "$"]

    print("\n========== LL(1) TABLE ==========\n")

    print(f"{'NT':<10}", end="")

    for t in terminal_order:
        print(f"{t:<20}", end="")

    print()

    print("-" * 140)

    for nt in grammar:

        print(f"{nt:<10}", end="")

        for t in terminal_order:

            if t in TABLE[nt]:

                prod = " ".join(TABLE[nt][t])

                print(f"{nt}->{prod:<15}", end="")

            else:

                print(f"{'-':<20}", end="")

        print()


# ==========================================================
# PARSER
# ==========================================================

def parse(tokens):

    stack = ["$", start_symbol]

    tokens.append("$")

    ptr = 0

    print("\n========== PARSING ==========\n")

    print(
        f"{'STACK':<40}"
        f"{'INPUT':<35}"
        f"{'ACTION'}"
    )

    while True:

        top = stack[-1]

        current = tokens[ptr]

        if top == "$" and current == "$":

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"ACCEPT"
            )

            return True

        if top not in grammar:

            if top == current:

                print(
                    f"{str(stack):<40}"
                    f"{str(tokens[ptr:]):<35}"
                    f"MATCH {current}"
                )

                stack.pop()

                ptr += 1

            else:

                print(
                    f"{str(stack):<40}"
                    f"{str(tokens[ptr:]):<35}"
                    f"ERROR"
                )

                return False

        else:

            if current not in TABLE[top]:

                print(
                    f"{str(stack):<40}"
                    f"{str(tokens[ptr:]):<35}"
                    f"ERROR"
                )

                return False

            production = TABLE[top][current]

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"{top} -> {' '.join(production)}"
            )

            stack.pop()

            if production != ["ε"]:

                for symbol in reversed(production):

                    stack.append(symbol)


# ==========================================================
# MAIN
# ==========================================================

print_first()

print_follow()

print_table()

user_input = input(
    "\nEnter input string (example: id + id * id): "
)

tokens = user_input.strip().split()

accepted = parse(tokens)

if accepted:
    print("\nSTRING ACCEPTED")
else:
    print("\nSTRING REJECTED")