"""Antigravity SDK code review agent (adapted from Google's agy-cli-sdk-code-review codelab)."""

import asyncio
import os
import sys

from google.antigravity import Agent, LocalAgentConfig, types
from google.antigravity.hooks import hooks, policy

BASE = sys.argv[1] if len(sys.argv) > 1 else "main"
HEAD = sys.argv[2] if len(sys.argv) > 2 else "HEAD"

review_policies = [
    policy.deny_all(),
    policy.allow("view_file"),
    policy.allow("list_directory"),
    policy.allow("search_directory"),
    policy.allow("find_file"),
    policy.allow("run_command"),
    policy.allow("finish"),
]


@hooks.pre_tool_call_decide
async def enforce_safe_tools(data: types.ToolCall) -> types.HookResult:
    print(f"[audit] tool={data.name}", flush=True)
    if data.name == "run_command":
        cmd = str(data.args.get("CommandLine", ""))
        if not cmd.startswith("git "):
            return types.HookResult(
                allow=False, message=f"Only git commands are allowed. Blocked: {cmd}"
            )
    return types.HookResult(allow=True)


async def main() -> None:
    config = LocalAgentConfig(
        api_key=os.environ["GEMINI_API_KEY"],
        system_instructions=(
            "You are a code review agent. "
            "You review code diffs for vulnerabilities and quality issues. "
            "You can run git commands to inspect the diff. "
            "You NEVER modify files."
        ),
        policies=review_policies,
        hooks=[enforce_safe_tools],
    )
    prompt = (
        f"Run `git diff origin/{BASE}...{HEAD}` in the repository root to get the changes on this branch. "
        "Review ONLY the changed code for security vulnerabilities and code quality issues. "
        "Report at most 5 findings, one per line, formatted as: file:line severity - issue."
    )
    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        text = await response.text()
    print(text, flush=True)
    with open("code_review.md", "w") as handle:
        handle.write("## Antigravity SDK review\n\n" + text + "\n")


asyncio.run(main())
