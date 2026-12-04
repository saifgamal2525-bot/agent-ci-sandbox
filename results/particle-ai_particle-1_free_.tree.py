def depth(node):
    """Return the depth of the binary tree rooted at ``node``.

    Nodes are dictionaries with ``"left"`` and ``"right"`` keys pointing at
    child nodes (or ``None``).

    Args:
        node (dict | None): Root of the tree, or ``None`` for an empty tree.

    Returns:
        int: The number of levels in the tree; ``0`` for an empty tree.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the binary tree rooted at ``node``.

    A leaf is a node whose ``"left"`` and ``"right"`` children are both
    ``None``.

    Args:
        node (dict | None): Root of the tree, or ``None`` for an empty tree.

    Returns:
        int: The number of leaves; ``0`` for an empty tree.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
