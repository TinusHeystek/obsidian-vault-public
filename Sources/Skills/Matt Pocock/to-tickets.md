---
title: Matt Pocock - to-tickets
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - to-tickets

## Purpose and process

Convert a plan, spec, or existing conversation into independently verifiable
implementation slices with explicit blockers. The [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets/SKILL.md)
reads a supplied reference and its comments, explores when needed, and considers
prefactoring before drafting work. Each normal ticket spans the layers needed
for one demoable behavior and fits one fresh context window.

The user approves granularity, delivery, and actual dependencies before publication.
Tickets are then created blockers-first using native dependency relationships
where available, with textual blockers as fallback. Local tracking uses one
numbered file per ticket, not a shared ticket document. If an existing issue
supplies the work, tickets become its children; the Parent section is optional
and is not fabricated without a parent. The parent is not closed or modified.

Wide mechanical refactors are an explicit exception: expand compatibility,
migrate bounded batches, then contract after all migrations. Where intermediate
batches cannot remain green, the sequence shares an integration branch and
ends with explicit integration verification.

Tracker and label configuration are required. Publication and agent-ready labels
can trigger downstream automation, but this skill does not dispatch implementers.
Acceptance criteria still need falsifiability checks, and dependency edges do
not prove parallel changes avoid shared files or contracts.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-tickets/agents/openai.yaml): explicit-only invocation and display metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/to-tickets.md): expand-contract, over-decomposition, native-edge guidance, local ticket layout, and criteria that may already pass before implementation.

## Reusable connections

[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Continuous integration and delivery]] ·
[[Sources/Skills/Matt Pocock/implement-spec]]

The slicing rules are prescriptions, not validated productivity measurements.
