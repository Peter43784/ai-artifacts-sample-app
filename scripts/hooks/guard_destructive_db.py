#!/usr/bin/env python3
"""
Pre-tool hook: Destructive Database Guard
Blocks DROP TABLE, TRUNCATE, and DELETE without a WHERE clause.

Both Claude Code and GitHub Copilot CLI call this script.
The caller is identified by the HOOK_CALLER environment variable:

  HOOK_CALLER unset / "claude"  →  exit 2 to block  (Claude Code protocol)
  HOOK_CALLER="copilot"         →  JSON {"permissionDecision": "deny"} + exit 0
                                   (Copilot CLI protocol)

Input (stdin): Claude / Copilot PascalCase payload
  {"tool_name": "Bash", "tool_input": {"command": "..."}, ...}
"""
from __future__ import annotations

import json
import os
import re
import sys

CALLER = os.environ.get("HOOK_CALLER", "claude")

DROP_TABLE = re.compile(r"\bDROP\s+TABLE\b", re.IGNORECASE)
TRUNCATE   = re.compile(r"\bTRUNCATE\b", re.IGNORECASE)

# DELETE FROM <table> with no WHERE clause before a semicolon or end of string
DELETE_NO_WHERE = re.compile(
    r"\bDELETE\s+FROM\s+\w+\s*(?:;|$)",
    re.IGNORECASE | re.MULTILINE,
)


def block(reason: str) -> None:
    """Deny the tool call using the appropriate protocol for the caller."""
    if CALLER == "copilot":
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }))
        sys.exit(0)
    else:
        print(reason)
        sys.exit(2)


def main() -> None:
    data = json.loads(sys.stdin.read())

    if data.get("tool_name") != "Bash":
        sys.exit(0)

    command = data.get("tool_input", {}).get("command", "")

    if DROP_TABLE.search(command):
        block(
            "[guard_db] DROP TABLE is not permitted via automated commands. "
            "Schema changes must go through Alembic migrations — "
            "create a migration file and run 'flask db upgrade'."
        )

    if TRUNCATE.search(command):
        block(
            "[guard_db] TRUNCATE is not permitted. "
            "Use DELETE with a WHERE clause to remove specific records."
        )

    if DELETE_NO_WHERE.search(command):
        block(
            "[guard_db] DELETE without a WHERE clause would remove every row in the table. "
            "Add a WHERE clause to limit scope, or describe which records should be "
            "deleted so this can be confirmed explicitly."
        )


if __name__ == "__main__":
    main()
