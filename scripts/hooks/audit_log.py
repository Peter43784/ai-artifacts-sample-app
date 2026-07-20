#!/usr/bin/env python3
"""
Post-tool hook: Audit Logger
Appends a timestamped entry for every tool call to logs/audit.log.

Both Claude Code and GitHub Copilot CLI write to the same log file.
The source is identified by the HOOK_CALLER environment variable:

  HOOK_CALLER unset / "claude"  →  source label [CLAUDE ]
  HOOK_CALLER="copilot"         →  source label [COPILOT]

Demo tip: run  tail -f logs/audit.log  in a split terminal before the session
starts. Every tool call from either agent will appear in real time.

Input (stdin): Claude / Copilot PascalCase payload
  {"tool_name": "...", "tool_input": {...}, ...}
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path

CALLER   = os.environ.get("HOOK_CALLER", "claude")
LOG_PATH = Path("logs/audit.log")


def summarise(tool_name: str, tool_input: object) -> str:
    """Return a one-line summary of what the tool is about to do."""
    if not isinstance(tool_input, dict):
        return str(tool_input)[:100]
    if tool_name == "Bash":
        return tool_input.get("command", "")[:100]
    if tool_name in ("Write", "Edit", "Read"):
        return tool_input.get("file_path", "")
    if tool_name == "Grep":
        pattern = tool_input.get("pattern", "")
        path    = tool_input.get("path", "")
        return f"{pattern!r} in {path}" if path else repr(pattern)
    return json.dumps(tool_input, separators=(",", ":"))[:100]


def main() -> None:
    data       = json.loads(sys.stdin.read())
    tool_name  = data.get("tool_name", "unknown")
    tool_input = data.get("tool_input", {})

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    source    = CALLER.upper().ljust(7)
    summary   = summarise(tool_name, tool_input)
    log_line  = f"[{timestamp}] [{source}] {tool_name:<15}  {summary}\n"

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(log_line)

    # Never block on a post-tool hook
    sys.exit(0)


if __name__ == "__main__":
    main()
