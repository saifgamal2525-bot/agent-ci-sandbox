def depth(node):
    """Return the depth of the binary tree rooted at ``node``.

    The depth is the maximum number of edges on a path from ``node`` to a
    leaf. An empty tree (``None``) has a depth of 0.

    Args:
        node: A dictionary representing a tree node, with optional
            ``"left"`` and ``"right"`` child entries (each a node or None).

    Returns:
        int: The depth of the tree rooted at ``node``.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Count the number of leaves in the binary tree rooted at ``node``.

    A leaf is a node whose ``"left"`` and ``"right"`` entries are both
    ``None`` (or missing). An empty tree (``None``) has 0 leaves.

    Args:
        node: A dictionary representing a tree node, with optional
            ``"left"`` and ``"right"`` child entries (each a node or None).

    Returns:
        int: The number of leaves in the tree rooted at ``node``.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
