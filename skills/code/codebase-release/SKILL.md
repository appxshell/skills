---
name: codebase-release
description: Goals and the appxshell practices for versions, the changelog, and releases, covering Semantic Versioning, CHANGELOG.md, release pull requests, tags, GitHub Releases, and how NSH apps number their builds. Use when a change needs a CHANGELOG line, when cutting or preparing a release, bumping a version, tagging, or writing release notes. Not for how commits and pull requests are written (codebase-git) or setting up CI (codebase-setup).
---

# Codebase Release

A release tells users and callers what they can now rely on. The goal: from a version number alone, anyone can tell whether upgrading may break them; from the changelog alone, what changed for them. The practices below are the appxshell defaults; a repository that needs another records why in `docs/ARCHITECTURE.md`.

## Versions

**Goal:** a version number is a promise about compatibility.

- **[Semantic Versioning](https://semver.org)**: `MAJOR.MINOR.PATCH`. A breaking change raises MAJOR, a new capability MINOR, a fix PATCH.
- **Start at `0.1.0`.** While MAJOR is 0, a MINOR release may break things, and its changelog says so under its own heading.
- **One version, one place to read it.** The version lives in the project's main manifest (`package.json`, `Cargo.toml`, `nsh.json`); every other copy is written from it, never edited by hand. A workspace either releases all members at one version or versions each on its own; `docs/ARCHITECTURE.md` says which.
- **Breaking** means anything a user, caller, or deployment relied on that now works differently: public API, CLI flags, config names and formats, file formats, schemas, environment variables, a minimum platform version.

## Changelog

**Goal:** users learn what changed for them without reading commits.

- `CHANGELOG.md` at the root, in the [Keep a Changelog](https://keepachangelog.com) format, in English, newest version first, with a `## Unreleased` section on top.
- **The change and its line land together.** A pull request that changes anything a user, caller, or deployment notices adds its line under `## Unreleased`, grouped as Added, Changed, Deprecated, Removed, Fixed, or Security. Refactors, tests, and CI changes get none.
- **Write for the reader of the release**, not the reviewer: what they can now do, or what now behaves differently, and for a breaking change what they must do. Link the pull request.
- Create the file with the first change worth a line, not before.

## Cutting a release

**Goal:** what was tested is exactly what ships, and the release can be found from its tag.

**A way that works:**

1. **A release pull request** moves `## Unreleased` under `## [X.Y.Z] - YYYY-MM-DD`, sets the version in the manifest, and changes nothing else. Its title is `chore(release): vX.Y.Z`.
2. **Merge it once CI is green.** The release is cut from `main`, never from a branch.
3. **Tag the merged commit** `vX.Y.Z` (annotated), and publish a GitHub Release from the tag whose notes are that CHANGELOG section. Pre-releases (`vX.Y.Z-beta.1`) are marked as pre-release.
4. **Build what ships from the tag**, in CI, and attach it to the Release. A tag is never moved or reused; a broken release is followed by a new one.

Publishing to a store, a registry, or a website reaches users and can't be taken back: do it only when the maintainer says so for that release.

## By kind of project

- **An NSH app**: [NSH-APPS.md](references/NSH-APPS.md). `version` and `build` in `nsh.json`, packaging per platform, store uploads, updates.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer: above all, whether a change is breaking and which version comes next. Never assume silently.
