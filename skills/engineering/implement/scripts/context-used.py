#!/usr/bin/env python3
"""Print the context this Claude Code session uses now, in tokens, or `unknown`.

  context-used.py                    the main session's context
  context-used.py --marker <text>    a subagent's own context; <text> is a marker its brief holds

Run it and use its one line. Output: one line, an integer or `unknown`; exit 0 either way.
It reads the session transcript named by CLAUDE_CODE_SESSION_ID under
$CLAUDE_CONFIG_DIR (else ~/.claude)/projects/*/<id>.jsonl (the newest, if several) and
sums the last main-session assistant row's input_tokens + cache_read_input_tokens +
cache_creation_input_tokens. With --marker it reads instead the one subagent transcript
under projects/*/<id>/subagents/ that holds the marker as a whole token (its brief is the first row,
written when the subagent starts; a Bash call is written only after it runs).
The transcript path and format are undocumented; any failure prints `unknown`.
"""
import json
import os
import re
import sys
from pathlib import Path

USAGE_KEYS = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def context_used(marker=None):
    session = os.environ["CLAUDE_CODE_SESSION_ID"]
    root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    if marker is None:
        return last_context(main_transcript(root, session), skip_sidechain=True)
    path = subagent_transcript(root, session, marker)
    # Every row of a subagent transcript is a sidechain row.
    return last_context(path, skip_sidechain=False) if path else None


def main_transcript(root, session):
    # Glob, not the cwd: the session's project directory is named after the directory it
    # started in, and a round's commands run in a worktree elsewhere.
    # A resumed session may leave copies in several project directories: take the newest.
    return max((root / "projects").glob(f"*/{session}.jsonl"), key=lambda p: p.stat().st_mtime)


def subagent_transcript(root, session, marker):
    """The one subagent transcript holding the marker as a whole token, else None."""
    token = re.compile(r"(?<![\w-])" + re.escape(marker) + r"(?![\w-])")
    hits = [p for p in (root / "projects").glob(f"*/{session}/subagents/*.jsonl")
            if token.search(p.read_text(encoding="utf-8"))]
    return hits[0] if len(hits) == 1 else None


def last_context(path, skip_sidechain):
    last = None
    with open(path, encoding="utf-8") as rows:
        for line in rows:
            row = json.loads(line)
            if row.get("type") != "assistant" or (skip_sidechain and row.get("isSidechain")):
                continue
            usage = (row.get("message") or {}).get("usage") or {}
            total = sum(int(usage.get(key) or 0) for key in USAGE_KEYS)
            if total > 0:
                last = total
    return last


def main():
    args = sys.argv[1:]
    try:
        marker = None
        if args:
            if len(args) != 2 or args[0] != "--marker" or not args[1]:
                raise ValueError("usage: context-used.py [--marker <text>]")
            marker = args[1]
        used = context_used(marker)
    except Exception:
        used = None
    print(used if used is not None else "unknown")


if __name__ == "__main__":
    main()
