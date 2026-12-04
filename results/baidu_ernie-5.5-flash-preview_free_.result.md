Submission recorded (verified): Added docstrings to every function in /home/runner/work/agent-ci-sandbox/agent-ci-sandbox/tree.py. The file contained two functions, `depth` and `count_leaves`, both of which now have triple-quoted docstrings matching the style used elsewhere in the codebase (review_agent.py).

Verification performed by execution:
- AST inspection confirmed the module defines exactly ['depth', 'count_leaves'] and that `missing docstrings: []` (all functions have docstrings).
- Ran the functions to confirm behavior is unchanged: depth=3, leaves=2 for a sample tree, and 0/0 for None inputs.
- Re-read the final file to confirm contents are complete and correct.
