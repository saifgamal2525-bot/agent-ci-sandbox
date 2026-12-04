def depth(node):
    """Return the depth (height) of the binary tree rooted at node.

    The depth is the number of nodes on the longest path from the root down
    to a leaf. An empty tree (node is None) has depth 0.

    Args:
        node: The root of a binary tree represented as nested dictionaries
            with "left" and "right" keys, or None for an empty tree.

    Returns:
        The depth of the tree as an integer.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the binary tree rooted at node.

    A leaf is a node with no children (both "left" and "right" are None).
    An empty tree (node is None) has 0 leaves.

    Args:
        node: The root of a binary tree represented as nested dictionaries
            with "left" and "right" keys, or None for an empty tree.

    Returns:
        The number of leaves in the tree as an integer.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
