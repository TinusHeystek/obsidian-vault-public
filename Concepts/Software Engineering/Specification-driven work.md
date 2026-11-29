---
title: Specification-driven work
aliases:
- spec-and-tickets
- dependency-aware-agent-work
tags:
- software-engineering
- ai-assisted-development
- planning
visibility: public
publish: true
updated: 2026-11-29
---

# Specification-driven work

## Core idea

Separate the intended outcome from its implementation plan. A specification
defines what success means; dependent tasks divide the work into bounded,
verifiable pieces.

## Evidence and limits

- The [[Sources/Videos/mU8WKII1gpk|Pocock interview]] at
  [25:18](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1518s) distinguishes
  small changes that can be implemented directly from larger work needing
  a spec and tickets.
- At [34:35](https://www.youtube.com/watch?v=mU8WKII1gpk&t=2075s), he describes
  fresh implementation contexts and parallel worktrees.
- **Documented behavior:** The original
  [Implement Spec skill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/implement-spec/SKILL.md)
  treats tickets as a dependency graph, uses an integration branch, and reviews
  the integrated result.
- **Research qualification:** Separate worktrees do not remove shared-interface
  conflicts, integration risk, or the need for final checks. Parallelism is
  useful only when ready tasks are sufficiently independent.

## Practical use

Reuse a project's existing planning method. Scale the documentation to the
change; do not make formal specifications or multiple agents prerequisites
for every small fix.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Strategic and tactical programming|Strategic and tactical programming]]
- **Related:** [[Concepts/Software Engineering/Context engineering|Context engineering]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
