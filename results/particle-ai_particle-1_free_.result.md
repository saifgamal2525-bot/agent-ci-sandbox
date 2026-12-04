Submission recorded (verified): Added docstrings to every function in /home/runner/work/agent-ci-sandbox/agent-ci-sandbox/tree.py.

tree.py contains exactly two functions:
- `depth(node)` — docstring documents that it returns the number of nodes on the longest root-to-leaf path, with 0 for an empty tree, plus Args/Returns sections.
- `count_leaves(node)` — docstring documents that it counts nodes with no children, with 0 for an empty tree, plus Args/Returns sections.

Verification (by execution):
1. `cat tree.py` shows both docstrings inserted as the first statement of each function; diff is purely additive (24 insertions, 0 deletions), so behavior is unchanged.
2. An AST-based check confirmed the module defines functions ['depth', 'count_leaves'] and that `missing docstrings: []` (empty).
3. Imported the module and called the functions: depth(2-node tree)=2, count_leaves=1, depth(None)=0, count_leaves(None)=0 — all correct, "OK" printed. No tests exist in the repo to run.
