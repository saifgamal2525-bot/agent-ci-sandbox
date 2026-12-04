def depth(node):
    """Return the depth of the binary tree node.

    Args:
        node: A node in the binary tree, which may be None.

    Returns:
        int: The depth of the node (number of levels from root).
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))



def count_leaves(node):
    """Return the number of leaf nodes in the binary tree starting from node.

    Args:
        node: A node in the binary tree, which may be None.

    Returns:
        int: Number of leaf nodes under this node.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
