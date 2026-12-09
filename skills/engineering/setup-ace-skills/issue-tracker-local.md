# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/spec.md`
- Implementation issues are one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined tickets file
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## Ticket fields

A ticket opens with its `# NN: Title` heading, then these field lines, each on its own line, in this order (the board reads them in any order; the order is for people scanning):

1. `**Blocked by:** NN, <folder>/NN` (every ticket): the tickets that must close first, `NN` in the same folder, `<folder>/NN` in another `.scratch/` folder; `None` when nothing blocks it, optionally followed by a note.
2. `**Not before:** <YYYY-MM-DD or an event>` (optional): what the ticket waits for besides tickets. A date: not ready before that day. An event in words (`the first debrief covering a story`): not ready until someone removes the line once the event has happened.
3. `**Status:** <status>` (every ticket): a role string from `triage-labels.md`, or `done` once finished; a wayfinder child uses `open`, `claimed` or `resolved` (see Wayfinding operations).
4. `**Type:** <type>` (wayfinder children only; see Wayfinding operations).
5. `**Topic:** <topic>, <topic>` (optional; see Topics).

Body fields a skill's ticket template adds (e.g. `**What to build:**`) come after these.

A ticket is **closed** when its status is `done`, `resolved` or the `wontfix` role, and **ready** when its status is a ready role (`open` for a wayfinder child), every blocker is closed, and its `Not before` has passed. The board's `--check` fails on a missing or unknown status, a missing `Blocked by`, a blocker naming no ticket, blockers forming a cycle, a `Not before` date that is no valid date, and a `.scratch/` path cited outside `.scratch/` that no longer exists (so moving or deleting a ticket leaves no citation pointing nowhere).

## Topics

A **topic** gathers tickets from many feature folders (e.g. every ticket touching stories). It has no end, unlike a feature.

- **Topic folder**: `.scratch/<topic>/topic.md` holds the topic's scope (what counts, what does not, decisions spanning features). It never lists member tickets. Name the folder by the `GLOSSARY.md` term when the glossary has one.
- **Membership**: a ticket declares its topics with a `**Topic:** <topic>, <topic>` line (see Ticket fields), each value a topic folder's name. The ticket carries it, so a new ticket joins by its own line and no list goes stale. A ticket keeps the line when it closes.
- **Own tickets**: work spanning features lives in `.scratch/<topic>/issues/NN-<slug>.md` and belongs to the topic without a `**Topic:**` line.
- **One kind per folder**: a folder holds `spec.md` or `topic.md`, never both.
- **Query**: the board's `--topic <topic>` for open tickets, adding `--state closed` or `--state all` for past ones (see `## Board`); without a board, the folder's own tickets plus every ticket whose `**Topic:**` line names it.
- **List topics**: the folders holding a `topic.md` (`ls .scratch/*/topic.md`).
- **Creating a topic**: only when the user asks. Writing or triaging tickets, when one subject spreads over two or more features, propose a topic to the user; never create one unasked. To create it: write `.scratch/<topic>/topic.md`, list the open tickets that may belong for the user to confirm, and ask whether to backfill closed tickets too (listed the same way when yes). Write the answer into the scope as `Closed tickets: backfilled` or `Closed tickets: not backfilled (topic created YYYY-MM-DD)`, so a reader querying past tickets knows whether a missing one was never tagged. Then add the `**Topic:**` line to each confirmed ticket and run the board's `--check`.

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/` (creating the directory if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number directly.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `.scratch/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `**Type:**` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `**Status:**` line records `open` (unclaimed), `claimed` or `resolved`.
- **Blocking**: the `**Blocked by:**` line (see Ticket fields). A ticket is unblocked when every ticket it lists is closed.
- **Frontier**: scan `.scratch/<effort>/issues/` for files with `**Status:** open`, unblocked, and past their `Not before`; first by number wins.
- **Claim**: set `**Status:** claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `**Status:** resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.
