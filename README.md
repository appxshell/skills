# appxshell/skills

English | [简体中文](README.zh.md)

![appxshell/skills](docs/social-preview.png)

The conventions of every App X Shell repository, as [Agent Skills](https://agentskills.io) for Claude Code, Codex, pi,
and any agent that reads them. The same rules for people are in
[CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md).

| Layer          | What's in it                                                                                                                                                         |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `skills/code/` | How every repository is built and changed: `codebase-setup`, `codebase-docs`, `codebase-design`, `codebase-lang`, `codebase-verify`, `codebase-debug`, `codebase-git`, `codebase-review`, `codebase-release` |
| `skills/org/`  | What only App X Shell has: `appxshell-project` (names and brand, which repository holds what, languages, notices)                                                    |

Each skill loads on its own when the work calls for it: `codebase-git` when you commit or open a pull request,
`codebase-release` when you cut a release, `appxshell-project` when you name something or write text users read.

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
