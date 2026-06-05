# ==========================================================
# TARGET CODE IMPROVEMENT USING OPTIMIZATION TECHNIQUES
# All in One File (Python)
#
# Techniques Used:
# 1. Constant Folding
# 2. Constant Propagation
# 3. Common Subexpression Elimination
# 4. Dead Code Elimination
# 5. Peephole Optimization
# 6. Strength Reduction
# ==========================================================

import re

# ----------------------------------------------------------
# SAMPLE CODE
# ----------------------------------------------------------

code = [
    "a = 5",
    "b = 10",
    "t1 = 5 + 3",
    "t2 = a + b",
    "t3 = a + b",
    "x = t3",
    "y = x",
    "z = y",
    "p = q * 2",
    "r = s * 4",
    "m = n / 2",
    "unused = 100",
    "MOV R1, R1"
]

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
            val = eval(f"{a}{op}{b}")
            result.append(f"{var} = {val}")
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

        new_line = line

        for var in consts:
            new_line = re.sub(rf'\b{var}\b', consts[var], new_line)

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
    used = set()

    for line in lines:
        parts = line.split("=")
        if len(parts) == 2:
            rhs = parts[1]
            vars_used = re.findall(r'[A-Za-z_]\w*', rhs)

            for v in vars_used:
                used.add(v)

    result = []

    for line in lines:
        parts = line.split("=")

        if len(parts) == 2:
            lhs = parts[0].strip()

            if lhs.startswith("t") or lhs in used:
                result.append(line)
        else:
            result.append(line)

    return result


# ----------------------------------------------------------
# 5. PEEPHOLE OPTIMIZATION
# ----------------------------------------------------------

def peephole(lines):
    result = []

    for line in lines:

        # remove useless move
        if line.strip() == "MOV R1, R1":
            continue

        # remove add zero
        if re.search(r'\+ 0$', line):
            line = re.sub(r'\s*\+\s*0$', '', line)

        # remove multiply by 1
        if re.search(r'\* 1$', line):
            line = re.sub(r'\s*\*\s*1$', '', line)

        result.append(line)

    return result


# ----------------------------------------------------------
# 6. STRENGTH REDUCTION
# x = y * 2 -> x = y + y
# x = y * 4 -> x = y << 2
# x = y / 2 -> x = y >> 1
# ----------------------------------------------------------

def strength_reduction(lines):
    result = []

    for line in lines:

        # multiply by 2
        m = re.match(r'(\w+)\s*=\s*(\w+)\s*\*\s*2$', line)
        if m:
            lhs, rhs = m.groups()
            result.append(f"{lhs} = {rhs} + {rhs}")
            continue

        # multiply by 4
        m = re.match(r'(\w+)\s*=\s*(\w+)\s*\*\s*4$', line)
        if m:
            lhs, rhs = m.groups()
            result.append(f"{lhs} = {rhs} << 2")
            continue

        # divide by 2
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