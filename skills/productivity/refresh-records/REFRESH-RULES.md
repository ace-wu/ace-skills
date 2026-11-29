<!-- shared: refresh-rules -->
# Refresh rules

Records (tickets, notes, docs, ADRs, the glossary, instruction files) state the current state; earlier versions live in git history. Refreshing brings a record to that state: delete, move, merge, trim, relink. Each move puts information where it is correct; a file leaves only when everything in it is outdated or already held in its right home.

## Verdict, per file

The unit is one file, judged by its information, not its status: a closed ticket whose information is current stays. Split the file into pieces (a decision, a fact, a criterion, a paragraph of context) and give each piece one verdict:

- **outdated**: a later record replaced it, or the code it describes is gone;
- **held elsewhere**: its right home (below) already states the same information;
- **current**: neither. It goes to its right home, or stays in this file trimmed to the present.

The file is **deletable** only when every piece is outdated or held elsewhere. When unsure, keep: a wrong keep costs search noise; a wrong delete loses information nobody knows to recover.

## Evidence

Before judging a file, run the reference search, from inside the repo:

```
python3 <skills directory>/refresh-records/scripts/find-references.py FILE... [--term TERM]...
```

The skills directory holds this skill and `refresh-records` side by side: from this file's directory, `../refresh-records/`. The script lists, per file, every line elsewhere in the repo naming the file and each of its `backticked` terms; add `--term` for the other names the repo uses for it (`ticket 13`, a feature name). It reads what git tracks or would track: search a git-ignored records folder with `grep -rn` too. Where the script is missing, say so to the user and run the same searches with `git grep -n`. Open each listed place that may hold a piece before giving that piece its verdict.

Every "outdated" cites the replacing record and every "held elsewhere" cites where it is held, as `file:line`, and the cited lines state the same information. No citation, no deletion: the piece is current. "Nothing links to it" is not evidence.

## Right home, by kind

| Kind of piece | Right home |
|---|---|
| A term and its meaning | the glossary |
| A mechanism decision that passes the ADR gate (`domain-modeling`'s ADR format) | an ADR |
| Undone work | an acceptance criterion of an open ticket |
| A research fact with its source | a research doc |
| Current context with no other home | its own file, trimmed to the present |

The repo's own docs (its agent instructions, its domain-docs layout) override this table and add kinds, e.g. a design-rules doc holding what the product's users see. A kind with no home in either: ask the user where it goes, and write the answer into the repo's docs (the domain-docs doc, else the agent instructions) so it is not asked again.

A piece held in the wrong place moves to its right home. Merging and moving follow what is correct, never deletion for its own sake. A changed decision is rewritten in place, its earlier form kept as a rejected alternative with why, so it is not proposed again.

## Links and tools

A link to a deleted file is rewritten to the information's new home, or its sentence is removed. A tool (a script, a generator) is not a record: while in use it moves out of the tracker's scratch area (e.g. `.scratch/`) to where the repo keeps tools, and every link to it follows.

## Open tickets

An open ticket's comments that a later comment or decision superseded are rewritten into three short lists: **Done**, **Dropped**, **Open**, each user decision kept with its date. Acceptance criteria stay the source of work: undone work is a criterion, never only a comment.

## Exception

A record whose history is its content keeps it: `teach`'s learning records keep `superseded by LR-NNNN`.

## The list the user confirms

Nothing is deleted before the user confirms the list. Per folder:

- each deleted file, one line: its path and where its information is held (`file:line` per piece);
- each move, merge and link rewrite in full: from, to, and the text that moves or changes;
- each rewritten open ticket, by path.

Files kept unchanged are counted, not listed.
<!-- /shared -->
