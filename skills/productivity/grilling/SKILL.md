---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, wants a whole proposal for a plan to review, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

## Before the first round

**Direction before detail.** Read every doc the plan cites (spec, tickets, ADRs, glossary, notes the user points to), and learn from them:

- the **goal**: what should be true once this works;
- the **size of change** wanted: a tweak, a rework of one part, or a rewrite;
- the **intent** and its reasons: why this, why now;
- any **draft** the user already has.

What the docs leave out, ask in the alignment below; detail questions wait until these four are known.

Then **decompose** the whole into its parts (e.g. the abilities inside a skill, the stages of a pipeline), mark which consumer uses which part, and confirm the facts about each part by looking them up. Draw a **design map**, top down:

- **Goal**: what the plan is for, with the size of change and the intent.
- **Shape**: the parts, how they relate, and who uses which.
- **Decision tree**: every decision placed under the structure it is stated in, each node marked settled or open.

A structure sits above every rule stated in its terms, and is settled first.

## Alignment

Before any proposal or design question, **align**: show the user what you understood and stop for their answer, even when the docs seem to settle everything. Understanding drawn from docs is still a guess about what the user wants. Take the user to have read none of the docs, and write in this order:

1. **What is being grilled**, retold by content: what the ticket, spec or plan asks for, why it exists, what is already decided.
2. **Its place in the whole**: the design map's goal and shape, with the part this session settles marked.
3. **The goal** as you understand it, and one concrete scene of the finished result: who does what, and what they see.
4. **Left out**: what you take to be outside this session.
5. **Guesses**: everything above that rests on your inference, and any of the four still unknown, asked as a question.
6. **What comes next**: the decisions the user will be asked for, by subject only.

End by asking which item is unclear or wrong. An unclear item is explained again another way; a wrong one is corrected in the map and shown again. A small plan gets the same items in two or three lines.

Done when the user confirms with no item left unclear or wrong. Only then write the proposal or ask the first round.

After the alignment, a ticket or doc that enters a round for the first time is retold by content above the question that needs it.

## Whole proposal

When the tree holds about five or more open decisions, or the user asks for one, answer the whole tree yourself before the first round, so the user reviews a finished plan instead of building it question by question. With fewer, go straight to the rounds.

1. **Gather related items.** Search the repo's issue tracker (open tickets, deferrals) and the docs the plan touches (glossary, ADRs, specs, unplaced or candidate notes) for items this plan settles, changes or depends on. Fold each into the tree where it belongs, naming its source (e.g. "folded in from ticket 12").
2. **Draft top down.** Decide every node in tree order, each assuming your recommended answers above it. For each decision write:
   - the recommendation, why (its evidence, or marked an assumption), and what it costs if wrong;
   - one or two other options also worth taking, each with its cost, or that no other option holds up;
   - every current rule, ADR or convention it breaks, named beside it.
   Add the bold option where one exists, naming the rule it breaks.
3. **Sort into two tiers.** **Key decisions**: the user would care, a wrong call is costly, hard to reverse or outward-facing, or you cannot tell whether the user cares. **Details**: cheap to change later and unlikely to matter to the user.

Write the proposal to `.scratch/<topic-slug>/proposal.md` (in a directory without `.scratch/`, `proposal-<topic-slug>.md`), holding the current state only, and show it in full in the first round: the design map with each decision's recommendation on it, then the key decisions, then the details.

Done when every node has a recommendation, every key decision has another option weighed or is marked as having none, and every related item found is folded in or named as left out, with why.

## Rounds

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round, then wait for the user's answers before the next round.

After computing each frontier, **batch related topics**: while this context is inside the smart zone, list the topics outside the tree that the context the user has explained can settle now, and offer them in the same round, while the user still has that context in mind.

Write each round by `writing-for-users` (call the Skill tool with it): its full form for each question and its round format. On top of that:

- Open each round by placing it on the map: the level it asks, what exists there now, what was proposed, and what the answers will decide. Re-show the part of the map this round changes, and place every question on it.
- Group the frontier by shared context. Rules serving one concern (e.g. several rules that each decide when a ticket counts as stale) are compared together as one question, not asked one by one.

With a whole proposal, the rounds review it:

- The frontier holds key decisions only. Each is its own question with the proposal's recommendation, saying which recommendations above it it assumes.
- The details are listed once, numbered, one line each (the call and what it costs if wrong); the user accepts them in one reply or moves any of them to the key decisions.
- When an answer departs from the proposal, redecide every decision under it, update `proposal.md`, and open the next round with what changed: each changed decision's old and new call.

## Answers

When an answer proposes an idea, states a hypothesis, or pushes back on your recommendation, call the Skill tool with `weighing-user-ideas` and weigh it before adopting it.

**Record each round** once it is answered, in the record in hand: the `## Comments` of the ticket or spec being grilled; with neither, a notes file at `.scratch/<topic-slug>/grilling.md` (in a directory without `.scratch/`, `grilling-<topic-slug>.md`). Write each decision with the fields `wrapping-up`'s Record step names, so its end check only fills gaps.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Update the map, recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

## Facts and decisions

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), look it up yourself when a few calls settle it. When it means reading across many files, dispatch a sub-agent with a fresh context window, and don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

## End

The session is done when the frontier is empty: every branch of the design tree visited, every detail of a whole proposal accepted or settled as a key decision, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding. Then, or before a context reset, call the Skill tool with `wrapping-up`.
