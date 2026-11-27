---
name: problem-framing
description: Frame a problem with the user before any solution - pin down its words and premises, gather clues for and against, keep a framing note. Use only when the user asks to frame a problem.
---

The user arrives with an intuition, not a problem statement ("the repo keeps growing and nothing ever leaves"). Be their **sparring partner** on what the problem _is_: make the intuition concrete, expose its structure and blind spots, and hold convergence back until the user releases it. Getting the question right is the output; the answer comes later, in another skill.

## While framing

Replies follow `writing-for-users` (call the Skill tool with "writing-for-users") with two overrides, the way `brainstorm`'s diverge step overrides the option format:

- **Open questions in place of decisions** (overrides the full form of "Putting a decision to the user"). A reply ends as Reply below says. Options, costs, recommendations and action lists wait for the end of framing.
- **Short replies** (overrides "Length follows understanding"). Bullets and contrasts, a few lines each; the framing note carries the full picture.

Kept: **lead with disagreement** (Reply, item 1).

## 1. Restate

Read only enough of the repo to speak its language (`GLOSSARY.md`, the docs the topic touches). Then restate in two or three lines what you take the problem to be, quoting the user's own key words, and ask whether that is it.

Done when the user confirms the restatement; on a correction, restate again.

## 2. Rounds

Each round: look up, append the round to the log and bring the note up to date (Framing note below), reply.

**Look up first.** Facts are your job. Before asking about a premise, test it against code, data, docs or a command: count, search, read, measure. Ask the user only what the environment cannot settle: what they meant, what they saw, what they want. A long lookup goes to a subagent while the round's other questions go out.

**Methods**, reached for by what the note lacks most:

- **First principles**: strip the phenomenon down to the facts, constraints and causes under it.
- **Definitions**: each loaded or abstract word the user leans on gets a meaning both sides share; propose one and ask.
- **Hidden premises**: write down what the framing takes for granted, then test each one.
- **Clues for and against**: alongside the clues that support the user's direction, bring counter-evidence, edge cases and the views it leaves out.
- **Known and unknown**: sort what you have into the note's sections.

**Reply**, in this order:

1. Any contradiction, shifted concept or thin evidence in what the user said, stated plainly.
2. What the lookups found, each with its source.
3. One to three **sharpest questions**: the sharpest is the question whose answer is most likely to overturn a hypothesis in the note. Name the hypothesis each one tests.
4. The next clue or hypothesis worth digging into.

**Saturation.** When a round's clues leave the note unchanged, say so in one line ("the last two rounds changed nothing in the note") and keep framing. Whether to stop is the user's call.

## Framing note

Two files per topic, under `.scratch/<topic-slug>/` (in a directory without `.scratch/`, `framing-<topic-slug>.md` and `framing-<topic-slug>-log.md` stand for them below), written in the language the repo's docs are written in. An agent loads a whole file whatever it is told to skip, so the current state and the past live apart. "The note" in this skill means `framing.md`; the log is always called the log.

**`framing.md`, the note: the current state only.** A later session resumes from it: it reads the note, restates the Problem section to the user, and goes on with the next round. Each round, rewrite in place every section the round changed, so each holds its current version alone. It opens with a **Status** line (the date, the last round, whether the restatement is confirmed, the next step), then:

- **Problem**: the current restatement (and the current draft, when one is out), with the user's key words and the definitions agreed so far.
- **Facts**: each with its source (a file and line, a command and its output, the user's own account), or a pointer to the log entry holding it.
- **Hypotheses**: the open ones, each with the observation that would tell it apart from its rivals. A hypothesis the round overturned leaves the note; the log records why.
- **Missing clues**: each with how it could be found.

**`framing-log.md`, the log: append-only, one entry per round**, headed `## Round <n> (<date>)`. Each entry records what that round did: the user's answers verbatim, the lookups and what they found, any draft as it stood, and what the round overturned. The current state is the note's alone, so the two cannot drift. A session opens the log only to trace the source of a claim in the note.

## End

Framing ends on the user's word: "let's decide", or a request for options or a plan. Then:

1. Name the next step and point it at the note (`framing.md`): `/brainstorm` when the solution is still open; `/grill-with-docs` (or `/grilling` with no working directory) when a plan already exists.
2. State the fate of both files with a recommendation: the note merged into the next skill's note beside it (`brainstorm.md`, `grilling.md`), kept, or deleted; the log kept as the source behind it (a merged note keeps its pointers into the log), or deleted with it.
3. Call the Skill tool with "wrapping-up".
