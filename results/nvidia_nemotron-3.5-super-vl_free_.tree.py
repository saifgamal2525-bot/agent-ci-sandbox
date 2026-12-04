def depth(node):
    """Return the depth (number of nodes along the longest path from root to leaf).

    Args:
        node (dict | None): The current tree node, with optional 'left' and 'right'
            child nodes, or None for an empty subtree.

    Returns:
        int: The depth of the tree rooted at node. Returns 0 for an empty tree.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the tree.

    A leaf node is a node with no left or right children.

    Args:
        node (dict | None): The current tree node, with optional 'left' and 'right'
            child nodes, or None for an empty subtree.

    Returns:
        int: The count of leaf nodes in the tree rooted at node. Returns 0 for
        an empty tree.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
