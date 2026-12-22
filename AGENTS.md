# appxshell/skills

The App X Shell organization's conventions as Agent Skills: `skills/code/` (`codebase-*`) and `skills/org/`
(`appxshell-*`).

## Commands

- `make check`: every skill's format, layer, and links (`scripts/check_skills.py`), plus Markdown and JSON formatting.
  Reads only.
- `make fix`: formats Markdown and JSON in place.
- `make hooks`: once per clone, turns on `.githooks/pre-commit`, which fixes lint and formats staged files on every commit.

## Working here

- These skills follow themselves: pull requests only, English history, the rules in `skills/`.
- Rules live only in `CONTRIBUTING.md` of appxshell/.github. A skill links to the section it needs and never restates
  a rule; when you find one restated here, replace it with the link.
- Skill bodies are English. The README comes in English and Chinese.

## Constraints

- When changing a `codebase-*` skill, read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) first: layering, how a skill
  is written, and how changes from aningdev/skills are brought over.

## Where to read

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
