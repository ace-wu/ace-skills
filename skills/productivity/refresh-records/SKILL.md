---
name: refresh-records
description: Bring a repo's records (tickets, docs, ADRs, the glossary) to their current state, folder by folder, deleting only what you confirm.
argument-hint: "A folder or file to refresh, or nothing for the largest folders"
disable-model-invocation: true
---

Records only grow unless something takes them out. This skill is the deep pass: it judges every file in a scope by [REFRESH-RULES.md](REFRESH-RULES.md) (verdict, evidence, right home, links), has a second agent check every deletion's evidence, and changes nothing before the user confirms the list. `wrapping-up` runs the light pass of the same rules on the files a phase touched.

Read REFRESH-RULES.md now; every step below applies it.

## 1. Plan

The **scope** is what the user named (a folder, a file, the whole repo). With none, it is the repo's record folders (the tracker's scratch area per feature, `docs/` and its subfolders, the glossary and instruction files as one group), largest by line count first, as many as fit this run.

<!-- shared: smart-zone-limit -->
The smart zone's limit is the value the repo's docs state (a line in `AGENTS.md`, e.g. `Smart zone: 200k`), else 150k tokens: a heuristic, not a measurement.
<!-- /shared -->

A folder costs this context about its summary list (step 4), not its files: subagents read the files. Take folders until the context used plus about 10k per folder would pass the limit.

Show the plan: each folder in order with its file and line counts, and the folders left for a later run. Run only after the user confirms or changes it.

Done when the user has confirmed a plan.

## 2. Judge, one subagent per folder

Start one subagent per folder, in parallel, each briefed by pointers: the folder, REFRESH-RULES.md's path, the repo's agent instructions and domain-docs doc. Each runs the reference search on its folder's files, judges every file, and returns, changing nothing:

- per file: each piece with its verdict and its `file:line` citation, and the file's verdict (delete, change, keep);
- each proposed move, merge, trim and link rewrite in full;
- each piece whose kind has no home, for the user.

Done when every folder has a returned judgement covering each of its files.

## 3. Re-check the evidence

For each folder, start a fresh subagent that has not seen the judgement's reasoning. Give it only the pieces judged outdated or held elsewhere: each piece's text and its citation. It opens each cited line and turns back to **keep** every piece whose citation does not state the same information; a file with any piece turned back is kept, its other changes still proposed. It reports what it turned back and why.

Done when each piece judged outdated or held elsewhere is confirmed or turned back.

## 4. Show the list

Show the list per folder, in the format REFRESH-RULES.md's last section gives, with what the re-check turned back. Ask the homeless kinds in the same batch. The user confirms, strikes items, or changes them.

Done when the user has answered for every folder.

## 5. Apply

Apply what the user confirmed: moves and merges first (so the information has its new home), then link rewrites, then deletions. Write the answer for each homeless kind into the repo's docs. Run the repo's checks for records (e.g. the tracker's board check), search once more for links to each deleted file, and commit by the repo's commit rules, one commit per folder.

Done when every confirmed item is applied, no link points to a deleted file, and the checks pass.

## 6. Hand back

Call the Skill tool with `wrapping-up`; the records this run refreshed skip its light pass, since step 4 already listed them. Its changes are the per-folder counts (files deleted, changed, kept) and the commits; its items for the user are the folders left for a later run, with the command to run them.
