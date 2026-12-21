---
name: appxshell-project
description: How to work on App X Shell itself, deciding which repository a change belongs in, naming a new product, package, app id or site, making brand assets, and writing what users read, with the organization's rules linked rather than repeated. Use when working in any appxshell repository and naming something, adding a product, making an icon or social preview, writing user-facing text, or deciding where a change goes. Not for how to set up, build, verify, ship or release (the codebase-* skills).
---

# App X Shell Project

App X Shell is a family of native apps built with [NSH](https://nsh.dev), each a "shell" for an app people already use, plus the shared layers they stand on. The organization is `appxshell` on GitHub; the site is `xshell.app`.

The rules (which repository holds what, names, brand, languages, licenses) are in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#which-repository-holds-what) and its [Names and brand](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#names-and-brand) section, with the full naming rules in `brand/naming.md` of appxshell/xshell.app. Read them before acting; this skill is how to apply them.

## Where a change goes

- **Find the owner first.** Something two shells need belongs in `ui` (interface) or `link` (connectivity), not in each shell. Before building something shared, check NSH: windows, navigation, updates and system capabilities already come from it, and there is no shared app-skeleton layer.
- **When a change spans repositories**, open one pull request per repository, each linking the others, and say in each which must merge first.
- **A rule that changes for every repository** changes in CONTRIBUTING, in both its languages. Skills here change only when a link or a method does.
- **Interface rules** live in `ui`. Until they are written, follow the platform's own conventions and NSH's design guides (the `nsh-design-guides` skill from `longbridge/nsh`).

## Naming something new

1. **Read `brand/naming.md`** and check the name against existing products in `brand/products.json`, and against other companies' products and trademarks: "Xshell" is NetSarang's registered trademark, which is why the brand is App X Shell, always written in full. How others may use our names is in `TRADEMARKS.md` of appxshell/xshell.app.
2. **Propose the name and its `<id>`** to the maintainer with your recommendation; a name reaches users and app stores and is hard to take back.
3. **Once agreed, add the product to `brand/products.json`** first, then derive everything else from it: site, repository, package and app id from the `<id>`, colour and assets from the entry. A platform-layer piece that apps embed rather than install (`ui`, `link`) is not a product: it gets no entry, no product colour and no app icon, and follows the platform-layer section of `brand/naming.md` (`<id>.xshell`, `appxshell/<id>`, `xshell-<id>`).

## Brand assets

- **Generate, never draw.** Icons, logos and social previews come from the generators in `brand/tools/`, fed by `brand/tokens.json` and `brand/products.json`. A colour that isn't in those files isn't a brand colour.
- **A new social preview** (`docs/social-preview.png`) comes from `brand/tools/social.py`; check it at its real size before committing, and remind the maintainer to upload it in the repository's Settings, which only they can do.

## Writing what users read

- **Write both languages in the same change.** If you can write only one well, say so in the pull request rather than leaving the other stale.
- **Keep product names as they are**, in Chinese text too, and capitalised as the rules say.
- **Wherever DSH Shell is presented**, say it is built on DeepSeek Harness and is not an official DeepSeek product, and never use DeepSeek's name or logo as a mark.

## A product's website and docs

Where each part goes is in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#websites-documentation-and-agent-skills); how to write the reference and the agent skill is in `codebase-docs`.

- **The website answers three questions in order**: what it is, how to get it, how to use it. The user guide is written as the tasks people come to do, one page each, not as a tour of the screens.
- **The privacy note answers three questions plainly**: what leaves the device, where it goes (naming third parties, such as DeepSeek for DSH Shell), and what is kept and for how long. It changes in the same pull request as the behaviour it describes.
- **Link, don't copy.** The site links to the reference and to xshell.app's brand pages; a fact written twice drifts.
- **When a product's site goes live**, check that its entry in `brand/products.json` and its row on xshell.app link to it.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer: above all a new product name, a new colour, or which repository something belongs in. Never assume silently.
