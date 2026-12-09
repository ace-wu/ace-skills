---
name: wrapping-up
description: "End a phase so the next session starts from files, not memory: hand back each change and decision, write every deferral into the ticket that carries it, and pick the next step. Use at the end of a round, a grilling or triage session, or before a context reset."
---

A **phase** is a chunk of work inside a session: a grilling, a build round, a triage pass. When it ends, the next session (yours after a reset, or another agent's) knows only what is written in files. Wrapping up makes the files hold everything the phase settled or left open, then tells the user what changed and what comes next.

A calling skill may add its own hand-back items and name its own next command; its words win where they are more specific.

## 1. Record

Gather what the phase produced: its commits, its decisions, the work it leaves for later, and every context the user explained. Check these against the records in hand (a ticket's or spec's `## Comments`, a notes file) where the phase wrote each round, and fill each gap there:

- **Each decision**: what was decided, who proposed it and who chose it, and the options rejected with their reasons.
- **Each open item**: work the phase leaves undone or a question it leaves unsettled. Settle it now where you can: a small one inside the phase's scope, do it and commit it with the phase; one the user can decide on the spot, put to them together with every other such item in one batch of questions before the hand-back, each answered do (then do it now), drop, or defer. A dropped item leaves at most one line in the commit message. What the user defers is a deferral.
- **Each deferral**: work the user leaves for later ("ticket 12 can drop it", "show these before release"), and each context the user explained that is not settled yet. It becomes an unchecked acceptance criterion of an open ticket that carries it, or a new ticket only when no open ticket fits, written the way the tracker's doc says, with the user's explained context beside it, so the next session starts from it without asking again. Criteria are what the next session works from; comments and replies it reads only as history.
- **Each record the phase touched**: the files it created or edited (tickets, notes, docs, ADRs, glossary entries, scratch files) are refreshed by [REFRESH-RULES.md](REFRESH-RULES.md): read it, run its reference search on them, judge each file, and apply the moves, merges, trims, link rewrites and open-ticket rewrites with the phase's commit. Deletions wait: they go into the hand-back's refresh list, and each is made and committed once the user confirms it. This is the light pass, with no second agent checking the evidence; `/refresh-records` is the deep one.
- **Each change**: committed by the repo's commit rules, together with the deferrals it creates; a change left uncommitted is named in the hand-back with why.

Done when every open item is done, dropped or deferred, every deferral is a criterion or a ticket, every decision is in a record the next session reads, every record the phase touched is judged, and every uncommitted change is accounted for.

## 2. Pick the next step

At the phase boundary, walk the tree in [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md): continue, `/clear`, `/handoff`, a subagent, or `/compact`; the first yes wins. A caller that names its next command has walked the tree for its own case.

## 3. Hand back

Write the hand-back by `writing-for-users` (call the Skill tool with it):

- **Each change**: what the user (or the product's user) sees, before → after.
- **Each decision** the phase made that its brief did not settle, with why.
- **Each item for the user** (a decision, a conflict, something to check), ready to decide, with the ticket and criterion where it is written. Each is restated whole by `writing-for-users` (what it asks, its context, its options, the recommendation), an item an earlier message already asked included.
- **Each deferral**, with the ticket and criterion that carry it.
- **The refresh list** of the records the phase touched, in REFRESH-RULES.md's list format, for the user to confirm before any deletion; scratch files the phase created are on it, each with keep or delete recommended.
- **The wrap-up check**, the last block before the next step, so the user sees the wrap-up ran without asking: one line per condition of Record's done check (changes committed, open items, deferrals, decisions, records refreshed), each marked ✅ or ❌ with its evidence (the commit hashes and a clean `git status`; the items asked and their answers; the ticket and criterion of each deferral; the record holding each decision). An empty one says none; a ❌ names what is missing.
- **The next step** from Pick the next step, as the command to run.
