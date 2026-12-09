# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/spec.md`
- Implementation issues are one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined tickets file
- Triage state is recorded as a `**Status:**` line near the top of each issue file (see `triage-labels.md` for the role strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## Topics

A **topic** gathers tickets from many feature folders (e.g. every ticket touching stories). It has no end, unlike a feature.

- **Topic folder**: `.scratch/<topic>/topic.md` holds the topic's scope (what counts, what does not, decisions spanning features). It never lists member tickets. Name the folder by the `GLOSSARY.md` term when the glossary has one.
- **Membership**: a ticket declares its topics with a `**Topic:** <topic>, <topic>` line near the top, each value a topic folder's name. The ticket carries it, so a new ticket joins by its own line and no list goes stale.
- **Own tickets**: work spanning features lives in `.scratch/<topic>/issues/NN-<slug>.md` and belongs to the topic without a `**Topic:**` line.
- **One kind per folder**: a folder holds `spec.md` or `topic.md`, never both.
- **Query**: the board's `--topic <topic>` (see `## Board`); without a board, the folder's own tickets plus every ticket whose `**Topic:**` line names it.
- **List topics**: the folders holding a `topic.md` (`ls .scratch/*/topic.md`).
- **Creating a topic**: only when the user asks. Writing or triaging tickets, when one subject spreads over two or more features, propose a topic to the user; never create one unasked. To create it: write `.scratch/<topic>/topic.md`, list the open tickets that may belong for the user to confirm, then add the `**Topic:**` line to each confirmed ticket and run the board's `--check`.

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/` (creating the directory if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number directly.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `.scratch/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `**Type:**` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `**Status:**` line records `claimed`/`resolved`.
- **Blocking**: a `**Blocked by:** NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.scratch/<effort>/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `**Status:** claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `**Status:** resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.
