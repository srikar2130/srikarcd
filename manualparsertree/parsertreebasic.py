class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Parser:

    def __init__(self, expr):
        self.expr = expr.replace(" ", "")
        self.pos = 0

    def current(self):
        if self.pos < len(self.expr):
            return self.expr[self.pos]
        return None

    def factor(self):

        if self.current() == '(':

            self.pos += 1
            node = self.expr_rule()
            self.pos += 1

            return node

        ch = self.current()

        node = Node(ch)
        self.pos += 1

        return node

    def term(self):

        node = self.factor()

        while self.current() in ['*', '/']:

            op = self.current()
            self.pos += 1

            new_node = Node(op)
            new_node.left = node
            new_node.right = self.factor()

            node = new_node

        return node

    def expr_rule(self):

        node = self.term()

        while self.current() in ['+', '-']:

            op = self.current()
            self.pos += 1

            new_node = Node(op)
            new_node.left = node
            new_node.right = self.term()

            node = new_node

        return node


def print_tree(root, level=0):

    if root is not None:

        print_tree(root.right, level + 1)

        print("    " * level + str(root.value))

        print_tree(root.left, level + 1)


expression = input("Enter Expression: ")

parser = Parser(expression)

tree = parser.expr_rule()

print("\nParse Tree\n")

print_tree(tree)