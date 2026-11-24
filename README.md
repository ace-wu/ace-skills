# Ace skills

Agent skills for real engineering: grilling an idea, turning it into a spec and tickets, building the tickets round by round, test-driven development, code review and domain modelling. They are written from [`mattpocock/skills`](https://github.com/mattpocock/skills) (see [docs/upstreams.md](docs/upstreams.md)) and shipped as one plugin, `ace-skills`, in the marketplace `ace-wu`.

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

28 skills in two groups, laid out as upstream lays them out.

- `skills/engineering/`: `ask-ace`, `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `implement`, `improve-codebase-architecture`, `issue-board`, `pr`, `prototype`, `research`, `retro`, `setup-ace-skills`, `tdd`, `to-spec`, `to-tickets`, `triage`, `wayfinder`, `wizard`
- `skills/productivity/`: `brainstorm`, `grill-me`, `grilling`, `handoff`, `teach`, `to-questionnaire`, `wait-what`, `writing-for-agents`

Run `/ask-ace` to find the skill that fits what you are doing, and `/setup-ace-skills` once per repo to configure the issue tracker, triage labels and doc layout the engineering skills assume.

Guides exist only for the skills whose upstream guide does not apply:

- [implement](docs/implement.md)
- [brainstorm](docs/brainstorm.md)
- [issue-board](docs/issue-board.md)

## What ace skills aims for

- Keep context light
- Keep sessions isolated
- Use the user's language
- Prepare decisions before asking
- Script work with one right answer
- Verify before claiming

[docs/upstreams.md](docs/upstreams.md) says where the skills differ from the upstream they come from.

## License

MIT. Copyright is held by Ace Wu and Matt Pocock; see [LICENSE](LICENSE).
