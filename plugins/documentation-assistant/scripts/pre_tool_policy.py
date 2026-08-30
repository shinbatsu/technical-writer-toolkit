#!/usr/bin/env python3
"""Block destructive commands and likely external documentation writes."""

import json
import re
import sys


DESTRUCTIVE_COMMAND = re.compile(
    r"(?:\bgit\s+(?:push|reset\s+--hard|clean\b)|"
    r"\brm\s+-[A-Za-z]*r[A-Za-z]*f|"
    r"\bRemove-Item\b[^\r\n]*\b-Recurse\b|"
    r"\bdel\b[^\r\n]*/[sS])",
    re.IGNORECASE,
)
EXTERNAL_WRITE = re.compile(
    r"(?:create|update|write|edit|delete|remove|publish|upload|move|archive|"
    r"share|permission|comment)",
    re.IGNORECASE,
)
PROTECTED_POLICY_PATH = re.compile(
    r"(?:^|[\\/\s])(?:AGENTS\.md|CLAUDE\.md|DOCUMENTATION_ASSISTANT\.md|"
    r"\.claude[\\/]rules[\\/])",
    re.IGNORECASE,
)


def deny(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )


def remind(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "additionalContext": reason,
                }
            }
        )
    )


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return

    tool_name = str(event.get("tool_name", ""))
    tool_input = event.get("tool_input") or {}
    command = str(tool_input.get("command", "")) if isinstance(tool_input, dict) else ""

    if tool_name == "Bash" and DESTRUCTIVE_COMMAND.search(command):
        deny("Destructive command blocked by Documentation Assistant policy.")
        return

    if tool_name.startswith("mcp__") and EXTERNAL_WRITE.search(tool_name):
        remind(
            "This is a potential external write. Proceed only after the exact "
            "proposal was shown and the user explicitly confirmed it."
        )

    if tool_name == "apply_patch" and PROTECTED_POLICY_PATH.search(command):
        deny("Changes to documentation policy require a dedicated maintenance task.")


if __name__ == "__main__":
    main()
