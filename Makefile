.PHONY: check fix hooks

# Read-only: skill format, layers, and links, that this repository uses the shared bunfig.toml and hook, then formatting.
check:
	uv run --quiet scripts/check_skills.py
	cmp bunfig.toml skills/code/codebase-setup/assets/bunfig.toml
	cmp .githooks/pre-commit skills/code/codebase-setup/assets/pre-commit
	bun fmt --check

# Rewrites files: formats Markdown and JSON.
fix:
	bun fmt

# Fixes lint and formats staged files on every commit, once per clone.
hooks:
	git config core.hooksPath .githooks
