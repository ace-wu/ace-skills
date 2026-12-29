# Upstreams

Ace skills is written from other skill sets, called upstreams. This page is for users of an upstream: it lists where ace skills differs. Public history does not show the differences; this page is the account.

## mattpocock/skills

Written from [`mattpocock/skills`](https://github.com/mattpocock/skills), plugin `mattpocock-skills` 1.3.2, and last reviewed against commit `9169c92c5e536f285f006f878095963b4afc675e` (2026-12-08). A skill not listed below is the same as upstream at that commit. Later upstream changes are taken one skill at a time, not merged.

### Install one of the two per agent

Ace skills and `mattpocock-skills` define most of the same skill names. Installing both into one agent loads every skill twice and mixes two texts that pull in different directions. Uninstall `mattpocock-skills` from an agent before you install ace skills into it.

### Principles ace skills follows

Where ace skills departs from upstream, it follows one of these. Most are still being tried out and may change.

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
| `frame-the-problem` | Trial, not installed by the plugin. Start framing a problem: runs `problem-framing`. |
| `issue-board` | Write a script fitted to the repo that lists tickets, blockers and what is ready now for the local `.scratch/` tracker. See [issue-board](issue-board.md). |
| `problem-framing` | Trial, not installed by the plugin. Frame a problem with you before any solution: its words, premises and clues for and against, kept in a framing note. |
| `refresh-records` | Bring a repo's records (tickets, docs, ADRs, the glossary) to their current state, folder by folder: each file judged by its information with cited evidence, a second agent checking each deletion, nothing deleted before you confirm. `wrapping-up` runs the same rules on the files a phase touched. |
| `weighing-user-ideas` | Weigh the user's idea, hypothesis or pushback on its evidence before adopting it. |
| `wrapping-up` | End a phase so the next session starts from files: hand back each change and decision, and write every deferral into the ticket that carries it. |
| `writing-for-users` | Write what the user reads so it stands alone, and put each decision to them ready to make. Other skills call it, `grilling`, `wait-what` and `wrapping-up` among them. |

### Renamed

| Upstream | Ace skills |
|---|---|
| `ask-matt` | `ask-ace` |
| `setup-matt-pocock-skills` | `setup-ace-skills` |

Every other skill keeps its upstream name.

### Removed

| Upstream | Why |
|---|---|
| `grill-me` | It only called `grilling`; type `/grilling` instead. |
| `implement-spec` | Replaced by `implement`, which works a whole spec round by round. |

### Changed

#### Across several skills

- **Setup command**: references to `/setup-matt-pocock-skills` name `/setup-ace-skills`.
- **Board**: on the local `.scratch/` tracker, `to-tickets`, `triage` and `wayfinder` run the board's `--check` after creating or editing tickets and fix what it names. `triage` and `wayfinder` also read tickets from the board. With no board they read the ticket files, and suggest `issue-board` once a single question takes more than about 10 open tickets.
- **Test interface**: the public interface a test drives and observes through is called a "test interface". Upstream calls it a "seam", which here means only a place where one adapter can be swapped for another. This changes `tdd`, `codebase-design`, `diagnosing-bugs`, `to-spec`, `to-tickets` and `code-review`.
- **Topics**: the tracker templates add topics, which gather tickets across features. `to-tickets` and `triage` propose the topics a ticket belongs to.
- **Wording for current models**, which over-apply emphasis and fixed limits: pep talk, word limits and "extremely extensive" lists are dropped or replaced by what the text must cover.

#### `implement`

Upstream's `implement` builds one ticket in the current context. Ace skills' `implement` works a ticketed spec one round per session, and replaces both upstream `implement` and `implement-spec`. See [implement](implement.md).

#### `grilling`

It keeps upstream's design tree and rounds, and gives the user each decision ready to make:

- Before the first round it reads every doc the plan cites and learns the goal, the size of change wanted, the intent and any draft. It then decomposes the whole into parts, marks who uses which, and draws a top-down design map (goal, shape, decision tree), settling each structure before the rules stated in it.
- It then aligns with the user and waits: it retells the ticket or plan by content, as to someone who has read no docs, shows its place in the whole, the goal with one concrete scene of the result, what is left out and what it guessed, and asks which item is unclear or wrong. No proposal or design question comes before the user confirms.
- Each round is written by `writing-for-users`: each question with its context directly above it, one real example carried through parallel options with their costs, and a recommendation that names its evidence or is marked an assumption. Rounds group questions by shared context and offer related topics the explained context can settle now.
- With about five or more open decisions, or on request, it first answers the whole tree itself as a whole proposal: related open items from the tracker and docs folded in, each decision with its recommendation, cost and other options worth taking. The user decides the key decisions one by one and accepts the details in one batch; a changed answer redecides what hangs under it.
- It weighs the user's ideas and pushback by `weighing-user-ideas`, records each round's decisions once answered (in the ticket or spec, else a notes file), and ends with `wrapping-up`.

#### Other skills

| Skill | What differs from upstream |
|---|---|
| `ask-ace` | Covers the added skills and the new `implement`. Its `PHASE-BOUNDARIES.md` (five questions for a phase's end) moved into `wrapping-up`. |
| `code-review` | The spec review also checks that tests sit at the test interfaces the spec lists. |
| `codebase-design` | Uses the narrower meaning of "seam" above. |
| `diagnosing-bugs` | Uses "test interface"; drops the pep talk. |
| `domain-modeling` | A changed decision is edited in its ADR, with the old one kept under Considered Options; upstream writes a new ADR and deletes the old. "Hard to reverse" measures the effort a reversal takes (code, data, migration), not how firmly the decision is held. |
| `improve-codebase-architecture` | May propose overturning any ADR, naming it and why; upstream treats ADRs as settled. A candidate you reject for a lasting reason goes into `.out-of-scope/`, not an ADR, and each scan reads that folder first. The report is in your language. |
| `prototype` | Names its throwaway branch `prototype/<name>`. |
| `research` | Starts no second subagent when it already runs in one. |
| `retro` | Says "context pointer" where upstream says "navigation pointer". |
| `setup-ace-skills` | Rerun on a configured repo, it updates the docs to the current templates and keeps the repo's answers and own rules. It edits the instruction file that already holds the `## Agent skills` block, or `AGENTS.md` when `CLAUDE.md` only imports it. Each recommendation comes after its options. |
| `tdd` | Run under `implement`, it asks nothing: it tests at the test interfaces the ticket names, and stops the ticket when none fits. |
| `to-spec` | Records the test interfaces you confirmed. |
| `to-tickets` | Each ticket names its test interfaces and, where they apply, its topics and a "not before" date or event. The list you approve ends with a preview of how `/implement` will work: where it stops for you and what runs in parallel. |
| `triage` | Posts carry no AI disclaimer: this repo says once, in its README, that it is AI-generated. Out-of-scope records say how firmly the rejection holds (`kept`, `chosen` or `delegated`), which decides whether a later run may suggest the idea again. Agent briefs fit any tracker. A session ends with `wrapping-up`. |
| `wait-what` | Explains again by `writing-for-users`, in your language; upstream uses ASD-STE100 Simplified Technical English. |
| `wayfinder` | Works a ticket with no type label as a grilling ticket. |
| `writing-for-agents` | Replaces a weak word with a checkable criterion, not a louder word. |
