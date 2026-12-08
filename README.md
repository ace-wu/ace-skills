# Ace skills

Agent skills for real engineering: grilling an idea, turning it into a spec and tickets, building the tickets round by round, test-driven development, code review and domain modelling. They are written from [`mattpocock/skills`](https://github.com/mattpocock/skills) (see [docs/upstreams.md](docs/upstreams.md)) and shipped as one plugin, `ace-skills`, in the marketplace `ace-wu`.

This repo is human-led and AI-generated.

## Install

Pick one skill set per agent: if you already use `mattpocock-skills`, uninstall it first, because both sets define skills with the same names (`/implement`, `/tdd`, ...) and installing both gives you every skill twice.

### Claude Code

```
/plugin marketplace add ace-wu/ace-skills
/plugin install ace-skills@ace-wu
```

### Codex

```
codex plugin marketplace add ace-wu/ace-skills
codex plugin add ace-skills@ace-wu
```

Codex reads the same `.claude-plugin/` manifests as Claude Code. To install from a clone on your machine, pass its path instead: `codex plugin marketplace add ~/path/to/ace-skills`. `codex plugin list` should then show `ace-skills@ace-wu` as installed and enabled.

## Skills

31 skills in two groups, laid out as upstream lays them out.

- `skills/engineering/`: `ask-ace`, `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `implement`, `improve-codebase-architecture`, `issue-board`, `pr`, `prototype`, `research`, `retro`, `setup-ace-skills`, `tdd`, `to-spec`, `to-tickets`, `triage`, `wayfinder`, `wizard`
- `skills/productivity/`: `brainstorm`, `grilling`, `handoff`, `refresh-records`, `teach`, `to-questionnaire`, `wait-what`, `weighing-user-ideas`, `wrapping-up`, `writing-for-agents`, `writing-for-users`

Run `/ask-ace` to find the skill that fits what you are doing, and `/setup-ace-skills` once per repo to configure the issue tracker, triage labels and doc layout the engineering skills assume; rerun it after updating the skills to bring those docs up to date.

Guides exist only for the skills whose upstream guide does not apply:

- [implement](docs/implement.md)
- [brainstorm](docs/brainstorm.md)
- [issue-board](docs/issue-board.md)

Posts these skills make to an issue tracker carry no AI disclaimer; if your readers should know, add one line to your tracker doc.

Records these skills write (tickets, docs, ADRs, the glossary) hold the current state only: a changed decision is rewritten in place, and a file whose information is outdated or already kept in its right place is deleted once you confirm the list. Earlier versions stay in git history. `teach`'s learning records are the exception: they keep each earlier understanding, marked superseded.

## What ace skills aims for

- Keep context light
- Keep sessions isolated
- Use the user's language
- Write messages that stand alone
- Prepare decisions before asking
- Settle related topics while the user has them in mind
- Judge every idea on its evidence, the user's too
- Script work with one right answer
- Verify before claiming

[docs/upstreams.md](docs/upstreams.md) says where the skills differ from the upstream they come from.

## License

MIT. Copyright is held by Ace Wu and Matt Pocock; see [LICENSE](LICENSE).
