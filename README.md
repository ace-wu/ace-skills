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

## Start here

1. Run `/setup-ace-skills` once per repo. It configures the issue tracker, triage labels and doc layout the engineering skills assume. Rerun it after updating the skills to bring those docs up to date.
2. Take an idea to working code:

   ```
   /grill-with-docs  →  /to-spec  →  /to-tickets  →  /implement
   settle the idea      write it up   split the work   build it, one round per session
   ```

   For work that fits one session, skip the last three: build with `/tdd` and close with `/code-review`.
3. Not sure which skill fits? Run `/ask-ace`.

## Skills

The plugin installs 31 skills. Those marked ⌨ run only when you type their name; the agent can also start the others by itself when they fit.

### New or rebuilt in ace skills

| Skill | What it does |
|---|---|
| `brainstorm` ⌨ | Explores a vague direction with you, then narrows it to one or two ([guide](docs/brainstorm.md)) |
| `grilling` | Interviews you about any plan or idea until its open decisions are settled |
| `implement` ⌨ | Builds a spec's tickets, one round per session ([guide](docs/implement.md)) |
| `issue-board` | Writes a script that lists your local tickets and what is ready now ([guide](docs/issue-board.md)) |
| `refresh-records` ⌨ | Brings old tickets, docs and decisions up to date, deleting only what you confirm |
| `weighing-user-ideas` | Makes the agent judge your ideas on evidence before agreeing |
| `wrapping-up` | Ends a phase of work with every decision and leftover written to files |
| `writing-for-users` | Makes the agent's messages and questions clear on their own |

### From `mattpocock/skills`

Some are adapted: [docs/upstreams.md](docs/upstreams.md) lists what differs. For what each one does, see [upstream's README](https://github.com/mattpocock/skills#readme) (there `ask-ace` is `ask-matt`, and `setup-ace-skills` is `setup-matt-pocock-skills`) or run `/ask-ace`.

- **Find your way**: `ask-ace` ⌨, `setup-ace-skills` ⌨
- **Plan**: `grill-with-docs` ⌨, `to-spec` ⌨, `to-tickets` ⌨, `wayfinder` ⌨, `prototype`, `research`, `to-questionnaire` ⌨
- **Build and review**: `tdd`, `code-review`, `diagnosing-bugs`, `pr`, `wizard`
- **Design and upkeep**: `codebase-design`, `domain-modeling`, `improve-codebase-architecture` ⌨, `triage` ⌨, `retro` ⌨
- **Communicate and learn**: `handoff` ⌨, `wait-what` ⌨, `teach` ⌨, `writing-for-agents`

`skills/trial/` holds skills still being tried out. The plugin does not install them, and they may change or disappear.

## Good to know

- Posts these skills make to an issue tracker carry no AI disclaimer; if your readers should know, add one line to your tracker doc.
- Records these skills write (tickets, docs, ADRs, the glossary) hold the current state only: a changed decision is rewritten in place, and a file whose information is outdated or already kept in its right place is deleted once you confirm the list. Earlier versions stay in git history. `teach`'s learning records are the exception: they keep each earlier understanding, marked superseded.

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
