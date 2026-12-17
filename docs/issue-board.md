# issue-board

Writes one stdlib-only script into your project that prints the local `.scratch/` tracker's board: each feature's open tickets, what waits on what, and what is ready now. The script is fitted to your repo's own conventions (custom statuses included); once written, the board runs with no model in the loop.

## When to use it

- The project uses the local tracker (`docs/agents/issue-tracker.md` points at `.scratch/`) and you want a board.
- Answering one question means reading more than about 10 open tickets; `triage`, `to-tickets` and `wayfinder` suggest it then. Without a board they read the ticket files themselves.
- The board disagrees with the ticket files, e.g. after the repo's conventions changed.

## What you get

- `python3 scripts/issues.py` (or the project's own runner and language) lists open tickets, blockers and the ready-now list.
- `--check` prints each malformed ticket and exits non-zero, so it can sit in a pre-commit hook: a missing or unknown status, a missing `Blocked by`, a blocker naming no ticket, blockers forming a cycle, a bad `Not before` date, a cited `.scratch/` path that no longer exists.
- `--topic <topic>`, when the repo has topic folders, prints one topic's scope and its open tickets across every feature folder.
- `--state open|closed|all`, as in `gh issue list`, picks which tickets the board or `--topic` lists (default `open`), so a topic's past tickets are one command away.
- A `## Board` section in `docs/agents/issue-tracker.md` naming the command and what its output means.

## How it works

The skill reads the tracker doc, the triage labels and every ticket file, and works out the board by hand: the open tickets, what each waits on, what is ready now, and which tickets are malformed. It then writes the script for those conventions (`reference/issues.py` is a starting point for the defaults, not a spec), runs it, and compares its output with its own read; on a mismatch it fixes the script and compares again. An existing script that agrees with the read is left as it is. Malformed tickets are reported, not changed.

## Tickets it understands

Whatever the repo's tracker doc and tickets use. Where the repo states nothing: tickets are `.scratch/<folder>/issues/<NN>-<slug>.md` with a `**Blocked by:**` line (blockers in the same folder or `<folder>/NN` in another, a note in parentheses after one), an optional `**Not before:**` line (a date or an event) and a `**Status:**` line (the plain form is read too); a folder with a `map.md` is a wayfinder effort; a folder with a `topic.md` is a topic folder, and a ticket elsewhere joins it with a `**Topic:**` line; other folders use the triage labels plus `done`.
