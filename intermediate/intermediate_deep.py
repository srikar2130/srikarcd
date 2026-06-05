operators = {'+', '-', '*', '/'}
precedence = {'+': 1, '-': 1, '*': 2, '/': 2}


def infix_to_postfix(tokens):
    stack = []
    postfix = []

    for token in tokens:

        if token.isalnum():
            postfix.append(token)

        elif token == '(':
            stack.append(token)

        elif token == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())
            stack.pop()

        else:
            while (stack and stack[-1] != '(' and
                   precedence[stack[-1]] >= precedence[token]):
                postfix.append(stack.pop())

            stack.append(token)

    while stack:
        postfix.append(stack.pop())

    return postfix


expr = input("Enter Expression: ")

lhs, rhs = expr.split('=')

rhs = rhs.replace('(', ' ( ')
rhs = rhs.replace(')', ' ) ')

tokens = rhs.split()

postfix = infix_to_postfix(tokens)

stack = []

temp_no = 1

tac = []
quad = []
triple = []

for token in postfix:

    if token not in operators:
        stack.append(token)

    else:

        op2 = stack.pop()
        op1 = stack.pop()

        temp = f"t{temp_no}"

        tac.append(f"{temp} = {op1} {token} {op2}")

        quad.append([token, op1, op2, temp])

        if temp_no == 1:
            triple.append([token, op1, op2])
        else:
            triple.append([token, f"({temp_no-2})", op2])

        stack.append(temp)

        temp_no += 1

result = stack.pop()

tac.append(f"{lhs.strip()} = {result}")

print("\nTHREE ADDRESS CODE")
print("--------------------")

for line in tac:
    print(line)

print("\nQUADRUPLE TABLE")
print("--------------------------------------------")
print("Index\tOp\tArg1\tArg2\tResult")

for i, q in enumerate(quad, start=1):
    print(f"{i}\t{q[0]}\t{q[1]}\t{q[2]}\t{q[3]}")

print(f"{len(quad)+1}\t=\t{result}\t-\t{lhs.strip()}")

print("\nTRIPLE TABLE")
print("--------------------------------")
print("Index\tOp\tArg1\tArg2")

for i, t in enumerate(triple):
    print(f"{i}\t{t[0]}\t{t[1]}\t{t[2]}")

print(f"{len(triple)}\t=\t({len(triple)-1})\t{lhs.strip()}")

print("\nINDIRECT TRIPLE")
print("------------------")

print("\nPointer Table")

for i in range(len(triple)+1):
    print(f"{i} -> {i}")

print("\nTriple Table")
print("Index\tOp\tArg1\tArg2")

for i, t in enumerate(triple):
    print(f"{i}\t{t[0]}\t{t[1]}\t{t[2]}")

print(f"{len(triple)}\t=\t({len(triple)-1})\t{lhs.strip()}")