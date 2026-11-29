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

## Pinned skill evidence

[[Sources/Skills/Matt Pocock/to-spec]] now
[synthesizes existing decisions without another interview](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-spec/SKILL.md),
while retaining a specific checkpoint to agree test seams. Its parent
`ready-for-agent` label can inadvertently queue a whole spec for implementation.

[[Sources/Skills/Matt Pocock/to-tickets]] cuts
[demoable vertical slices with real blocking edges](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets/SKILL.md).
Parentage is optional, not invented when the input is just a conversation.
Wide refactors may need expand-contract instead of independently green slices.
The frontier is readiness, not list order.

[[Sources/Skills/Matt Pocock/implement-spec]] integrates that graph, but remote
issue closure can lag merged work. [[Sources/Skills/Matt Pocock/implement]]
commits on the current branch without specifying ticket closure. Coordination
must account for actual completion rather than infer it from a successful run.

**Historical context:** the pinned
[merge-conflict page](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/resolving-merge-conflicts.md)
is explicitly archived, not a twenty-first engineering skill. Its reusable
principle is to recover both sides' intent from commits/issues and validate
the integrated behavior. Its former “always finish, never abort” prescription
is not permission to force a merge that should not happen.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Strategic and tactical programming|Strategic and tactical programming]]
- **Related:** [[Concepts/Software Engineering/Context engineering|Context engineering]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
