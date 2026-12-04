def depth(node):
    """Calculate the maximum depth of a binary tree.

    Args:
        node (dict or None): The root node of the binary tree. Each node is a
            dictionary with optional 'left' and 'right' keys pointing to child
            nodes, or None if the tree is empty.

    Returns:
        int: The maximum depth (height) of the tree. Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Count the number of leaf nodes in a binary tree.

    A leaf node is a node that has no children (both 'left' and 'right' are None).

    Args:
        node (dict or None): The root node of the binary tree. Each node is a
            dictionary with optional 'left' and 'right' keys pointing to child
            nodes, or None if the tree is empty.

    Returns:
        int: The total number of leaf nodes in the tree. Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
