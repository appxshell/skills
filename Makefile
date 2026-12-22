.PHONY: check fix

# Read-only: skill format, layers, and links, that this repository uses the shared bunfig.toml, then formatting.
check:
	uv run --quiet scripts/check_skills.py
	cmp bunfig.toml skills/code/codebase-setup/assets/bunfig.toml
	bun fmt --check

# Rewrites files: formats Markdown and JSON.
fix:
	bun fmt
