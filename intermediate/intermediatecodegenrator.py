temp_count = 1
quadruples = []
triples = []
equations = []

# Generate new temporary variable
def new_temp():
    global temp_count
    temp = f"t{temp_count}"
    temp_count += 1
    return temp

# Operator precedence
def precedence(op):
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0

# Convert infix to postfix
def infix_to_postfix(expr):
    stack = []
    postfix = []
    i = 0

    while i < len(expr):
        ch = expr[i]

        # Operand
        if ch.isalnum():
            postfix.append(ch)

        # Left parenthesis
        elif ch == '(':
            stack.append(ch)

        # Right parenthesis
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())
            stack.pop()

        elif ch in "+-*/":

            if ch == '-' and (i == 0 or expr[i-1] in "(+-*/"):
                postfix.append('0')

            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix.append(stack.pop())
            stack.append(ch)

        i += 1

    while stack:
        postfix.append(stack.pop())

    return ''.join(postfix)

# Generate TAC
def generate_tac(postfix):
    stack = []

    for symbol in postfix:
        if symbol.isalnum():
            stack.append(symbol)
        else:
            op2 = stack.pop()
            op1 = stack.pop()

            temp = new_temp()

            # Quadruple
            quadruples.append((symbol, op1, op2, temp))

            # Triple
            triples.append((symbol, op1, op2))

            # Equation format
            if op1 == '0' and symbol == '-':
                eq = f"{temp} = -{op2}"
            else:
                eq = f"{temp} = {op1} {symbol} {op2}"

            equations.append(eq)

            stack.append(temp)

# Print results
def print_output(postfix):
    print("\nPostfix Expression:", postfix)

    print("\nThree Address Code (Equations):")
    for eq in equations:
        print(eq)

    print("\nQuadruple Representation:")
    print("Index\tOp\tArg1\tArg2\tResult")
    for i, q in enumerate(quadruples):
        print(f"{i}\t{q[0]}\t{q[1]}\t{q[2]}\t{q[3]}")

    print("\nTriple Representation:")
    print("Index\tOp\tArg1\tArg2")
    for i, t in enumerate(triples):
        print(f"{i}\t{t[0]}\t{t[1]}\t{t[2]}")

    print("\nIndirect Triple Representation:")
    print("Pointer\tIndex")
    for i in range(len(triples)):
        print(f"{i}\t{i}")

# Main function
def main():
    expr = input("Enter infix expression: ").replace(" ", "")

    postfix = infix_to_postfix(expr)
    generate_tac(postfix)
    print_output(postfix)

# Run program
if __name__ == "__main__":
    main()