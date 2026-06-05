# ==========================================================
# TARGET CODE IMPROVEMENT USING OPTIMIZATION TECHNIQUES
# ==========================================================

import re

# ----------------------------------------------------------
# INPUT
# ----------------------------------------------------------

code = []

n = int(input("Enter number of lines: "))

print("Enter Three Address Code:")

for _ in range(n):
    code.append(input())


# ----------------------------------------------------------
# PRINT FUNCTION
# ----------------------------------------------------------

def print_code(title, lines):
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    for line in lines:
        print(line)


# ----------------------------------------------------------
# 1. CONSTANT FOLDING
# ----------------------------------------------------------

def constant_folding(lines):

    result = []

    for line in lines:

        m = re.match(r'(\w+)\s*=\s*(\d+)\s*([\+\-\*/])\s*(\d+)', line)

        if m:

            var, a, op, b = m.groups()
            value = eval(f"{a}{op}{b}")

            result.append(f"{var} = {value}")

        else:
            result.append(line)

    return result


# ----------------------------------------------------------
# 2. CONSTANT PROPAGATION
# ----------------------------------------------------------

def constant_propagation(lines):

    consts = {}
    result = []

    for line in lines:

        m = re.match(r'(\w+)\s*=\s*(\d+)$', line)

        if m:

            var, val = m.groups()
            consts[var] = val

            result.append(line)
            continue

        lhs_match = re.match(r'(\w+)\s*=', line)

        if lhs_match:

            lhs = lhs_match.group(1)

            if lhs in consts:
                del consts[lhs]

        new_line = line

        for var, val in consts.items():
            new_line = re.sub(rf'\b{var}\b', val, new_line)

        result.append(new_line)

    return result


# ----------------------------------------------------------
# 3. COMMON SUBEXPRESSION ELIMINATION
# ----------------------------------------------------------

def common_subexpression(lines):

    expr_map = {}
    result = []

    for line in lines:

        m = re.match(r'(\w+)\s*=\s*(\w+\s*[\+\-\*/]\s*\w+)', line)

        if m:

            var, expr = m.groups()
            expr = expr.strip()

            remove = []

            for e in expr_map:

                vars_in_expr = re.findall(r'\w+', e)

                if var in vars_in_expr:
                    remove.append(e)

            for r in remove:
                del expr_map[r]

            if expr in expr_map:
                result.append(f"{var} = {expr_map[expr]}")
            else:
                expr_map[expr] = var
                result.append(line)

        else:
            result.append(line)

    return result


# ----------------------------------------------------------
# 4. DEAD CODE ELIMINATION
# ----------------------------------------------------------

def dead_code_elimination(lines):

    live = set()

    # Mark last assigned variable live
    for line in reversed(lines):
        if "=" in line:
            live.add(line.split("=")[0].strip())
            break

    result = []

    for line in reversed(lines):

        if "=" in line:

            lhs, rhs = map(str.strip, line.split("=", 1))

            if lhs in live:

                result.append(line)

                live.remove(lhs)

                vars_used = re.findall(r'[A-Za-z_]\w*', rhs)

                for v in vars_used:
                    live.add(v)

        else:
            result.append(line)

            vars_used = re.findall(r'[A-Za-z_]\w*', line)

            for v in vars_used:
                live.add(v)

    result.reverse()
    return result


# ----------------------------------------------------------
# 5. PEEPHOLE OPTIMIZATION
# ----------------------------------------------------------

def peephole(lines):

    result = []

    for line in lines:

        if line.strip() == "MOV R1, R1":
            continue

        if re.search(r'\+ 0$', line):
            line = re.sub(r'\s*\+\s*0$', '', line)

        if re.search(r'\* 1$', line):
            line = re.sub(r'\s*\*\s*1$', '', line)

        result.append(line)

    return result


# ----------------------------------------------------------
# 6. STRENGTH REDUCTION
# ----------------------------------------------------------

def strength_reduction(lines):

    result = []

    for line in lines:

        m = re.match(r'(\w+)\s*=\s*(\w+)\s*\*\s*2$', line)

        if m:
            lhs, rhs = m.groups()
            result.append(f"{lhs} = {rhs} + {rhs}")
            continue

        m = re.match(r'(\w+)\s*=\s*(\w+)\s*\*\s*4$', line)

        if m:
            lhs, rhs = m.groups()
            result.append(f"{lhs} = {rhs} << 2")
            continue

        m = re.match(r'(\w+)\s*=\s*(\w+)\s*/\s*2$', line)

        if m:
            lhs, rhs = m.groups()
            result.append(f"{lhs} = {rhs} >> 1")
            continue

        result.append(line)

    return result


# ----------------------------------------------------------
# MAIN
# ----------------------------------------------------------

print_code("ORIGINAL CODE", code)

code = constant_folding(code)
print_code("AFTER CONSTANT FOLDING", code)

code = constant_propagation(code)
print_code("AFTER CONSTANT PROPAGATION", code)

code = common_subexpression(code)
print_code("AFTER COMMON SUBEXPRESSION ELIMINATION", code)

code = dead_code_elimination(code)
print_code("AFTER DEAD CODE ELIMINATION", code)

code = peephole(code)
print_code("AFTER PEEPHOLE OPTIMIZATION", code)

code = strength_reduction(code)
print_code("AFTER STRENGTH REDUCTION (FINAL CODE)", code)



# 11
# a = 5
# b = 10
# t1 = 5 + 3
# t2 = a + b
# t3 = a + b
# x = t3
# y = x
# z = y
# unused = 100
# print(z)
# MOV R1, R1