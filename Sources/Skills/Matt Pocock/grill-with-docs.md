---
title: Matt Pocock - grill-with-docs
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/grill-with-docs/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - grill-with-docs

## Purpose and process

A deliberately thin composition of an interview primitive and active domain
modeling. The entire operational [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/grill-with-docs/SKILL.md)
loads `grilling` and `domain-modeling`; it does not contain a second interview
algorithm. Both dependencies must actually load. A fluent interview without
documentation may indicate that only half the composition ran.

The intended setting is a working repository and a design that can be clarified
within one session. Questions resolve the plan while domain modeling writes
agreed terminology inline and offers qualifying ADRs. It can also be aimed at
understanding an existing repository, not just a feature. Larger unresolved
efforts belong to `wayfinder`.

The expected durable output is narrower than a specification: pure vocabulary,
and only occasional costly, non-obvious trade-off decisions. Most agreed behavior
remains in the conversation. Preserve that context for synthesis into a spec;
do not assume a glossary captures numeric defaults, exclusions, or ordering
guarantees. Documentation writes are real side effects, but no initial tracker
or eager glossary scaffold is required. This is explicit-only invocation in
the shipped metadata, not an automatically running planning service.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/grill-with-docs/agents/openai.yaml): display text and prohibition on implicit invocation.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/grill-with-docs.md): stateful interview explanation, missing-writing failure modes, and the gap between glossary/ADRs and a full decision record.

## Reusable connections

[[Concepts/Software Engineering/Domain language and decision records]] ·
[[Concepts/Software Engineering/Specification-driven work]] ·
[[Sources/Skills/Matt Pocock/grilling]] ·
[[Sources/Skills/Matt Pocock/domain-modeling]]

This composition specifies intended behavior, not reliable execution in every harness.
