# Architecture

## Layers

- `skills/code/`: `codebase-*`, engineering conventions for every repository: nouns (`codebase-git`, `codebase-release`).
  They reference only each other, so each works with no other skill installed, and they already carry the
  organization's choices (pull requests only, English history, NSH, bilingual READMEs).
- `skills/org/`: `appxshell-*`, what only App X Shell has: names, brand, which repository holds what. May point to
  `codebase-*`; `codebase-*` never point back.
- No roles and no methodology skills: those are personal and stay in each person's own library.

## Writing a skill

- **Naming**: `<area>-<one noun>` (`codebase-verify`, `appxshell-project`), the prefix set by the layer.
- **`description`**: what it does. `Use when …`. `Not for …`, naming the sibling that does that instead.
- **Goals and principles, not fixed recipes**: the goal is the standard, the way is a recommendation. Leave out
  commands, flags, and config an agent knows or can derive. A repository that departs records why in its own
  `docs/ARCHITECTURE.md`; a few rules hold everywhere and say so (pull requests, English, sign-off).
- **Asking**: find facts yourself; bring the user only decisions that change the outcome, all at once, each with a
  recommended answer.
- **Facts about NSH** come from NSH's docs (nsh.dev) and its own `nsh` skill; a skill here points there rather than
  copying APIs, and says which of NSH's pages a fact came from.
- English, Markdown formatted by oxfmt.

## Relation to aningdev/skills

The `codebase-*` skills started as a copy of `skills/code/` in [aningdev/skills](https://github.com/aningdev/skills) at
`711861c` (2026-11-23), changed where the organization differs. Bringing a later upstream change over is a pull
request here that applies it by hand and notes the upstream commit; there is no automatic sync.

What changed from upstream:

- `codebase-git`: every change through a pull request, English for all history, branch names `<type>/<topic>`, a
  section on DCO sign-off, and the PR format mapped onto the organization's template.
- `codebase-setup`: an NSH row in the toolchain table and NSH pinning; README pairs, the social preview, `LICENSE` and
  `NOTICE`, and `CHANGELOG.md` among the files a project needs; `AGENTS.md` in English pointing here; the workflow-scope
  rule for CI files.
- `codebase-lang`: NSH TSX is not React; NSH's own skill applies there.
- `codebase-docs`: contributor docs are English only.
- `codebase-verify`: walking NSH apps on the platforms a change touches.
- `codebase-debug`: description in the `Use when` form.
- `codebase-release`: new.
- Left out: the eval cases (`evals/`), which need SkillEvaluator.
