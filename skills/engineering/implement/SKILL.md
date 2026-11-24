---
name: implement
description: "Work a ticketed spec one round per session: pick the round from the frontier, build it inline or with parallel subagents, land it on main, then hand back /clear and the next command."
disable-model-invocation: true
argument-hint: "The spec: its feature folder, spec path or tracker reference"
---

Build a spec that `/to-tickets` has split into tickets, one **round** per session. A round is the work this session takes from the **frontier** (the open tickets whose blockers are all closed), sized to the **smart zone**: the first ~150k tokens of a context window, where the model still reasons sharply. Between rounds the user runs `/clear`, so each round starts from the tickets, not from a summary of the last one. Every run is the same command; the tickets hold all state.

A ticket is sized to fit one fresh context window, so one ticket per round is the baseline. A round grows past one ticket only at a **phase boundary** (step 5), or wide by running independent tickets in parallel subagents.

Repo conventions win over this skill: how the tracker lists the frontier and closes a ticket, how a worktree is set up, which tests and checks gate a ticket, how branches merge. Find them before acting (step 1).

## 1. Read

- The spec and every open ticket of it. A ticket in another feature that blocks one of these counts as a blocker.
- The issue tracker's doc (`docs/agents/issue-tracker.md` when the repo has one) and its triage labels: how to list the frontier, the label that marks a ticket for a human, how a ticket is closed, where comments go.
- What the repo's `AGENTS.md` / `CLAUDE.md` point to about worktrees, tests, commit hooks and merging.

Done when you can name the frontier, the command or rule that produced it, and the repo's worktree setup and merge rule (or that the repo states none).

## 2. Resume or start

Look for a **session branch** `run-spec/<feature>` and its worktree (`git worktree list`).

- Found: a past round stopped before landing. Read the `## Comments` of its tickets for progress, finish that work first, then go on with step 4.
- Not found, and no comment in the spec says a round plan was confirmed: this is the first run; do step 3.
- Otherwise go to step 4.

## 3. First run: the round plan

Draft every round up to the spec's end from the task graph, as a table: round, tickets, mode (inline / parallel), size (S ≈ 30k tokens, M ≈ 60k, L ≈ 100k; judged from the acceptance criteria and the modules each ticket touches), and why the round ends where it does. Mark the **stops**: a ticket for a human, a ticket whose criteria name a full or slow test run, the spec's final integrate or release ticket.

Show the table, ask the user to confirm or change it, then append a dated line to the spec's `## Comments`: the plan was confirmed, and rounds are re-picked from the frontier each run. The table is not stored: the frontier is recomputed every run, so later rounds may shift.

## 4. Pick this round and set up

From the current frontier:

- A ticket marked for a human: stop the round before it. Tell the user what they must do and end with step 7.
- Inline: the first ticket, preferring the one that unblocks the most others (a prefactor first).
- Parallel: other frontier tickets independent of it (no shared blocker chain, little file overlap) go to implementer subagents, so the round widens without filling this window.

Say in one line what this round takes and why, then create the session branch from main's tip and its worktree, placed and set up as the repo's docs say (no docs: a sibling directory of the main checkout and plain `git worktree add`). Run every command of the round there.

## 5. Build

**Inline ticket**: state its title, build it with the Skill tool `tdd`, run the checks the ticket and the repo require, close it the way the tracker says, and commit to the session branch.

**Deferred work**: every change this round leaves to a later ticket ("43 can drop it", "17 reviews it") becomes an unchecked criterion in that ticket, or a new ticket, in the same commit, written the way the tracker's doc says. A promise written only in a `## Comments` entry or a reply is lost after `/clear`.

**Parallel tickets**: each implementer subagent runs in the background in its own worktree branched from the session branch, set up the same way. Brief it by **context pointers** (spec, ticket, repo docs, commits), not retyped content. It builds with `tdd`, closes its ticket, commits, and rebases onto the session branch tip before reporting. Land each finished branch on the session branch by the repo's merge rule as it reports.

**Phase boundary**: after each inline ticket, take the next frontier ticket inline only when both hold:

- it touches the modules this round just read or changed, so this context is a primary source for it;
- this round's tickets so far plus the next one, by the sizes above, stay inside the smart zone.

Otherwise the round is done. A ticket that cannot finish this round: write its progress under its `## Comments`, commit to the session branch, skip step 6's landing, and end with step 7; the next run resumes it.

## 6. Review and land

1. Call the Skill tool with `code-review` on the session branch against its base. Fix what it raises, commit.
2. Rebase the session branch onto main's current tip; run the full test suite there.
3. Land it on main by the repo's merge rule (default: fast-forward only). A rebase conflict or a red suite: stop and report it to the user; leave the branch as it is.
4. Remove every worktree and branch this round created.
5. Run the repo's after-landing steps in the main checkout (its docs name them, e.g. regenerating git-ignored assets a worktree only copied), and keep what they print for the parent.

Done when main holds every commit of the round, each ticket it finished is closed, no worktree or branch of the round is left, and the after-landing steps have run.

## 7. Hand back

Report in the user's language (as every progress line of the round), so the user can follow and decide every item without opening a file:

- **Each ticket closed**: what the user (or the end user) sees change, before → after, in the repo's own presentation forms (a table, a diagram) when it names them; the decisions the ticket made that the spec did not settle, each with why.
- **Each item for the user** (a decision, a conflict, an unresolved review finding, something to listen to or check): a context block as the user's instructions define it, the facts and what is at stake first, then options with a recommendation; the ticket and criterion where it is written down (Deferred work, step 5).
- **Anything left open** and why, and the new frontier.

Length follows the content; terms keep the repo's glossary names. Then end with the next step:

- Work remains: tell the user to run `/clear`, then `/implement <the same argument>`.
- A ticket waits for the user: what they must do first, then the same two commands.
- Every ticket of the spec is closed: say the spec is done and name its follow-up (a release, a PR, closing the spec) as the tracker or repo docs describe it.
