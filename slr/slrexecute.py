
from collections import defaultdict, deque

# ==========================================================
# GRAMMAR
# ==========================================================

grammar = {
    "E": [["E", "+", "T"], ["T"]],
    "T": [["T", "*", "F"], ["F"]],
    "F": [["(", "E", ")"], ["id"]]
}

start_symbol = "E"

# ==========================================================
# AUGMENTED GRAMMAR
# ==========================================================

aug_start = start_symbol + "'"

aug_grammar = {
    aug_start: [[start_symbol]]
}

for k, v in grammar.items():
    aug_grammar[k] = v

# ==========================================================
# TERMINALS / NONTERMINALS
# ==========================================================

non_terminals = list(aug_grammar.keys())

terminals = set()

for head, productions in aug_grammar.items():
    for prod in productions:
        for symbol in prod:
            if symbol not in aug_grammar:
                terminals.add(symbol)

terminals.add("$")

# ==========================================================
# FIRST
# ==========================================================

FIRST = defaultdict(set)

def compute_first():

    changed = True

    while changed:

        changed = False

        for head, productions in aug_grammar.items():

            for prod in productions:

                symbol = prod[0]

                if symbol not in aug_grammar:

                    if symbol not in FIRST[head]:
                        FIRST[head].add(symbol)
                        changed = True

                else:

                    before = len(FIRST[head])

                    FIRST[head] |= FIRST[symbol]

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

        for head, productions in aug_grammar.items():

            for prod in productions:

                for i in range(len(prod)):

                    B = prod[i]

                    if B not in aug_grammar:
                        continue

                    beta = prod[i + 1:]

                    if beta:

                        sym = beta[0]

                        before = len(FOLLOW[B])

                        if sym in aug_grammar:
                            FOLLOW[B] |= FIRST[sym]
                        else:
                            FOLLOW[B].add(sym)

                        if len(FOLLOW[B]) > before:
                            changed = True

                    else:

                        before = len(FOLLOW[B])

                        FOLLOW[B] |= FOLLOW[head]

                        if len(FOLLOW[B]) > before:
                            changed = True


compute_follow()

# ==========================================================
# CLOSURE
# ==========================================================

def closure(items):

    closure_set = set(items)

    changed = True

    while changed:

        changed = False

        new_items = set(closure_set)

        for head, prod, dot in closure_set:

            if dot < len(prod):

                symbol = prod[dot]

                if symbol in aug_grammar:

                    for p in aug_grammar[symbol]:

                        item = (symbol, tuple(p), 0)

                        if item not in new_items:
                            new_items.add(item)
                            changed = True

        closure_set = new_items

    return closure_set


# ==========================================================
# GOTO
# ==========================================================

def goto(items, symbol):

    moved = set()

    for head, prod, dot in items:

        if dot < len(prod) and prod[dot] == symbol:

            moved.add((head, prod, dot + 1))

    return closure(moved)


# ==========================================================
# CANONICAL LR(0) COLLECTION
# ==========================================================

start_item = closure([
    (aug_start, tuple([start_symbol]), 0)
])

C = [start_item]

queue = deque([start_item])

while queue:

    I = queue.popleft()

    for symbol in terminals.union(non_terminals):

        g = goto(I, symbol)

        if g and g not in C:

            C.append(g)

            queue.append(g)

# ==========================================================
# PRINT STATES
# ==========================================================

def print_states():

    print("\n========== LR(0) ITEM SETS ==========\n")

    for idx, state in enumerate(C):

        print(f"I{idx}")

        for head, prod, dot in sorted(state):

            rhs = list(prod)

            rhs.insert(dot, ".")

            print(f"{head} -> {' '.join(rhs)}")

        print()


# ==========================================================
# BUILD SLR TABLE
# ==========================================================

ACTION = defaultdict(dict)

GOTO_TABLE = defaultdict(dict)

for i, I in enumerate(C):

    for head, prod, dot in I:

        # shift

        if dot < len(prod):

            symbol = prod[dot]

            g = goto(I, symbol)

            if g:

                j = C.index(g)

                if symbol in terminals:

                    ACTION[i][symbol] = ("S", j)

                else:

                    GOTO_TABLE[i][symbol] = j

        # reduce / accept

        else:

            if head == aug_start:

                ACTION[i]["$"] = ("ACC",)

            else:

                for f in FOLLOW[head]:

                    if f in ACTION[i]:

                        print(
                            f"Conflict at state {i}, symbol {f}"
                        )

                    ACTION[i][f] = (
                        "R",
                        (head, prod)
                    )

# ==========================================================
# PRINT FIRST FOLLOW
# ==========================================================

def print_first_follow():

    print("\n========== FIRST ==========\n")

    for nt in non_terminals:

        print(f"FIRST({nt}) = {FIRST[nt]}")

    print("\n========== FOLLOW ==========\n")

    for nt in grammar:

        print(f"FOLLOW({nt}) = {FOLLOW[nt]}")


# ==========================================================
# PRINT TABLE
# ==========================================================

def print_table():

    print("\nSLR PARSING TABLE\n")

    terminals_order = ["id", "+", "*", "(", ")", "$"]
    nonterminals_order = ["E", "T", "F"]

    print(
        f"{'State':<8}",
        end=""
    )

    for t in terminals_order:
        print(f"{t:<10}", end="")

    for nt in nonterminals_order:
        print(f"{nt:<8}", end="")

    print()

    print("-" * 80)

    prod_no = {}

    n = 1

    for head, prods in grammar.items():

        for p in prods:

            prod_no[(head, tuple(p))] = n
            n += 1

    for state in range(len(C)):

        print(f"{state:<8}", end="")

        for t in terminals_order:

            if t in ACTION[state]:

                act = ACTION[state][t]

                if act[0] == "S":

                    val = f"S{act[1]}"

                elif act[0] == "R":

                    head, rhs = act[1]

                    val = f"R{prod_no[(head,rhs)]}"

                else:

                    val = "ACC"

                print(f"{val:<10}", end="")

            else:

                print(f"{'-':<10}", end="")

        for nt in nonterminals_order:

            if nt in GOTO_TABLE[state]:

                print(
                    f"{GOTO_TABLE[state][nt]:<8}",
                    end=""
                )

            else:

                print(f"{'-':<8}", end="")

        print()

    print("\nProductions")

    for (head, rhs), num in sorted(
        prod_no.items(),
        key=lambda x: x[1]
    ):
        print(
            f"R{num}: {head} -> {' '.join(rhs)}"
        )
# ==========================================================
# PARSER
# ==========================================================

def parse(tokens):

    stack = [0]

    tokens.append("$")

    ptr = 0

    print("\n========== PARSING ==========\n")

    print(
        f"{'STACK':<40}"
        f"{'INPUT':<35}"
        f"{'ACTION'}"
    )

    while True:

        state = stack[-1]

        current = tokens[ptr]

        if current not in ACTION[state]:

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"ERROR"
            )

            return False

        action = ACTION[state][current]

        if action[0] == "S":

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"SHIFT {action[1]}"
            )

            stack.append(current)
            stack.append(action[1])

            ptr += 1

        elif action[0] == "R":

            head, prod = action[1]

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"REDUCE {head} -> {' '.join(prod)}"
            )

            for _ in range(
                2 * len(prod)
            ):
                stack.pop()

            state = stack[-1]

            stack.append(head)

            stack.append(
                GOTO_TABLE[state][head]
            )

        else:

            print(
                f"{str(stack):<40}"
                f"{str(tokens[ptr:]):<35}"
                f"ACCEPT"
            )

            return True


# ==========================================================
# MAIN
# ==========================================================

print_first_follow()

print_states()

print_table()

user_input = input(
    "\nEnter input string (example: id + id * id): "
)

tokens = user_input.strip().split()

accepted = parse(tokens)

print(
    "\nSTRING ACCEPTED"
    if accepted
    else "\nSTRING REJECTED"
)

