---
name: codebase-setup
description: Principles and recommended defaults for a project's engineering shell and for setting a repo up, covering toolchain (NSH apps included), the check, fix, and test entry points, hooks, CI, moving conventions into tools, the files a project needs, and what AGENTS.md holds, plus an evidence-based check of an existing repo. Use when starting a project, setting up or re-checking a repo, changing its stack, or touching scripts, tool config, hooks, or CI. Not for proving a change does what was agreed (codebase-verify).
---

# Codebase Setup

These are principles with recommended defaults, not a template to stamp out. The organization's fixed rules (the entry points, the files every repository has, pinning NSH, CI) are in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#code-and-checks); this skill is how to meet them well. Follow the principle every time; take the recommendation unless the project has a reason not to, and when it does, record the reason in `docs/ARCHITECTURE.md`.

Project choices come first. A project that already decided keeps its decision.

## Principles

- **Follow the language's own conventions.** Each ecosystem already has a standard layout, package manager, and toolchain. Use it rather than importing another ecosystem's habits.
- **A monorepo where it fits.** When one project has several parts that change together, such as an app and its website, or packages its apps share, keep them in one repository as workspace members: one lockfile, one `check`, and one pull request for a change that crosses them. A single app or library stays a single package, and parts with their own releases, owners, or permissions stay in their own repositories. Which product lives in which repository is a rule, in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#code-and-checks).
- **One tool per job, one config home.** One formatter, one linter, one type checker, one test runner, and their config in the project's main manifest or tool config file. No overlapping tools, and no stray per-tool config files when the main file can hold it.
- **Every file is formatted.** Code is formatted by its language's formatter. Docs and config (Markdown, JSON, YAML) are formatted too, by the same tool in every repo.
- **One entry point, three names.** Every project exposes `check`, `fix`, and `test`, whatever runs behind them. Their contract is in [CHECKS-AND-CI.md](references/CHECKS-AND-CI.md).
- **Start from the latest stable.** A new project or dependency takes the latest stable release of its language, toolchain, or package: it carries the most fixes, optimizations, and features. When you touch an outdated one, propose the upgrade, read its release notes for breaking changes, and run the checks after. Pre-releases only when asked.
- **Pin what installs.** One lockfile per repo, committed, and CI installs from it; the same goes for the NSH CLI.

## Recommended toolchains

| Language       | Recommended                                                              | Worth knowing                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **TypeScript** | Bun alone: `bun install`, `bun fmt`, `bun lint`, `bun check`, `bun test` | Built in since Bun 1.5, configured in `bunfig.toml`; no Node.js, so set `[run] bun = true` for programs that ask for `node`; don't stack vite-plus, tsc, eslint, oxlint, prettier, or biome on top. A script named `check`, `lint`, or `fmt` shadows the command, so scripts call `bun check --no-script`. Several packages are Bun workspaces: `workspace:*` between members, a catalog for the versions they share, `bun run --workspaces` or `--filter` to run their scripts. |
| **Python**     | uv + ruff + ty + pytest                                                  | Don't turn on fix-on-run in ruff config: it makes `check` rewrite source.                                                                                                                                                                                                                                                                                                                                                                                                        |
| **Rust**       | cargo + rustfmt + clippy                                                 | Clippy warnings fail `check`. Set `rust-version`, so the MSRV is a decision.                                                                                                                                                                                                                                                                                                                                                                                                     |
| **NSH app**    | the `nsh` CLI + Bun                                                      | TSX by default, Rust as nshm crates in `ext/`. `check` adds `nsh check` (types and NSH's own source checks), `test` runs `nsh test`. NSH's `nsh` skill covers its APIs.                                                                                                                                                                                                                                                                                                          |
| Docs & config  | `bun fmt`, in every project                                              | Markdown, JSON, YAML. It doesn't format `.astro` files.                                                                                                                                                                                                                                                                                                                                                                                                                          |

Entry points are `package.json` scripts in TypeScript and a `Makefile` elsewhere. A project mixing languages takes the toolchain of its main app, and the others join as members with their own conventions intact (Rust crates in a bun workspace stay a Cargo workspace).

## By scenario

Read the file for what you're doing:

- **Setting up a repo**, new or existing, or re-running setup: [SETTING-UP.md](references/SETTING-UP.md). What a project needs, what `AGENTS.md` holds, and the explore, propose, confirm, write flow.
- **Changing scripts, tool config, hooks, or CI**: [CHECKS-AND-CI.md](references/CHECKS-AND-CI.md). The entry points, the pre-commit hook, CI, and moving conventions into tools.
- **Checking an existing repo**: [CHECKING.md](references/CHECKING.md). An evidence-based audit, reported before anything changes.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer. Never assume silently.
