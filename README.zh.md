# appxshell/skills

[English](README.md) | 简体中文

![appxshell/skills](docs/social-preview.png)

App X Shell 所有仓库共用的规范，写成 [Agent Skills](https://agentskills.io)，Claude Code、Codex、pi 以及其他读取
Agent Skills 的 Agent 都能用。同一套规则给人看的版本在
[CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.zh.md)。

| 层             | 内容                                                                                                                                                         |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `skills/code/` | 每个仓库怎么搭、怎么改：`codebase-setup`、`codebase-docs`、`codebase-design`、`codebase-lang`、`codebase-verify`、`codebase-debug`、`codebase-git`、`codebase-review`、`codebase-release` |
| `skills/org/`  | App X Shell 独有的规则：`appxshell-project`（名称和品牌、哪个仓库放什么、语言、许可声明）                                                                   |

技能会在用得上时自己加载：提交或开 PR 时是 `codebase-git`，发布时是 `codebase-release`，给东西起名或写给用户看的
文字时是 `appxshell-project`。

## 安装

```sh
npx skills add appxshell/skills
npx skills add longbridge/nsh    # NSH 的编码和设计指南，这些技能会引用它
```

appxshell 每个仓库的 `AGENTS.md` 都写明了这套技能，Agent 进到仓库就知道要加载。

## 开发

```sh
make check   # 检查每个技能的格式、所在层和链接；检查 Markdown 和 JSON 的格式
make fix     # 原地格式化 Markdown 和 JSON
```

技能怎么分层、怎么写，见 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)（英文）。

## 致谢

`codebase-*` 技能改编自 [aningdev/skills](https://github.com/aningdev/skills)（MIT），它又借鉴了下面这些项目。
感谢它们的作者。

- [mattpocock/skills](https://github.com/mattpocock/skills)（MIT）
- [obra/superpowers](https://github.com/obra/superpowers)（MIT）
- [tw93/Waza](https://github.com/tw93/Waza)（MIT）
- [agentskills/agentskills](https://github.com/agentskills/agentskills)（Apache-2.0）
- [huacnlee/noop](https://github.com/huacnlee/noop)

## 许可

Apache-2.0。App X Shell 的名称和标志不在授权范围内，见 [NOTICE](NOTICE)。
