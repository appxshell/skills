---
name: appxshell-project
description: The App X Shell organization's own rules on top of the codebase-* skills, covering product names and brand, which repository holds what, the languages of history and docs, licensing notices, and where shared decisions live. Use when working in any appxshell repository, naming a product, package, app id, site, or asset, writing text users will read, or deciding which repository a change belongs in. Not for how to commit, set up, verify, or release (the codebase-* skills).
---

# App X Shell Project

App X Shell is a family of native apps built with [NSH](https://nsh.dev), each a "shell" for an app people already use, plus the shared layers they stand on. The organization is `appxshell` on GitHub; the site is `xshell.app`. These rules hold in every appxshell repository and sit on top of the `codebase-*` skills, which already carry the organization's choices on git, setup, docs, verification, and releases.

## Which repository holds what

| Repository   | What it holds                                                                 |
| ------------ | ----------------------------------------------------------------------------- |
| `.github`    | The organization profile, `CONTRIBUTING`, `SECURITY`, issue and PR templates   |
| `xshell.app` | The website, the roadmap, and the brand rules and assets in `brand/`          |
| `ui`         | ui.xshell: the shared interface components and their per-platform styles      |
| `link-shell` | Link Shell: device-to-device connections, the shared connectivity layer       |
| `dsh-shell`  | DSH Shell: the native client for DeepSeek Harness                             |
| `skills`     | These skills, the agent form of `CONTRIBUTING`                                |

- **A change goes where its owner is.** Something two shells need belongs in `ui` (interface) or `link-shell` (connectivity), not copied into each shell. Window management, navigation, updates, and system capabilities come from NSH itself; there is no shared app-skeleton layer.
- **A rule that changes for every repository** changes in `.github`'s `CONTRIBUTING` and in these skills, in matching pull requests.
- **Interface rules** live in `ui`. Until they are written, follow the platform's own conventions and NSH's design guides (the `nsh-design-guides` skill from `longbridge/nsh`).

## Names

The full rules are in `brand/naming.md` of `xshell.app`; read it before naming anything new. The ones that come up most:

- **The parent brand** is App X Shell, shortened to X Shell after its first mention. Never "Xshell", "XShell", or "AppXShell": Xshell is another company's product.
- **Products** are `<Name> Shell`, one word and a capitalised "Shell": Link Shell, Browser Shell. An abbreviation is all capitals: DSH Shell. Command names stay as the command spells them (`dsh web`).
- **Identifiers** use the lowercase `<id>` (letters and digits): site `<id>.xshell.app`, repository `appxshell/<id>-shell`, package `@appxshell/<id>`, app id `app.xshell.<id>`.
- **ui.xshell** is a library, not a shell: no "Shell" in its name.
- **Product names are never translated**, in Chinese text too.
- **DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product.** Say so wherever DSH Shell is presented, and never use "DeepSeek Harness" or DeepSeek's logo as a product name or mark.

## Brand

- Colours, logos, app icons, and social previews come from `brand/` in `xshell.app`: `brand/tokens.json` and `brand/products.json` are the source, and `brand/tools/` generates the assets. Never redraw a mark by hand or pick a product colour outside `products.json`.
- A new shell gets its entry in `products.json` first, then its assets from the generator.
- Each repository's `docs/social-preview.png` is made with `brand/tools/social.py`.

## Languages

- **English** for code, comments, commit messages, branch names, pull requests, reviews, `AGENTS.md`, and everything in `docs/`.
- **English and Simplified Chinese** for what users read: every README is `README.md` plus `README.zh.md`, linked to each other under the title and changed together; websites serve English at `/` and Chinese at `/zh/`. If you can write only one side, say so in the pull request rather than leaving a stale copy.
- Reply to a person in the language they write in.

## License and notices

- Code and docs are Apache-2.0. Every repository has `LICENSE` and a `NOTICE` saying the App X Shell name and logo are not licensed under Apache-2.0.
- Code adapted from elsewhere keeps its license and attribution: note it in `NOTICE` or beside the code, and never paste in code whose license isn't compatible with Apache-2.0.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer: above all a new product name, a new colour, or which repository something belongs in. Never assume silently.
