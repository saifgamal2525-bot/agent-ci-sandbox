def depth(node):
    """Return the maximum depth of a binary tree.

    Args:
        node: A dictionary representing a tree node with 'left' and 'right' keys,
              or None for an empty tree.

    Returns:
        int: The number of levels in the tree, with 0 for None/empty node.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Count the number of leaf nodes in a binary tree.

    Args:
        node: A dictionary representing a tree node with 'left' and 'right' keys,
              or None for an empty tree.

    Returns:
        int: The number of leaf nodes (nodes with no children) in the tree,
             0 for None/empty node.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
