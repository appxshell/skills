# appxshell/skills

English | [简体中文](README.zh.md)

![appxshell/skills](docs/social-preview.png)

How to do the work in every App X Shell repository, as [Agent Skills](https://agentskills.io) for Claude Code, Codex,
pi, and any agent that reads them. The rules themselves (pull requests, commits, languages, files, releases, names) are
written once, in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md); these skills link to them and add how to do each stage well.

| Stage        | Skill               | What it helps with                                                       |
| ------------ | ------------------- | ------------------------------------------------------------------------ |
| Start        | `codebase-setup`    | Toolchain, the `check`/`fix`/`test` entry points, CI, `AGENTS.md`        |
| Define       | `codebase-docs`     | Terms, architecture, a feature's goal and acceptance criteria, decisions |
| Design       | `codebase-design`   | Deep modules and where their seams go                                    |
| Build        | `codebase-lang`     | What formatters and linters won't catch in TypeScript, Rust and Python   |
| Verify       | `codebase-verify`   | Walking each acceptance criterion as its user would, with evidence       |
| Debug        | `codebase-debug`    | Finding the cause of a failure before fixing it                          |
| Review       | `codebase-review`   | Checking a change against the conventions and against what was agreed   |
| Ship         | `codebase-ship`     | Commits, the pull request, merging, the changelog and releases           |
| App X Shell  | `appxshell-project` | Which repository a change belongs in, naming, brand assets, user text   |

Each skill loads on its own when its stage comes up. `skills/code/` holds the stages any codebase has; `skills/org/`
holds what only App X Shell has.

## Install

```sh
npx skills add appxshell/skills
npx skills add longbridge/nsh    # NSH's coding and design guides, which these skills point to
```

Every appxshell repository's `AGENTS.md` names these skills, so an agent working there knows to load them.

## Develop

```sh
make check   # checks every skill's format, layer, and links; formats Markdown and JSON
make fix     # formats Markdown and JSON in place
```

How the skills are layered and written is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Acknowledgements

The `codebase-*` skills are adapted from [aningdev/skills](https://github.com/aningdev/skills) (MIT), which in turn
borrowed from these projects. Thank you to their authors.

- [mattpocock/skills](https://github.com/mattpocock/skills) (MIT)
- [obra/superpowers](https://github.com/obra/superpowers) (MIT)
- [tw93/Waza](https://github.com/tw93/Waza) (MIT)
- [agentskills/agentskills](https://github.com/agentskills/agentskills) (Apache-2.0)
- [huacnlee/noop](https://github.com/huacnlee/noop)

## License

Apache-2.0. The App X Shell name and logo are not licensed under it; see [NOTICE](NOTICE).
