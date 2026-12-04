def depth(node):
    """Return the depth of the tree rooted at node.

    Args:
        node: A tree node represented as a dict with "left" and "right"
              keys, or None for an empty tree.

    Returns:
        int: The depth of the tree (number of nodes on the longest path
             from the root to a leaf). Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the tree rooted at node.

    Args:
        node: A tree node represented as a dict with "left" and "right"
              keys, or None for an empty tree.

    Returns:
        int: The count of leaf nodes (nodes with no children).
             Returns 0 for an empty tree and 1 for a single leaf node.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
