# Reference Format

The reference is what a project offers to code and to people who script it, written down once: one file per unit (a component, a module, a command, a configuration file, a message of a protocol). The agent skill for using the project is generated from it, so the reference is the only place a name, a type or a default is written by hand. Where these files go, and which projects have them, is in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md#websites-documentation-and-agent-skills).

## A unit's file

```md
# {Unit}

{One line: its status, and what it is built on, if anything.}

## Usage

{What it is for, in a sentence or two, in the words a user would search with.}

Search terms: {the other names people use for it}.

## When not to use

| Need                                         | Use instead                 |
| -------------------------------------------- | --------------------------- |
| {A need this unit looks right for but isn't} | {The unit that is, and why} |

## API

### {Props | Functions | Commands | Options | Fields | Messages}

| Name     | Type     | Default     | Description                                   |
| -------- | -------- | ----------- | --------------------------------------------- |
| `{name}` | `{type}` | `{default}` | {What it does, and what it does at the edges} |

## Examples

{The smallest example that works, then one for each common case, each runnable as written.}

## {Design sections: how it is built, states, limits, decisions}
```

The first four sections are for someone using the unit and are copied into the agent skill. Everything after them is for someone changing it, and is only linked.

## The index

`docs/reference/README.md` lists every unit in one table: its name linking to its file, what it is for (with search terms), and what it is not for. Agents choose from this table, so the "not for" column matters as much as the first.

## The agent skill

- **`SKILL.md` is written by hand** and short: when the skill applies (how to detect a project that uses this one), the rules agents most often get wrong, each with the right way, and how to verify the result. It links to its references rather than repeating them.
- **`references/` is generated**: one file per unit with its first four sections, `components.md` (or the like) from the index, and links rewritten so they resolve inside the installed skill, with links to anything else pointing at the repository. Each starts with a comment naming its source and the command that regenerates it.
- **`llms.txt`** for the website comes from the same generator: one line per reference with its index description.
- **The generator runs in `fix`, and `check` compares** its output with the files on disk, so a reference change that wasn't regenerated fails CI.

## Rules

- **Never invent an API.** A name in an example or a skill rule is one the reference defines; when it isn't, the reference changes first.
- **Tables, not prose, for the API.** One row per name, with its type and default, so it can be checked against the code and read by tools.
- **Check what can be checked.** Where the language allows it, a test reads the exports and fails on any public name the reference doesn't document, or documents but doesn't export.
- **Examples run.** An example that can't be run as written is fixed or removed, not left as a sketch.
- **Write for choosing.** Usage and When not to use come first because most readers, agents above all, come to pick the right unit.
