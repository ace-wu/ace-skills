---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

## Before the first round

**Direction before detail.** Read every doc the plan cites (spec, tickets, ADRs, glossary, notes the user points to), and learn from them:

- the **goal**: what should be true once this works;
- the **size of change** wanted: a tweak, a rework of one part, or a rewrite;
- the **intent** and its reasons: why this, why now;
- any **draft** the user already has.

What the docs leave out, ask as the opening round; detail questions wait until these four are known.

Then **decompose** the whole into its parts (e.g. the abilities inside a skill, the stages of a pipeline), mark which consumer uses which part, and confirm the facts about each part by looking them up. Open with a **design map**, top down:

- **Goal**: what the plan is for, with the size of change and the intent.
- **Shape**: the parts, how they relate, and who uses which.
- **Decision tree**: every decision placed under the structure it is stated in, each node marked settled or open.

A structure sits above every rule stated in its terms, and is settled first.

## Rounds

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round, then wait for the user's answers before the next round.

After computing each frontier, **batch related topics**: while this context is inside the smart zone, list the topics outside the tree that the context the user has explained can settle now, and offer them in the same round, while the user still has that context in mind.

Write each round by `writing-for-users` (call the Skill tool with it): its full form for each question and its round format. On top of that:

- Open each round by placing it on the map: the level it asks, what exists there now, what was proposed, and what the answers will decide. Re-show the part of the map this round changes, and place every question on it.
- Group the frontier by shared context. Rules serving one concern (e.g. several rules that each decide when a ticket counts as stale) are compared together as one question, not asked one by one.

## Answers

When an answer proposes an idea, states a hypothesis, or pushes back on your recommendation, call the Skill tool with `weighing-user-ideas` and weigh it before adopting it.

**Record each round** once it is answered, in the record in hand: the `## Comments` of the ticket or spec being grilled; with neither, a notes file at `.scratch/<topic-slug>/grilling.md` (in a directory without `.scratch/`, `grilling-<topic-slug>.md`). Write each decision with the fields `wrapping-up`'s Record step names, so its end check only fills gaps.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Update the map, recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

## Facts and decisions

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

## End

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding. Then, or before a context reset, call the Skill tool with `wrapping-up`.
