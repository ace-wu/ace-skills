# implement

Builds a spec that `/to-tickets` has split into tickets, one **round** per session, until every ticket is closed. This is not upstream's `implement`, which builds one ticket in the current context; it replaces both upstream `implement` and `implement-spec`.

## When to use it

You have a spec and its tickets (one file per ticket, with blocking edges) and the work is too big for one session. Without a spec, build with `/tdd` and close with `/code-review`.

## How a run goes

Every run is the same command; the tickets hold all state.

1. **Read** the spec, every open ticket, the tracker's doc (how to list the frontier, how to close a ticket) and what the repo says about worktrees, tests and merging. Repo conventions win over the skill.
2. **Resume or start.** If a session branch `run-spec/<feature>` exists, a past round stopped before landing: finish it first.
3. **First run only: the round plan.** It drafts every round as a table (tickets, inline or parallel, size, why the round ends there), asks you to confirm it, and records the confirmation in the spec's comments. Rounds are re-picked from the frontier each run, so later rounds may shift.
4. **Pick the round** from the frontier (the open tickets whose blockers are all closed): the ticket that unblocks most others inline, independent tickets in parallel subagents. A ticket marked for a human stops the round before it.
5. **Build.** Inline tickets are built with `/tdd`; parallel tickets go to implementer subagents, each in its own worktree. Each ticket's decisions and the work it leaves to a later one are recorded by `/wrapping-up` (deferrals as unchecked criteria in the ticket that carries them), so they survive `/clear`.
6. **Review and land.** `/code-review` on the session branch, rebase onto main, full test suite, land by the repo's merge rule, remove the round's worktrees and branches.
7. **Hand back** by `/wrapping-up`: what changed for each closed ticket, anything waiting on you, and the next command: `/clear`, then `/implement <the same argument>`.

## Why rounds

A round is sized to the smart zone, where the model still reasons sharply: the limit a repo states in its `AGENTS.md` (e.g. `Smart zone: 200k`), else 150k tokens, a heuristic rather than a measurement. At each phase boundary `/implement` measures the context it has used from the session transcript (Claude Code only; elsewhere it estimates) and takes another ticket only if that ticket and the review still fit. Ending the session between rounds, with state in the tickets, avoids continuing from a compaction summary.

## Argument

The spec: its feature folder, spec path or tracker reference.
