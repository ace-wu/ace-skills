---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

## Before the first round

Read every doc the plan cites (spec, tickets, ADRs, glossary, notes the user points to) and look up the facts its questions rest on. Then open with a **design map**, top down:

- **Goal**: what the plan is for.
- **Shape**: the parts and how they relate.
- **Decision tree**: every decision placed under the structure it is stated in, each node marked settled or open.

A structure sits above every rule stated in its terms, and is settled first.

## Rounds

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round, then wait for the user's answers before the next round.

Open each round by placing it on the map: the level it asks, what exists there now, what was proposed, and what the answers will decide. Re-show the part of the map this round changes, and place every question on it.

Group the frontier by shared context. Under each group's heading, explain its context first (the facts found, what is at stake, related tables side by side), then ask its numbered questions. Rules serving one concern (e.g. several rules that each decide when a ticket counts as stale) are compared together as one question, not asked one by one.

Each question:

- Opens with a **walk-through**: one real record from the project (a row, a file, a ticket) carried through every option, so the user sees what each option does to it.
- Offers parallel options (a), (b), (c): the same shape and granularity, each with its cost.
- Ends with your recommendation and why, naming its evidence: a doc, the project's data, or a named principle. A recommendation with no evidence is marked as an assumption.

Format a round like so:

```
## <group heading>

<context: facts found, what is at stake, what the answers decide>

❓ **Q1** - **<question title>**

<walk-through: one real record carried through each option>

- (a) <option>: <cost>
- (b) <option>: <cost>
- (c) <option>: <cost>

➡️ <recommended option and why>. <its evidence: a doc, the data or a principle; or that it is an assumption>

---

❓ **Q2** - **<question title>**

...
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Update the map, recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

## Facts and decisions

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
