---
title: Matt Pocock - wayfinder
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wayfinder/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - wayfinder

## Purpose and process

Plan an effort whose destination is nameable but whose route exceeds one session.
The [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wayfinder/SKILL.md)
charts decision tickets, not implementation slices. A low-resolution map links
resolved answers and separates questions not yet sharp enough to ticket from
work deliberately outside the destination.

Charting uses `grilling` and `domain-modeling` to establish destination and breadth.
It creates children first, then wires real identifiers and blockers. Research
tickets launch parallel `research` agents; prototypes invoke `prototype`; ordinary
decisions use live interviews. Tasks only belong when prerequisite action unlocks
a decision. Later sessions claim a ready ticket before work, resolve it, record
an answer, update the map, and graduate newly precise questions.

The default is one non-research resolution per session and planning without
production delivery. The Notes field can override execution scope, a weak boundary
if an agent grants itself that exemption. Charted research explicitly commits
and pushes separate evidence branches without PRs; other side effects include
tracker creation, assignment, closure, and ticket deletion or revision.

Tracker-specific map operations normally come from setup, but the core both
requests setup and supplies a local fallback when configuration is absent.
Native edges and claims aid coordination but are not transactional locking
or a guarantee against concurrent decisions drifting.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wayfinder/agents/openai.yaml): interface metadata and explicit-only invocation.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/wayfinder.md): map semantics, scope drift, premature execution, and handoff through `to-spec` rather than treating closed decision tickets as a build plan.

## Reusable connections

[[Concepts/Software Engineering/Decision mapping]] ·
[[Concepts/Software Engineering/Specification-driven work]] ·
[[Sources/Skills/Matt Pocock/prototype]] ·
[[Sources/Skills/Matt Pocock/research]]

This is an adaptive planning prescription, not evidence that large maps outperform smaller increments.
