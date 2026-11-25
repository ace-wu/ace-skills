---
name: wrapping-up
description: "End a phase so the next session starts from files, not memory: hand back each change and decision, write every deferral into the ticket that carries it, and pick the next step. Use at the end of a round, a grilling or triage session, or before a context reset."
---

A **phase** is a chunk of work inside a session: a grilling, a build round, a triage pass. When it ends, the next session (yours after a reset, or another agent's) knows only what is written in files. Wrapping up makes the files hold everything the phase settled or left open, then tells the user what changed and what comes next.

A calling skill may add its own hand-back items and name its own next command; its words win where they are more specific.

## 1. Record

Gather what the phase produced: its commits, its decisions, the work it leaves for later, and every context the user explained. Check these against the records in hand (a ticket's or spec's `## Comments`, a notes file) where the phase wrote each round, and fill each gap there:

- **Each decision**: what was decided, who proposed it and who chose it, and the options rejected with their reasons.
- **Each deferral**: work the phase leaves to later ("ticket 12 can drop it", "show these before release"), and each context the user explained that is not settled yet. It becomes an unchecked acceptance criterion of the ticket that carries it, or a new ticket, written the way the tracker's doc says, with the user's explained context beside it, so the next session starts from it without asking again. Criteria are what the next session works from; comments and replies it reads only as history.
- **Each change**: committed by the repo's commit rules, together with the deferrals it creates; a change left uncommitted is named in the hand-back with why.

Done when every deferral is a criterion or a ticket, every decision is in a record the next session reads, and every uncommitted change is accounted for.

## 2. Pick the next step

At the phase boundary, walk the tree in [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md): continue, `/clear`, `/handoff`, a subagent, or `/compact`; the first yes wins. A caller that names its next command has walked the tree for its own case.

## 3. Hand back

Write the hand-back by `writing-for-users` (call the Skill tool with it):

- **Each change**: what the user (or the product's user) sees, before → after.
- **Each decision** the phase made that its brief did not settle, with why.
- **Each item for the user** (a decision, a conflict, something to check), ready to decide, with the ticket and criterion where it is written.
- **Each deferral**, with the ticket and criterion that carry it.
- **Scratch files** the phase created: keep or delete, with a recommendation.
- **The next step** from Pick the next step, as the command to run.
