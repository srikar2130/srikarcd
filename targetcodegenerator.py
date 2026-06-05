# TARGET CODE GENERATION (Assembly Language)
# Converts Three Address Code to simple assembly code

def generate_target_code(tac):
    print("\n===== TARGET CODE (ASSEMBLY) =====")

    for line in tac:
        left, right = line.split("=")
        left = left.strip()
        right = right.strip()

        parts = right.split()

        # Case 1: direct assignment
        # a = 5
        # b = t1
        if len(parts) == 1:
            print(f"MOV {left}, {parts[0]}")

        # Case 2: binary operation
        # t1 = a + b
        elif len(parts) == 3:
            op1, operator, op2 = parts

            print(f"MOV R1, {op1}")

            if operator == "+":
                print(f"ADD R1, {op2}")

            elif operator == "-":
                print(f"SUB R1, {op2}")

            elif operator == "*":
                print(f"MUL R1, {op2}")

            elif operator == "/":
                print(f"DIV R1, {op2}")

            print(f"MOV {left}, R1")


# ------------------------------------
# SAMPLE THREE ADDRESS CODE INPUT
# ------------------------------------
tac = [
    "t1 = b * c",
    "t2 = a + t1",
    "d = t2",
    "x = 5"
]

generate_target_code(tac)