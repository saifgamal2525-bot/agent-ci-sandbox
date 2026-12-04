Submission recorded (verified): Added docstrings to every function in /home/runner/work/agent-ci-sandbox/agent-ci-sandbox/tree.py.

Changes made:
- `depth(node)`: added a docstring describing the return value (maximum depth = number of nodes on the longest root-to-leaf path; None tree has depth 0), and documented the `node` argument.
- `count_leaves(node)`: added a docstring describing the return value (number of leaf nodes; None tree has 0 leaves), and documented the `node` argument.

Verification: read the final file to confirm both functions have proper docstrings, and ran a sanity script exercising both functions on single-node, None, and multi-node trees — all assertions passed, confirming behavior is unchanged.
