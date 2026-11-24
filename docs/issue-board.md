# issue-board

Generates one stdlib-only script into your project that prints the local `.scratch/` tracker's board: each feature's open tickets, what waits on what, and what is ready now. After generation the board runs with no model in the loop.

## When to use it

- The project uses the local tracker (`docs/agents/issue-tracker.md` points at `.scratch/`) and has no board script.
- The script's stamp is older than the skill or the installed ace-skills, or the script rejects tickets that follow the conventions.

## What you get

- `python3 scripts/issues.py` (or the project's own runner) lists open tickets, blockers and the ready-now list; `--all` also lists fully closed folders.
- `--check` prints nothing unless a ticket is malformed, so it can sit in a pre-commit hook.
- A `## Board` section in `docs/agents/issue-tracker.md` documenting the command.

## How it works

The skill confirms the tracker, finds an existing script by its stamp line, checks that the tracker conventions it assumes still hold against ace skills' `setup-ace-skills` and `to-tickets`, and generates the script from `reference/issues.py` (a port to another language must pass `selftest.sh` byte for byte against `fixtures/`). It then runs the board and `--check` on the project and reports malformed tickets without changing them. The script is a generated artifact: regenerate it, never patch it.

## Tickets it understands

Tickets are `.scratch/<folder>/issues/<NN>-<slug>.md` with a `Status:` line and a `Blocked by:` line, plain or bold. A folder with a `map.md` is a wayfinder effort; other folders use the triage labels plus `done`.
