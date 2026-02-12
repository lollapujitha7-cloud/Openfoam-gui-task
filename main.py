from tree import Node, add_node_by_path, print_tree
from yaml_utils import build_tree_from_yaml

print("Program started")

if __name__ == "__main__":
    root = Node(10)
    print("Initial tree:")
    print_tree(root)

    add_node_by_path(root, "L", 4)
    add_node_by_path(root, "R", 15)
    add_node_by_path(root, "LL", 3)
    add_node_by_path(root, "LR", 7)
    add_node_by_path(root, "RR", 18)

    print("\nTree after additions:")
    print_tree(root)

    print("\nTree from YAML:")
    yaml_root = build_tree_from_yaml("test.yaml")
    print_tree(yaml_root)
