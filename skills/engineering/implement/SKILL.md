---
name: implement
description: "Work a ticketed spec one round per session: pick the round from the frontier, build related tickets as a chain and send unrelated ones to subagents, land it on main, then hand back /clear and the next command."
disable-model-invocation: true
argument-hint: "The spec: its feature folder, spec path or tracker reference"
---

Build a spec that `/to-tickets` has split into tickets, one **round** per session. A round is the work this session takes from the **frontier** (the open tickets whose blockers are all closed), sized to the **smart zone**: the first part of a context window, where the model still reasons sharply.

<!-- shared: smart-zone-limit -->
The smart zone's limit is the value the repo's docs state (a line in `AGENTS.md`, e.g. `Smart zone: 200k`), else 150k tokens: a heuristic, not a measurement.
<!-- /shared -->

Between rounds the user runs `/clear`, so each round starts from the tickets, not from a summary of the last one. Every run is the same command; the tickets hold all state.

A ticket is sized to fit one fresh context window, so one ticket per round is the baseline. A round grows past one ticket only at a **phase boundary** (step 4), or wide by giving the frontier's other chains and unrelated tickets to subagents running at once (step 3).

Repo conventions win over this skill: how the tracker lists the frontier and closes a ticket, how a worktree is set up, which tests and checks gate a ticket, how branches merge. Find them before acting (step 1).

<!-- shared: tracker-fallback -->
The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-ace-skills`.
<!-- /shared -->

## 1. Read

- The spec and every open ticket of it. A ticket in another feature that blocks one of these counts as a blocker.
- The issue tracker's doc (`docs/agents/issue-tracker.md` when the repo has one) and its triage labels: how to list the frontier, the label that marks a ticket for a human, how a ticket is closed, where comments go.
- What the repo's `AGENTS.md` / `CLAUDE.md` point to about worktrees, tests, commit hooks and merging.

Done when you can name the frontier, the command or rule that produced it, and the repo's worktree setup and merge rule (or that the repo states none).

## 2. Resume or start

Look for a **session branch** `run-spec/<feature>` and its worktree (`git worktree list`).

- Found: a past round stopped before landing. Read the `## Comments` of its tickets for progress, finish that work first, then go on with step 3.
- Not found: this run starts a new round; go to step 3.

## 3. Pick this round and set up

A ticket marked for a human stops the round before it: end with step 6, whose hand-back gives that ticket's brief (below).

Group the other frontier tickets by how they relate:

- **Chained**: tickets that touch the same modules, or that block one another (a ticket the frontier gains when another closes belongs to that one's chain). One context builds them one after another, so what one read or built is a primary source for the next. Order a chain prefactor first, then by how many tickets each unblocks.
- **Unrelated**: a ticket related to no other.

A ticket that tickets of two chains both block joins those chains into one.

Then share them out:

- **Chained inline**: this session builds the chain, or else the unrelated ticket, holding the ticket that unblocks the most others.
- **Chained subagent**: every other chain goes whole to one implementer subagent, which builds it in order (step 4).
- **Dispatched**: each other unrelated ticket goes to its own implementer subagent, all running at once beside the inline work.

A **ticket brief** shows a ticket by its content, since the user does not read the ticket files and its number alone tells them nothing:

- its goal in plain words: what the user, or the product's user, will see change;
- its acceptance criteria;
- what blocks it and what it blocks, each named by its goal beside its number;
- what is decided (by the spec or the user) and what is not;
- what this round asks the user, in `writing-for-users`' full form.

Tell the user what this round takes, in which mode, and why: one line per ticket giving its goal in plain words beside its number. When the round must ask the user something before building (a question a ticket leaves open), show that ticket's brief instead, ending with the question. Then create the session branch from main's tip and its worktree, placed and set up as the repo's docs say (no docs: a sibling directory of the main checkout and plain `git worktree add`). Run every command of the round there.

## 4. Build

**Inline ticket** (chained inline): state its title, build it with the Skill tool `tdd`, run the checks the ticket and the repo require, close it the way the tracker says, and commit to the session branch.

**Record**: before the first ticket's commit, call the Skill tool with `wrapping-up`; each ticket's commit carries what its Record step writes for that ticket, deferrals into the tickets that carry them included.

**Subagent tickets** (chained subagent or dispatched): each implementer subagent runs in the background in its own worktree branched from the session branch, set up the same way. Brief it by **context pointers** (spec, its tickets in chain order, repo docs, commits, and this file's path for the phase boundary below), not retyped content, and end the brief with a line `Context marker: <a random string unique to this subagent>`. It builds each ticket with `tdd`, closes it, records it by `wrapping-up`'s Record step, commits, and rebases onto the session branch tip before reporting. It always finishes the ticket in hand, whatever the size its context reaches. Between tickets it applies the phase boundary below, measuring with `--marker <its marker>`. It reports which tickets it closed; the rest stay on the frontier. Land each finished branch on the session branch by the repo's merge rule as it reports.

**Mode line**: whoever builds a ticket writes one line under its `## Comments` naming its mode: chained inline, chained subagent, or dispatched.

**Phase boundary**: after each ticket of a chain, stop before a next ticket marked for a human, or after a failing test; otherwise take the chain's next ticket (blockers all closed) only when the context used so far plus 55k for the next ticket and 20k for review and landing stays inside the smart zone's limit.

Measure the context used with `python3 <this skill's directory>/scripts/context-used.py` (a subagent adds `--marker <its marker>`); it prints the tokens in use, or `unknown`. On `unknown` or a failed call, estimate the context used instead and apply the same sum: in this session 35k for the start, 60k for setup, and 55k per inline ticket this round has built; a subagent stops after one ticket. Run the script and use its one line; don't read or debug it. The figures are medians of past rounds rounded to 5k (2026-11); recheck them when the model changes.

Otherwise the chain stops here and the round is done. An inline ticket that cannot finish this round: write its progress under its `## Comments`, commit to the session branch, skip step 5's landing, and end with step 6; the next run resumes it.

## 5. Review and land

1. Call the Skill tool with `code-review` on the session branch against its base. Fix what it raises, the refactors it finds included (this is the step `tdd` sends them to), commit.
2. Rebase the session branch onto main's current tip; run the full test suite there.
3. Land it on main by the repo's merge rule (default: fast-forward only). A rebase conflict or a red suite: stop and report it to the user; leave the branch as it is.
4. Remove every worktree and branch this round created.
5. Run the repo's after-landing steps in the main checkout (its docs name them, e.g. regenerating git-ignored assets a worktree only copied), and keep what they print for the parent.

Done when main holds every commit of the round, each ticket it finished is closed, no worktree or branch of the round is left, and the after-landing steps have run.

## 6. Hand back

Hand back by `wrapping-up`'s Hand back step. This round's own items:

- **Changes** per ticket closed, in the repo's own presentation forms (a table, a diagram) when it names them; decisions are those each ticket made that the spec did not settle.
- **Items for the user** include unresolved review findings. Each item tied to a ticket, a ticket left waiting for the user included, carries that ticket's brief (step 3).
- **Anything left open** and why, and the new frontier.

The next step is this skill's own, in place of `wrapping-up`'s Pick the next step:

- Work remains: tell the user to run `/clear`, then `/implement <the same argument>`.
- A ticket waits for the user: its brief and what they must do first, then the same two commands.
- Every ticket of the spec is closed: say the spec is done and name its follow-up (a release, a PR, closing the spec) as the tracker or repo docs describe it.
