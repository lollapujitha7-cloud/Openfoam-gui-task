class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def print_tree(root, level=0, label="Root"):
    if root is None:
        return
    indent = "    " * level
    print(f"{indent}{label}:{root.value}")
    if root.left or root.right:
        print_tree(root.left, level + 1, "L---")
        print_tree(root.right, level + 1, "R---")


def add_node_by_path(root, path, value):
    current = root
    for direction in path[:-1]:
        if direction == "L":
            if current.left is None:
                current.left = Node(None)
            current = current.left
        elif direction == "R":
            if current.right is None:
                current.right = Node(None)
            current = current.right

    if path[-1] == "L":
        current.left = Node(value)
    elif path[-1] == "R":
        current.right = Node(value)
