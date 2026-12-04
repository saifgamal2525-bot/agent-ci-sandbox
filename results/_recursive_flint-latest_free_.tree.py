def depth(node):
    """Return the depth of the binary tree rooted at ``node``.

    The depth of a tree is defined as the number of edges on the longest
    root-to-leaf path; an empty tree (``None``) has a depth of 0, a single
    node (with both children ``None``) has a depth of 1, and each level of
    nesting adds one to the depth.

    :param node: A dictionary with optional ``"left"`` and ``"right"``
        keys, or ``None``.
    :return: The depth of the tree, i.e. ``1 + max(depth(left),
        depth(right))`` when the node is not ``None``.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Count the number of leaves in the binary tree rooted at ``node``.

    A leaf is a node that has no children (both its ``"left"`` and
    ``"right"`` entries are ``None``). An empty tree (``None``) contains
    zero leaves.

    :param node: A dictionary with optional ``"left"`` and ``"right"``
        keys, or ``None``.
    :return: The number of leaf nodes in the tree.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
