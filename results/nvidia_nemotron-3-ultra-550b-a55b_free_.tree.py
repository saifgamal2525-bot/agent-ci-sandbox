def depth(node):
    """Calculate the maximum depth of a binary tree.

    Args:
        node (dict): A dictionary representing a binary tree node with
            keys "left" and "right" for child nodes. None represents an empty tree.

    Returns:
        int: The maximum depth of the tree. Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Count the number of leaf nodes in a binary tree.

    A leaf node is defined as a node with no children (both left and right are None).

    Args:
        node (dict): A dictionary representing a binary tree node with
            keys "left" and "right" for child nodes. None represents an empty tree.

    Returns:
        int: The number of leaf nodes in the tree. Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
