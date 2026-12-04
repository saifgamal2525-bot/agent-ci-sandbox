def depth(node):
    """Return the depth (height) of the binary tree rooted at ``node``.

    The depth is defined as the number of nodes along the longest path
    from the root down to a leaf. A ``None`` node has a depth of 0.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the binary tree rooted at ``node``.

    A leaf is a node whose ``"left"`` and ``"right"`` are both ``None``.
    A ``None`` node contains no leaves.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
