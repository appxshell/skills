---
name: codebase-design
description: How to design deep modules, with the vocabulary to talk about them. Use when designing or improving a module's interface, looking for deepening opportunities, deciding where a seam goes, making code more testable or AI-navigable, or when another skill needs the deep-module vocabulary. Not for project-wide layout or layering conventions (codebase-docs).
---

# Codebase Design

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. The aim is leverage for callers, locality for maintainers, and testability for everyone.

## Words

Use these exactly, so a design can be discussed without drift:

- **Module**: anything with an interface and an implementation, at any scale: a function, a class, a package, a slice across tiers. Not "unit", "component" or "service".
- **Interface**: everything a caller must know to use it correctly: types, but also invariants, ordering, error modes, required config and performance. Not "API" or "signature", which name only the types.
- **Depth**: how much behaviour a caller (or test) can use per unit of interface it has to learn. Deep means a lot behind a little; shallow means the interface is nearly as complex as what it hides. Depth is leverage, not a ratio of lines.
- **Seam** (Michael Feathers): where behaviour can change without editing in place; where an interface lives. Not "boundary", which collides with DDD's bounded context.
- **Adapter**: something that fills a seam. A role, not a size: a large Postgres repository and a tiny in-memory fake are both adapters.
- **Leverage** is what callers get from depth; **locality** is what maintainers get: change, bugs and knowledge in one place.

## Principles

- **Depth belongs to the interface.** Inside, a deep module can be many small swappable parts with seams of their own; callers never see them.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through; if it reappears across callers, it earned its place.
- **The interface is the test surface.** Callers and tests cross the same seam. Wanting to test past the interface means the module is the wrong shape.
- **One adapter is a hypothetical seam, two make it real.** Don't add a seam until something actually varies across it.
- **Accept dependencies, return results.** A module given its collaborators and returning values instead of mutating its inputs is testable without tricks; fewer methods and parameters mean fewer tests and simpler setup.
- **Reuse before you build.** List what already covers it, the upstream library's own concepts and modules already in the codebase, build only the gap, and name things the way upstream does.

## Finding what to deepen

Start where it hurts:

1. **Find the hot spots**: files that change most often, and files that change together.
2. **Walk them fresh**, with a reader who has no stake in the code (a fresh sub-agent, or a separate pass of your own), looking for pass-throughs, interfaces as complex as their implementations, and one concern leaking across modules.
3. **List the candidates**, each with what it would deepen, the leverage and locality it buys, and a before/after Mermaid diagram.
4. **Let the user pick one**, with your recommendation, and settle its open decisions before changing anything.
5. **Write down what's settled**: conventions in `docs/ARCHITECTURE.md` (the `codebase-docs` skill), and acceptance criteria for the change like any other.

**Done when:** the user has picked a candidate and its conventions are written down.

## Going deeper

- **Deepening a cluster given its dependencies**: [DEEPENING.md](references/DEEPENING.md), on dependency categories, seam discipline, and replacing rather than layering tests.
- **Trying several interfaces**: [DESIGN-IT-TWICE.md](references/DESIGN-IT-TWICE.md), parallel sub-agents designing it radically differently, compared on depth, locality and seam placement.

## Asking the user

Find facts yourself. Bring the user only the decisions that change the outcome, all at once, each with your recommended answer. Never assume silently.
