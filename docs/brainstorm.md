# brainstorm

For a hunch, not a plan. The agent acts as a co-author rather than an interviewer: it brings ideas of its own, builds on yours, and treats the current rules, ADRs, settings and code as material, not limits. When an idea breaks a rule it names the rule and keeps the idea.

## When to use it

You are circling a direction and cannot yet state the problem. Once you know what to build, use `/grill-with-docs` instead.

## The four steps

1. **Goal.** The agent asks what should be true once this works and why now. It also asks how big a change you have in mind, and whether you already hold a draft or a reason. It reads only enough of the repo to speak its language. Done when you agree with a one- or two-sentence goal.
2. **Diverge.** Several ideas per turn, from a small tweak to a bold rewrite, at least one that breaks a current rule. A running numbered idea list keeps ideas from dropping out. Done when ideas start to repeat or you say enough.
3. **Converge.** The ideas are grouped into a few directions and compared in one table (what it gives toward the goal, cost, risk, rules it breaks), with a recommendation. You pick one or two.
4. **Brainstorm note.** Written to `.scratch/<topic-slug>/brainstorm.md` (or `brainstorm-<topic-slug>.md` where there is no `.scratch/`): goal, chosen directions, other directions, parked ideas, rules the chosen direction breaks, open questions for grilling.

You may jump to a later step at any time. The brainstorm ends with the note and names the next step, `/grill-with-docs` on the chosen direction; it changes nothing else.
