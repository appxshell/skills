.PHONY: check fix

# Read-only: skill format, layers, and links, then Markdown and JSON formatting.
check:
	uv run --quiet scripts/check_skills.py
	bunx oxfmt --check

# Rewrites files: formats Markdown and JSON.
fix:
	bunx oxfmt
