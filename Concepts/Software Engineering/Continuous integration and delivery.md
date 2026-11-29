---
title: Continuous integration and delivery
aliases:
- ci-cd
- deterministic-delivery-automation
tags:
- software-engineering
- software-delivery
- automation
visibility: public
publish: true
updated: 2026-11-29
---

# Continuous integration and delivery

## Core idea

Prefer established, repeatable automation for routine build, verification,
and deployment steps instead of asking an agent to improvise those steps
again on every release.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]]
  at [1:24:15](https://www.youtube.com/watch?v=mU8WKII1gpk&t=5055s), he
  describes repository-triggered deployment and argues for deterministic
  automation where it is available.
- **Speaker preference:** Managed hosting and managed PostgreSQL are suggested
  at [1:14:11](https://www.youtube.com/watch?v=mU8WKII1gpk&t=4451s) as
  approachable options, not universal infrastructure requirements.
- **Research qualification:** A repeatable pipeline can repeat a mistake.
  Infrastructure, permissions, rollback plans, and consequential release
  approvals still require appropriate design and review.

## Practical use

Have the agent help establish and repair delivery automation rather than
repeatedly performing manual releases. Reuse the project's existing pipeline
and retain approval gates appropriate to the release risk.

## Pinned skill evidence

[[Sources/Skills/Matt Pocock/to-tickets]] describes an
[expand-contract exception](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets/SKILL.md)
for wide refactors: add compatibility, migrate bounded caller batches, then
remove the old form after every migration. If batches cannot remain green
independently, explicitly concentrate that promise at integration verification
rather than pretending each ticket is releasable.

[[Sources/Skills/Matt Pocock/wizard]] covers a different boundary:
[human-only setup](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wizard/SKILL.md)
can be encoded as stages with value destinations and confirmations. The generated
script can change dotenv files and remote CI secrets/variables. Static validation
does not authorize those mutations or prove a migration reversible.

## Connections

- **Broader:** [[Maps/Software Engineering|Software engineering]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
