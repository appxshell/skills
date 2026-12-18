# appxshell/skills

[English](README.md) | 简体中文

![appxshell/skills](docs/social-preview.png)

App X Shell 每个仓库里"怎么把活干好"，写成 [Agent Skills](https://agentskills.io)，Claude Code、Codex、pi 以及其他
读取 Agent Skills 的 Agent 都能用。规范本身（PR、提交、语言、必备文件、发布、命名）只写在
[CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.zh.md) 一处；技能只链接过去，补充每个阶段怎么做好。

| 阶段        | 技能                | 管什么                                                       |
| ----------- | ------------------- | ------------------------------------------------------------ |
| 起步        | `codebase-setup`    | 工具链、`check`/`fix`/`test` 入口、CI、`AGENTS.md`           |
| 定义需求    | `codebase-docs`     | 术语、架构、功能目标和验收标准、决策记录                     |
| 设计        | `codebase-design`   | 深模块，接缝放在哪里                                         |
| 编码        | `codebase-lang`     | TypeScript、Rust、Python 里格式化和 lint 查不出的问题        |
| 验证        | `codebase-verify`   | 像用户一样走一遍每条验收标准，留下证据                       |
| 排错        | `codebase-debug`    | 先找到原因再修                                               |
| 评审        | `codebase-review`   | 对照规范、对照约定，分两条线评审                             |
| 交付        | `codebase-ship`     | 提交、PR、合并、CHANGELOG 和发布                             |
| App X Shell | `appxshell-project` | 改动该放哪个仓库、起名、品牌素材、给用户看的文字             |

技能会在对应阶段自己加载。`skills/code/` 是任何代码库都有的阶段，`skills/org/` 是 App X Shell 独有的部分。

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
