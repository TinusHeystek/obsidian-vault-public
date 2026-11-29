---
title: Matt Pocock - to-spec
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-spec/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - to-spec

## Purpose and process

Synthesize a settled conversation and codebase understanding into a specification;
do not conduct another requirements interview. The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-spec/SKILL.md)
allows repository exploration, requires glossary vocabulary and respect for ADRs,
then asks the user to confirm the proposed test seams. This narrow seam checkpoint
is different from reopening product decisions.

The spec covers the user's problem and solution, user stories, implementation
and testing decisions, exclusions, and additional notes. It favors existing,
high-level seams and as few as practicable. Implementation prose normally avoids
fragile paths and code; a prototype-derived state machine, reducer, schema, or
type shape may be retained when it expresses a decision more precisely.

Configured tracker and triage vocabulary are hard dependencies. The output is
published to that tracker and marked `ready-for-agent`; local Markdown is an
available tracker representation. This is a real write, potentially public,
and automated queue consumers may mistake the parent specification for a single
implementation job.

The website frames the cost as justified mainly for multi-session work.
No automatic overlapping-issue search, ADR linking, or later synchronization
is specified. A dense spec can still omit or invent decisions, so preserve
the originating conversation and inspect its seams and exclusions.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/to-spec/agents/openai.yaml): interface metadata and explicit-only invocation.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/to-spec.md): synthesis-only boundary, parent-queue hazard, large-spec retrieval limits, and weaker fit for story-shaped architectural work.

## Reusable connections

[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Behavioral testing]] ·
[[Sources/Skills/Matt Pocock/to-tickets]]

This is a specification-writing process, not proof the resulting requirements are complete.
