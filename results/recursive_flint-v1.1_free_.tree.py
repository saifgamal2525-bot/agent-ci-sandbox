def depth(node):
    """Return the depth of the binary tree rooted at ``node``.

    A ``None`` node has depth 0. Each node with children has a depth of
    one greater than the maximum depth of its children, so an empty
    tree has depth 0 and a single leaf has depth 1.
    """
    if node is None:
        return 0
    return 1 + max(depth(node["left"]), depth(node["right"]))


def count_leaves(node):
    """Return the number of leaves in the binary tree rooted at ``node``.

    A leaf is a node whose ``left`` and ``right`` are both ``None``.
    A ``None`` node has no leaves.
    """
    if node is None:
        return 0
    if node["left"] is None and node["right"] is None:
        return 1
    return count_leaves(node["left"]) + count_leaves(node["right"])
