---
name: codebase-ship
description: How to take a change from the working tree to users, scoping it, committing it, opening and merging its pull request, and releasing it, with the organization's rules linked rather than repeated. Use when scoping a change, writing a commit message, naming a branch, titling or describing a PR, merging, or cutting a release. Not for reviewing a PR (codebase-review) or setting up CI (codebase-setup).
---

# Codebase Ship

History and releases are read by people who weren't there. The goal: from `git log` alone anyone can tell what changed and where, from a PR alone what was agreed and whether it was met, and from a version number whether upgrading may break them.

The rules (Conventional Commits, branch names, English, pull requests only, rebase merge, sign-off, SemVer, release notes, release steps) are in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#branches-commits-and-pull-requests) and its [Versions and releases](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#versions-and-releases) section. Follow them as written; this skill is how to do each step well.

## Scope the change

**Goal:** each step can be read and undone on its own, and each goal is accepted and merged as a whole, without more ceremony than it needs.

- **A commit is the smallest step that makes sense alone.** One concern, revertible by itself. It at least builds, so `git bisect` works; the full `check` has to pass where the branch merges.
- **Delete in the same commit.** The commit that brings in a replacement removes what it replaces: old code, files, flags, docs. No commented-out code, no `_v2`, `_old` or `_new` copies. When a migration really needs both for a while, say when the old one goes.
- **A branch delivers one agreed goal**, in the fewest commits it takes. Split it only when part of it is hard to undo (merge that part alone), when it would live long enough to drift from `main`, when the diff outgrows what a reviewer can judge accurately, or when several people or agents work on it at once. Never leave `main` half-done, and don't open a branch for a typo.

## Write the commit

- **The subject says what the behaviour now is** ("require close above EMA9 for hold"), not what you did ("update logic").
- **A body earns its place by explaining why**, when the subject can't. A breaking change tells callers what to do.
- **Never sign off for anyone.** A sign-off is a person's own statement: no `-s`, no `Signed-off-by:` you wrote, even when committing as them. When an outside contributor's commits lack one, ask them to add it (`git rebase --signoff`).

## Work in a worktree

**Goal:** changes in flight don't step on each other, and the main checkout stays clean.

- **One change, one worktree**, in the project's `.worktree/`: from the main checkout, `git worktree add .worktree/<topic> -b <branch>`. Agent tools trust per directory, so a worktree inside the trusted project opens without asking again. Keep `.worktree/` in `.gitignore`.
- **Don't nest.** Already in a worktree, work there; a new one still goes in the main checkout's `.worktree/`.
- **Start from a clean baseline**, so a later failure is yours and not inherited, and remove the worktree and branch after merging.

## Describe the pull request

**Goal:** a reviewer who never saw the conversation can check the diff against what was agreed, criterion by criterion.

Use the format in [PR-FORMAT.md](references/PR-FORMAT.md), with the acceptance criteria quoted verbatim and each marked with how it's accepted (the `codebase-verify` skill).

## Merge

Merge once CI is green and the maintainer has said so for this pull request. Red means not ready, never "unrelated" without evidence (the `codebase-debug` skill).

## Release

**Goal:** what was tested is exactly what ships, and users learn what changed for them without reading commits.

- **Decide what the change is to its users** before the version: does anything they relied on now work differently? That decides MAJOR, MINOR or PATCH. When unsure, it's a decision for the maintainer.
- **Title the pull request for the reader of the release**, not the reviewer: GitHub's generated release notes are the merged pull requests' titles, so the title is the one sentence users get. Say what they can now do or what now behaves differently (`feat(client): show recent sessions`, not `feat(client): add SessionList`). A pull request users won't notice still gets an honest title; its type (`refactor`, `ci`, `test`) tells readers to skip it.
- **Cut the release from `main`** with the release pull request the rules describe, then tag and publish from the merged commit with generated release notes. Read them before publishing: a vague title shows up there, and a breaking change needs its upgrade steps added by hand. A broken release is followed by a new one, never by moving the tag.
- **Publishing reaches users and can't be taken back**: ask the maintainer for each release.
- **An NSH app**: [NSH-RELEASES.md](references/NSH-RELEASES.md) for `version` and `build`, packaging per platform, store uploads and updates.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer: above all whether a change is breaking, and whether to merge or publish. Never assume silently.
