# implement

Builds a spec that `/to-tickets` has split into tickets, one **round** per session, until every ticket is closed. This is not upstream's `implement`, which builds one ticket in the current context; it replaces both upstream `implement` and `implement-spec`.

## When to use it

You have a spec and its tickets (one file per ticket, with blocking edges) and the work is too big for one session. Without a spec, build with `/tdd` and close with `/code-review`.

## How a run goes

Every run is the same command; the tickets hold all state.

1. **Read** the spec, every open ticket, the tracker's doc (how to list the frontier, how to close a ticket) and what the repo says about worktrees, tests and merging. Repo conventions win over the skill.
2. **Resume or start.** If a session branch `run-spec/<feature>` exists, a past round stopped before landing: finish it first. There is no up-front plan of all rounds: `/to-tickets` already previewed the stops and the parallel groups when you approved the tickets.
3. **Pick the round** from the frontier (the open tickets whose blockers are all closed), by how its tickets relate. Tickets that touch the same modules or block one another are **chained**: one context builds them in order, so what one read is a source for the next. This session builds the chain that unblocks most; every other chain goes whole to one subagent. A ticket related to no other is **dispatched** to its own subagent, running at the same time. A ticket marked for a human stops the round before it.
4. **Build.** Every ticket is built with `/tdd`; subagents each work in their own worktree. Between two tickets of a chain, this session or the chain's subagent measures its own context and takes the next ticket only if it and the review still fit. Each ticket's decisions and the work it leaves to a later one are recorded by `/wrapping-up` (deferrals as unchecked criteria in the ticket that carries them), so they survive `/clear`.
5. **Review and land.** `/code-review` on the session branch, rebase onto main, full test suite, land by the repo's merge rule, remove the round's worktrees and branches.
6. **Hand back** by `/wrapping-up`: what changed for each closed ticket, anything waiting on you, and the next command: `/clear`, then `/implement <the same argument>`.

## Why rounds

A round is sized to the smart zone, where the model still reasons sharply: the limit a repo states in its `AGENTS.md` (e.g. `Smart zone: 200k`), else 150k tokens, a heuristic rather than a measurement. At each phase boundary `/implement` (or a subagent building a chain) measures the context it has used from its transcript (Claude Code only; elsewhere it estimates) and takes another ticket only if that ticket and the review still fit. Ending the session between rounds, with state in the tickets, avoids continuing from a compaction summary.

## Argument

The spec: its feature folder, spec path or tracker reference.
