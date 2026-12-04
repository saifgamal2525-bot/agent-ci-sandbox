## Antigravity SDK review

[demo_vuln.py:5](file:///home/runner/work/agent-ci-sandbox/agent-ci-sandbox/demo_vuln.py#L5) high - Hardcoded password assigned to `ADMIN_PASSWORD`
[demo_vuln.py:9](file:///home/runner/work/agent-ci-sandbox/agent-ci-sandbox/demo_vuln.py#L9) medium - SQLite database connection opened without resource cleanup or context management
[demo_vuln.py:11](file:///home/runner/work/agent-ci-sandbox/agent-ci-sandbox/demo_vuln.py#L11) critical - SQL injection vulnerability due to raw string concatenation of user input `name` into SQL query
