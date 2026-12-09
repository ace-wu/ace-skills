---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

<!-- shared: tracker-fallback -->
The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-ace-skills`.
<!-- /shared -->

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Test interfaces**: which of the spec's test interfaces it tests at
- **Topics**: which of the repo's topics it belongs to, when the repo has at least one (listed as the tracker doc's `Topics` section says); a subject the tickets share with other features may call for a new topic, proposed as that section says

Below the list, preview how `/implement` will work through it, in two lines read off the blocking edges, with no sizes or session counts:

- **Stops**: the tickets that need the user: one for a human, one whose criteria name a full or slow test run (to watch or schedule), the final integrate or release ticket.
- **Parallel**: the groups that can be built side by side: each chain (tickets that touch the same modules or block one another, built in order) and each ticket related to no other.

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish the approved tickets. **How** depends on the tracker `/setup-ace-skills` configured; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers it depends on, and its "Topic" line names its topics; the field lines keep the tracker doc's order (its `Ticket fields` section). Use the per-ticket file template below: one ticket per file, never a single combined file. Then check them (step 6).
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise; the tickets are agent-grabbable by construction. Apply each ticket's `topic:<topic>` labels.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**Blocked by:** the numbers of the tickets that gate this one (`<folder>/NN` for a ticket in another folder), or "None (can start immediately)".

**Not before:** the date or event this ticket waits for besides tickets; omit the line when it waits for none.

**Status:** ready-for-agent

**Topic:** the topics this ticket belongs to; omit the line when it belongs to none.

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Test interfaces:** which of the spec's test interfaces this ticket tests at, or "None" when it needs no test.

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Test interfaces

Which of the spec's test interfaces this ticket tests at, or "None" when it needs no test.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

In either form:

<!-- shared: file-paths-and-snippets -->
Avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it where that decision is stated and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.
<!-- /shared -->

### 6. Check the board (local tracker)

On the local tracker, once the ticket files are written, check the board.

<!-- shared: board-check -->
Run the board's `--check`, which names each malformed ticket and exits non-zero; its command is under `## Board` in the tracker doc. Fix each ticket it names and run it again. When the tracker doc has no `## Board` section, do the board's work by reading the ticket files; suggest the `issue-board` skill to the user once a single question takes reading more than about 10 open tickets. When the board disagrees with the ticket files, call the Skill tool with "issue-board" to refit it, then run it again.
<!-- /shared -->
