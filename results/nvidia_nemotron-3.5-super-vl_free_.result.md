Submission recorded (verified): Added docstrings to both functions in tree.py:
1. `depth(node)` — documents that it returns the tree depth (nodes along longest root-to-leaf path), with Args/Returns sections covering the node dict structure and empty-tree case.
2. `count_leaves(node)` — documents that it returns the count of leaf nodes (nodes with no children), with Args/Returns sections.

Verification: ran the functions against a sample tree and empty tree — depth returns 2/0 and count_leaves returns 2/0 as expected, and both `__doc__` attributes are populated.
