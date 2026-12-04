def depth(node):
    """Return the maximum depth of the tree rooted at node.

    Args:
        node: A dict-like node with 'left' and 'right' keys, or None.

    Returns:
        int: Number of nodes on the longest path from the root to a leaf.
        A None tree has depth 0.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the tree rooted at node.

    Args:
        node: A dict-like node with 'left' and 'right' keys, or None.

    Returns:
        int: Number of nodes that have no children. A None tree has 0 leaves.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
