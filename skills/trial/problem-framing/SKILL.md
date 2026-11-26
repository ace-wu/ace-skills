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

Each round: look up, update the framing note, reply.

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

Write it to `.scratch/<topic-slug>/framing.md`; in a directory without `.scratch/`, to `framing-<topic-slug>.md`. Write it in the language the repo's docs are written in. Sections:

- **Problem**: the current restatement, with the user's key words and the definitions agreed so far.
- **Facts**: each with its source (a file and line, a command and its output, the user's own account).
- **Hypotheses**: each with the observation that would tell it apart from its rivals.
- **Missing clues**: each with how it could be found.

A later session resumes from the note alone: read it, restate the Problem section to the user, and go on with the next round.

## End

Framing ends on the user's word: "let's decide", or a request for options or a plan. Then:

1. Name the next step and point it at the note: `/brainstorm` when the solution is still open; `/grill-with-docs` or `/grill-me` (both run `grilling`) when a plan already exists.
2. State the note's fate with a recommendation: merged into the next skill's note beside it (`brainstorm.md`, `grilling.md`), kept, or deleted.
3. Call the Skill tool with "wrapping-up".
