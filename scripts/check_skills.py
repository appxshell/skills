#!/usr/bin/env python3
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

"""Check every skill in skills/ against the Agent Skills format and this repository's rules (docs/ARCHITECTURE.md).

Checks the frontmatter (only the spec's fields, a name that matches the folder, a description in the
"What. Use when ... Not for ..." form), the layer a skill sits in, and that every relative link resolves.
Reads only; prints ✓ or ✗ lines and exits 1 on any problem.

Usage:
    uv run scripts/check_skills.py
    make check
"""

import re
import sys
from pathlib import Path

LAYERS = {"code": "codebase-", "org": "appxshell-"}
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def frontmatter(text: str) -> dict[str, str] | None:
    """Return the top-level keys of a SKILL.md frontmatter block, or None when there is none."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if line and not line.startswith((" ", "\t", "#")) and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip("'\"")
    return fields


def skill_problems(skill: Path) -> list[str]:
    """Return what is wrong with one skill folder."""
    text = (skill / "SKILL.md").read_text()
    fields = frontmatter(text)
    if fields is None:
        return ["SKILL.md has no `---` frontmatter block"]
    problems = [f"unknown frontmatter field `{k}`" for k in fields if k not in FIELDS]
    name, description = fields.get("name", ""), fields.get("description", "")
    if name != skill.name:
        problems.append(f"name `{name}` doesn't match the folder `{skill.name}`")
    if not NAME.match(name) or len(name) > 64:
        problems.append("name must be lowercase words joined by hyphens, at most 64 characters")
    prefix = LAYERS.get(skill.parent.name)
    if prefix is None:
        problems.append(f"layer `{skill.parent.name}` isn't one of {sorted(LAYERS)}")
    elif not name.startswith(prefix):
        problems.append(f"a skill in `{skill.parent.name}/` is named `{prefix}<noun>`")
    if not description or len(description) > 1024:
        problems.append("description is missing or longer than 1024 characters")
    elif "Use when" not in description or "Not for" not in description:
        problems.append("description lacks `Use when …` or `Not for …`")
    for doc in sorted(skill.rglob("*.md")):
        for target in LINK.findall(doc.read_text()):
            if "://" not in target and not (doc.parent / target).exists():
                problems.append(f"{doc.relative_to(skill)}: broken link `{target}`")
    return problems


def main() -> int:
    """Check every skill and print a summary."""
    skills = sorted(p.parent for p in Path("skills").glob("*/*/SKILL.md"))
    failed = 0
    for skill in skills:
        if problems := skill_problems(skill):
            failed += 1
            print(f"✗ {skill}", file=sys.stderr)
            for problem in problems:
                print(f"    {problem}", file=sys.stderr)
    stray = [p for p in Path("skills").glob("*/*") if p.is_dir() and not (p / "SKILL.md").exists()]
    for folder in stray:
        failed += 1
        print(f"✗ {folder}: a folder without SKILL.md", file=sys.stderr)
    print(f"✓ {len(skills) - failed}/{len(skills)} skills valid")
    return 1 if failed else 0


if __name__ == "__main__":
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)
    sys.exit(main())
