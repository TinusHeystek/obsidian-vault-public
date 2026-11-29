---
title: Matt Pocock - ask-matt
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/ask-matt/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - ask-matt

## Purpose and process

A manually maintained router for this author's skill set, not discovery over
everything installed. It distinguishes an idea-to-delivery flow, incoming-work
on-ramps, maintenance, standalone helpers, and shared design vocabulary. The
expected output is a recommended next invocation and its decision points, not
execution of that workflow. Crucially, the [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/ask-matt/SKILL.md)
requires reading a recommended skill before asserting its behavior.

Small settled changes can go directly to implementation; multi-session builds
add specifications and dependency-bearing tickets. Runnable experiments detour
through prototypes. Incoming reports are different from already-prepared
tickets. Tracker-dependent routes need repository tracker configuration; this
router neither installs dependencies nor establishes that configuration.

Its context advice belongs at phase boundaries: first consider continuing,
then clearing irrelevant context, portable handoff, bounded delegation, and
finally compaction. These are heuristics, including the approximate context
budget, not measured guarantees. The website reports routing and visibility
failures; those reports are not independent effectiveness evidence.

## Supporting contexts

- [PHASE-BOUNDARIES.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/ask-matt/PHASE-BOUNDARIES.md): ordered context-retention decision tree; summaries trade detail for room and portability.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/ask-matt/agents/openai.yaml): display metadata and explicit-only invocation policy, not another workflow.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/ask-matt.md): flow explanation, reported failure modes, and historical names; actual skill files take precedence.

## Reusable connections

[[Concepts/Software Engineering/Context engineering]] ·
[[Concepts/Software Engineering/Specification-driven work]] ·
[[Sources/Skills/Matt Pocock/setup-matt-pocock-skills]]

This is a process specification, not proof that its routing improves outcomes.
