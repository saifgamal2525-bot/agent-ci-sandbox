Submission recorded (verified): Added docstrings to both functions in tree.py:
- `depth(node)`: documents that it returns the depth of the tree rooted at node, with Args (node: dict with "left"/"right" keys or None) and Returns (int depth, 0 for empty tree).
- `count_leaves(node)`: documents that it returns the count of leaf nodes, with Args and Returns sections.

Verified by running the functions against test trees (depth=2, count_leaves=2 for a 3-node tree; depth=0/1 and count_leaves=0/1 for edge cases) and confirming both `__doc__` attributes are not None.
