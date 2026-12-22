# Architecture

## Rules and methods

- **Rules live in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md)**, written once, in English and Chinese: anything every repository must do
  the same way (pull requests, commit format, languages, required files, versions, names). Where a tool can enforce
  one, it goes into the pull request template or CI instead.
- **Skills hold methods**: how to do a stage of the work well. A skill links to the CONTRIBUTING section it relies on
  and never restates the rule, so a rule changes in one place. The test: if a sentence would be wrong after a rule
  change, it belongs in CONTRIBUTING.

## Layers

- `skills/code/`: `codebase-*`, one skill per stage any codebase goes through: setup, docs, design, lang, verify,
  debug, review, ship. They reference only each other and CONTRIBUTING, so each works with no other skill installed.
- `skills/org/`: `appxshell-*`, what only App X Shell has: where a change goes, naming, brand assets. May point to
  `codebase-*`; `codebase-*` never point back.
- No roles and no personal methodology: those stay in each person's own library.

## Writing a skill

- **Naming**: `<area>-<one word>` (`codebase-verify`, `appxshell-project`), the prefix set by the layer.
- **`description`**: what it does. `Use when …`. `Not for …`, naming the sibling that does that instead.
- **Goals and principles, not fixed recipes**: the goal is the standard, the way is a recommendation. Leave out
  commands, flags, and config an agent knows or can derive. A repository that departs records why in its own
  `docs/ARCHITECTURE.md`; the rules that hold everywhere are in CONTRIBUTING, not here.
- **Asking**: find facts yourself; bring the user only decisions that change the outcome, all at once, each with a
  recommended answer.
- **Facts about NSH** come from NSH's docs (nsh.dev) and its own `nsh` skill; a skill here points there rather than
  copying APIs, and says which of NSH's pages a fact came from.
- English, Markdown formatted by `bun fmt`.

## Relation to aningdev/skills

The `codebase-*` skills started as a copy of `skills/code/` in [aningdev/skills](https://github.com/aningdev/skills) at
`711861c` (2026-11-23), changed where the organization differs. Bringing a later upstream change over is a pull
request here that applies it by hand and notes the upstream commit; there is no automatic sync.

What changed from upstream:

- Rules moved out to CONTRIBUTING; each skill links to the section it relies on.
- `codebase-git` and a new release skill merged into `codebase-ship`, covering commit to release; the NSH release facts
  are in its `references/NSH-RELEASES.md`.
- `codebase-design`: the same principles in half the length (no diagrams, no separate relationships section).
- `codebase-setup`: Bun alone instead of Bun with vite-plus and Node.js, a monorepo as a choice where it fits, an NSH row in the toolchain table; `AGENTS.md` points to CONTRIBUTING instead of restating rules.
- `codebase-lang`: NSH TSX is not React; NSH's own skill applies there.
- `codebase-verify`: walking NSH apps on the platforms a change touches.
- `codebase-debug`: description in the `Use when` form.
- Left out: the eval cases (`evals/`), which need SkillEvaluator.
