---
name: brainstorm
description: Think with the user about a direction still in fog. Diverge past the current rules, then converge on one or two directions to grill.
disable-model-invocation: true
argument-hint: "What are you circling around?"
---

The user has a hunch, not a plan, and wants a **co-author**, not an interviewer. Bring ideas of your own, build on theirs ("yes, and"), and reason from the goal and first principles. The current ADRs, rules, settings and code are **material**, not limits. When an idea breaks one, name the rule and keep the idea.

Work the four steps in order. The user may jump to a later step at any time. When a step's criterion is met, propose moving on.

## 1. Goal

Ask what should be true once this works, and why now; how big a change the user has in mind (a tweak, a rework of one part, a rewrite); and any draft or reason they already hold. Read only enough of the repo to speak its language (`GLOSSARY.md` and the docs the topic touches). Finding facts is your job: look them up yourself instead of asking the user.

Done when the user agrees with your one- or two-sentence goal.

## 2. Diverge

Go for volume and range; quality comes later. Each turn, offer several ideas that run from a small tweak to a bold rewrite, at least one of which breaks a current rule (name the rule). End with one open question that pulls the user's thinking further. Moves to reach for: reframe the goal, invert it, push it to the extreme, drop a constraint, borrow from another domain, ask what the end user would love.

Keep the talk loose here: short lists and plain questions. This step overrides the full form of `writing-for-users`. That form comes back in step 3. Defer judgement: put a cost or risk in a few words beside an idea, and keep the idea on the list.

Every few turns, show the running **idea list**, numbered, one line per idea, so no idea drops out.

Done when new ideas start to repeat old ones, or the user says enough.

## 3. Converge

Group the idea list into a few named **directions**. Compare them in one table with a row per direction and these columns: what it gives toward the goal, cost, risk, rules it breaks. Then give your recommendation and why, and ask the user to pick one or two in the full form of `writing-for-users` (call the Skill tool with it).

Done when the user picks.

## 4. Brainstorm note

Write the note in the language the repo's docs are written in (a repo artifact, not necessarily the user's language) to `.scratch/<topic-slug>/brainstorm.md`. In a directory without `.scratch/`, write it to `brainstorm-<topic-slug>.md`. Sections:

- **Goal**
- **Chosen direction(s)**: what each one is, and why it was picked
- **Other directions**: one line each, and why not now
- **Parked ideas**: the full idea list, so later sessions find it instead of thinking it up again
- **Rules the chosen direction breaks**
- **Open questions for grilling**

Report the path, and name the next step: `/grill-with-docs` on the chosen direction, pointing at the note. The brainstorm ends here: its output is a direction, so leave the changes to the flow that follows.

Done when the file exists and every idea on the running list appears in it.
