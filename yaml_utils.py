import yaml
from tree import Node


def build_tree_from_dict(data):
    if data is None:
        return None

    node = Node(data.get("value"))
    node.left = build_tree_from_dict(data.get("left"))
    node.right = build_tree_from_dict(data.get("right"))
    return node


def build_tree_from_yaml(filename):
    with open(filename, "r") as f:
        data = yaml.safe_load(f)
    return build_tree_from_dict(data)
