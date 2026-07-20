#!/usr/bin/env python3
"""
Pre-tool hook: Secret File Guard
Blocks writes to .env files and credential-named files.

Both Claude Code and GitHub Copilot CLI call this script.
The caller is identified by the HOOK_CALLER environment variable:

  HOOK_CALLER unset / "claude"  →  exit 2 to block  (Claude Code protocol)
  HOOK_CALLER="copilot"         →  JSON {"permissionDecision": "deny"} + exit 0
                                   (Copilot CLI protocol)

Input (stdin): Claude / Copilot PascalCase payload
  {"tool_name": "Write", "tool_input": {"file_path": "..."}, ...}
"""
from __future__ import annotations

import json
import os
import sys

CALLER = os.environ.get("HOOK_CALLER", "claude")

# Exact filenames that must never be written
BLOCKED_NAMES: set[str] = {
    ".env",
    ".env.local",
    ".env.production",
    ".env.staging",
    ".env.test",
    ".env.development",
}

# If any of these appear in the filename, treat it as a credentials file
BLOCKED_SUBSTRINGS: list[str] = [
    "secret",
    "password",
    "credential",
    "private_key",
    "api_key",
]


def block(reason: str) -> None:
    """Deny the tool call using the appropriate protocol for the caller."""
    if CALLER == "copilot":
        print(json.dumps({
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }))
        sys.exit(0)
    else:
        # Claude Code: message to stdout, exit 2 signals the block
        print(reason)
        sys.exit(2)


def main() -> None:
    data = json.loads(sys.stdin.read())
    tool_name  = data.get("tool_name", "")
    tool_input = data.get("tool_input", {})

    if tool_name in ("Write", "Edit"):
        raw_path = tool_input.get("file_path", "")
        filename = raw_path.replace("\\", "/").split("/")[-1].lower()

        if filename in BLOCKED_NAMES:
            block(
                f"[guard_secrets] Writing to '{filename}' is not permitted. "
                "Secrets belong in .env (git-ignored) and must be set manually — "
                "never written by an AI agent. Read them via os.environ."
            )

        if any(sub in filename for sub in BLOCKED_SUBSTRINGS):
            block(
                f"[guard_secrets] '{filename}' looks like a credentials file. "
                "Do not write secrets to disk. Use os.environ to read them at runtime."
            )

    elif tool_name == "Bash":
        command = tool_input.get("command", "").lower()
        # Block shell redirects into .env
        if any(p in command for p in [">.env", "> .env", "tee .env", "tee .env "]):
            block(
                "[guard_secrets] Redirecting output into .env is not permitted. "
                "Set secrets in .env manually."
            )


if __name__ == "__main__":
    main()
