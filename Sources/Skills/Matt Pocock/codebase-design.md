---
title: Matt Pocock - codebase-design
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - codebase-design

## Purpose and process

A shared architectural vocabulary rather than an autonomous refactoring driver.
Its [core reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/SKILL.md)
defines depth as useful behavior per interface burden, not implementation size.
An interface includes ordering, errors, invariants, configuration, and performance,
not merely types. Modules are scale-independent; filesystem layout alone does
not establish encapsulation.

The deletion thought experiment asks whether an abstraction genuinely shelters
callers from complexity. Tests observe the interface; private implementation seams
need not become public. Dependency variation should justify an adapter seam,
rather than introducing indirection speculatively.

Optional supporting procedures classify dependencies and compare substantially
different interfaces. The latter requires parallel fresh-context agents and
project glossary vocabulary, and returns designs, usage, hidden responsibilities,
adapter strategies, and an opinionated comparison. The reference itself installs
no enforcement, writes no required artifact, and sets no standalone exploration
budget. Following its deepening guidance could replace old tests; that is a
consequential proposed design action, not permission to delete coverage blindly.
Harness metadata does not guarantee support for parallel design agents.

## Supporting contexts

- [DEEPENING.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/DEEPENING.md): in-process, local substitutes, owned remote services, and external services imply different test adapters; proposes replacing superseded shallow tests.
- [DESIGN-IT-TWICE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/DESIGN-IT-TWICE.md): three or more independently constrained designs, compared on depth, locality, and seam placement.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/agents/openai.yaml): display metadata only.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/codebase-design.md): distinguishes vocabulary from drivers and discusses enforcement and runaway exploration. Its claim that the design procedure names Claude Code's `Agent` tool is stale relative to the generic subagent wording in this pinned supporting file.

## Reusable connections

[[Concepts/Software Engineering/Deep modules]] ·
[[Concepts/Software Engineering/Architecture experiments]] ·
[[Concepts/Software Engineering/Behavioral testing]]

These are design prescriptions, not validated performance claims.
