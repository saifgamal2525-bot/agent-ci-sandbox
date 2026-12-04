def depth(node):
    """Return the maximum depth of the binary tree rooted at ``node``.

    The depth of an empty tree (``None``) is 0; otherwise it is one plus
    the greater depth of the left and right subtrees.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaf nodes in the binary tree rooted at ``node``.

    A leaf is a node with no left or right child. An empty tree (``None``)
    has zero leaves.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
