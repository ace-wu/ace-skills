# Upstreams

Ace skills is written from other skill sets, called upstreams. This page is for users of an upstream: it lists where ace skills differs. Public history does not show the differences; this page is the account.

## mattpocock/skills

Written from [`mattpocock/skills`](https://github.com/mattpocock/skills), plugin `mattpocock-skills` 1.3.2 (commit `abeeaf95660ba9e8b7c753eb38f441ca707a8823`). Skills not listed below were copied at that commit unchanged, except that references to `/setup-matt-pocock-skills` now name `/setup-ace-skills` (in `code-review`, `to-spec`, `to-tickets`, `triage`, `wayfinder`, `ask-ace`). Later upstream changes are taken one skill at a time, not merged.

### Install one of the two per agent

Ace skills and `mattpocock-skills` define most of the same skill names. Installing both into one agent loads every skill twice and mixes two texts that pull in different directions. Uninstall `mattpocock-skills` from an agent before you install ace skills into it.

### Principles ace skills follows

Where ace skills departs from upstream, it follows one of these. All of them are still on trial.

- Size a session to the smart zone (the limit a repo states, else 150k tokens, a heuristic), measure the context used where the agent can, and end the session before the context fills.
- State lives in files (tickets, comments), not in context summaries; clear the context between rounds.
- Subagents get pointers to the context they need, not retyped content.
- Each phase of work gets its own worktree and lands on the main branch at its end.
- Speak to the user in the user's language; repo artifacts follow the repo's convention.
- Facts are the agent's job: never ask the user for what can be looked up.
- When the user must decide, give the context first, then parallel options with costs and a recommendation.
- Carry one real example through every option.
- Work with one right answer is done by a generated script, not redone by the model each time.

### Added

| Skill | What it is |
|---|---|
| `brainstorm` | Think with you about a direction still in fog, then converge on one or two directions to grill. See [brainstorm](brainstorm.md). |
| `frame-the-problem` | Trial. Start framing a problem: runs `problem-framing`. |
| `issue-board` | Write a script fitted to the repo that lists tickets, blockers and what is ready now for the local `.scratch/` tracker. See [issue-board](issue-board.md). |
| `problem-framing` | Trial. Frame a problem with you before any solution: its words, premises and clues for and against, kept in a framing note. |
| `refresh-records` | Bring a repo's records (tickets, docs, ADRs, the glossary) to their current state, folder by folder: each file judged by its information with cited evidence, a second agent checking each deletion, nothing deleted before you confirm. `wrapping-up` runs the same rules on the files a phase touched. |
| `weighing-user-ideas` | Weigh the user's idea, hypothesis or pushback on its evidence before adopting it. |
| `wrapping-up` | End a phase so the next session starts from files: hand back each change and decision, and write every deferral into the ticket that carries it. |
| `writing-for-users` | Write what the user reads so it stands alone, and put each decision to them ready to make. `grilling`, `wait-what` and `wrapping-up` call it. |

### Renamed

| Upstream | Ace skills |
|---|---|
| `ask-matt` | `ask-ace` |
| `setup-matt-pocock-skills` | `setup-ace-skills` |

Every other skill keeps its upstream name.

### Removed

| Upstream | Why |
|---|---|
| `implement-spec` | Replaced by `implement`, which works a whole spec round by round. |

### Changed

`implement` is not upstream's `implement`. Upstream builds one ticket in the current context; ace skills' `implement` works a ticketed spec one round per session and replaces both upstream `implement` and `implement-spec`. See [implement](implement.md).

`grilling` keeps upstream's design tree and rounds, and gives the user each decision ready to make:

- Before the first round it reads every doc the plan cites and learns the goal, the size of change wanted, the intent and any draft, asking for what the docs leave out before any detail. It then decomposes the whole into parts, marks who uses which, and opens with a top-down design map (goal, shape, decision tree), settling each structure before the rules stated in it.
- Each round is written by `writing-for-users`: each question with its context directly above it, one real example carried through parallel options with their costs, and a recommendation that names its evidence or is marked an assumption. Rounds group questions by shared context and offer related topics the explained context can settle now.
- With about five or more open decisions, or on request, it first answers the whole tree itself as a whole proposal: related open items from the tracker and docs folded in, each decision with its recommendation, cost and other options worth taking. The user decides the key decisions one by one and accepts the details in one batch; a changed answer redecides what hangs under it.
- It weighs the user's ideas and pushback by `weighing-user-ideas`, records each round's decisions once answered (in the ticket or spec, else a notes file), and ends with `wrapping-up`.

`to-tickets`, `triage` and `wayfinder` use the board on the local `.scratch/` tracker: after creating or editing tickets they run its `--check` and fix what it names, `triage` and `wayfinder` read tickets and the frontier from it. With no board they read the ticket files themselves and suggest `issue-board` once a single question takes more than about 10 open tickets; a board that disagrees with the ticket files they refit by `issue-board`.

`ask-ace`'s `PHASE-BOUNDARIES.md` (the five-question tree for a phase's end) moved unchanged into `wrapping-up`, which `grilling`, `implement` and `triage` call at the end of their phase; `ask-ace` points to it. `triage` gains that end step. `implement`'s deferral rule and hand-back format moved into `wrapping-up` too.

`wait-what` and `improve-codebase-architecture` name no human language for what they say to the user: `wait-what` re-pitches the last message by `writing-for-users` (in the user's language, in short plain sentences) instead of in ASD-STE100 Simplified Technical English, and the architecture report and its closing question are in the user's language.

`improve-codebase-architecture` may propose overturning any ADR, naming it and why, where upstream treats ADRs as decisions not to re-litigate; its filter (only friction real enough to reopen the ADR) stays. A candidate the user rejects for a lasting reason goes into `.out-of-scope/` in `triage`'s format instead of an ADR, which `domain-modeling`'s three conditions alone gate; each scan reads that folder first. `triage`'s out-of-scope records gain a binding (`kept`, `chosen` or `delegated`) that decides whether a later run may suggest the concept again.

`domain-modeling` (in `SKILL.md` and `ADR-FORMAT.md`) says what "hard to reverse" measures: the effort a reversal takes (code, data, migration), not how firmly the decision is held. `prototype` names its throwaway branch `prototype/<name>`, as `ask-ace` does. `setup-ace-skills` puts each section's recommendation after its options, in the order `writing-for-users` sets, and when its prior output exists, updates the docs to the current templates, keeping the repo's answers and its own rules. The tracker templates add topics, which gather tickets across features. `teach` runs only in a teaching workspace, so its glossary never mixes with a project's.

`triage` no longer starts each comment or issue it posts with upstream's AI disclaimer. The repo discloses once, in the README, that it is AI-generated; a skill user whose tracker readers should know adds one line to their tracker doc.

Several skills reword lines for current models, which over-apply emphasis and fixed limits: `diagnosing-bugs` drops its pep talk, `to-spec` asks for user stories that cover the feature instead of a long list, `code-review` and the architecture report drop their word limits, `wayfinder` works a ticket with no type label as Grilling instead of "if in doubt", and `writing-for-agents` replaces a weak word with a checkable criterion, not a louder word. `grilling` looks up small facts itself and sends only wide reading to a subagent; `research`, when already run by a subagent, starts no second one. `triage`'s agent brief fits any tracker, and its out-of-scope example follows the current record format. `setup-ace-skills` edits the instruction file that already holds the `## Agent skills` block, or `AGENTS.md` when `CLAUDE.md` only imports it.
