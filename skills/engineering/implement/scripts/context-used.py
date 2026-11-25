#!/usr/bin/env python3
"""Print the context this Claude Code session uses now, in tokens, or `unknown`.

Run it and use its one line. Output: one line, an integer or `unknown`; exit 0 either way.
It reads the session transcript named by CLAUDE_CODE_SESSION_ID under
$CLAUDE_CONFIG_DIR (else ~/.claude)/projects/*/<id>.jsonl (the newest, if several) and
sums the last main-session assistant row's input_tokens + cache_read_input_tokens +
cache_creation_input_tokens.
The transcript path and format are undocumented; any failure prints `unknown`.
"""
import json
import os
from pathlib import Path

USAGE_KEYS = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def context_used():
    session = os.environ["CLAUDE_CODE_SESSION_ID"]
    root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    # Glob, not the cwd: the session's project directory is named after the directory it
    # started in, and a round's commands run in a worktree elsewhere.
    # A resumed session may leave copies in several project directories: take the newest.
    path = max((root / "projects").glob(f"*/{session}.jsonl"), key=lambda p: p.stat().st_mtime)
    last = None
    with open(path, encoding="utf-8") as rows:
        for line in rows:
            row = json.loads(line)
            if row.get("type") != "assistant" or row.get("isSidechain"):
                continue
            usage = (row.get("message") or {}).get("usage") or {}
            total = sum(int(usage.get(key) or 0) for key in USAGE_KEYS)
            if total > 0:
                last = total
    return last


def main():
    try:
        used = context_used()
    except Exception:
        used = None
    print(used if used is not None else "unknown")


if __name__ == "__main__":
    main()
