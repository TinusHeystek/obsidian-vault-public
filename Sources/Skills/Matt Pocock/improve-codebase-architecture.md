---
title: Matt Pocock - improve-codebase-architecture
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/improve-codebase-architecture/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - improve-codebase-architecture

## Purpose and process

Survey architectural friction before selecting a refactor. The
[source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/improve-codebase-architecture/SKILL.md)
loads `codebase-design`, reads domain terminology and relevant ADRs, then scopes
exploration to a supplied concern or frequently changed areas in Git history.
A fresh explorer looks for shallow modules, scattered understanding, leaky seams,
and missing behavioral test surfaces.

It generates a visual candidate report before proposing interfaces: files,
friction, proposed deepening, testing benefit, recommendation strength, and
before/after diagrams. The user selects a candidate before `grilling` begins.
`domain-modeling` then persists terminology and qualifying rationale; optional
alternative interfaces use the design-it-twice pattern.

This is not a production-code refactoring driver. Nevertheless it writes and
opens an HTML report, can edit glossary/ADR files, and uses subagents. The report
is specified for an OS temporary location with platform-specific open commands.
Despite being called self-contained, its scaffold downloads Tailwind and Mermaid,
uses Mermaid's loose security setting, and therefore is not offline or wholly
dependency-free. Network policy and report-content trust require review.
Candidate badges express judgments, not demonstrated architectural payoff;
speculative findings need not become work.

## Supporting contexts

- [HTML-REPORT.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/improve-codebase-architecture/HTML-REPORT.md): CDN scaffold, static-report restrictions, legend, dependency badges, visual patterns, concise cards, and top recommendation.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/improve-codebase-architecture/agents/openai.yaml): display metadata and explicit-only invocation.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/improve-codebase-architecture.md): reported excessive interviewing and CDN failures; “no code changed” does not mean no documentation writes. Its named `Agent`/`Explore` tool restriction is stale relative to the current core's generic fresh-subagent request.

## Reusable connections

[[Concepts/Software Engineering/Deep modules]] ·
[[Concepts/Software Engineering/Architecture experiments]] ·
[[Concepts/Software Engineering/Strategic and tactical programming]]

The survey is a process proposal, not proof every candidate merits implementation.
