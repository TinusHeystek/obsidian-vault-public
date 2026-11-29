---
title: Matt Pocock - domain-modeling
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - domain-modeling

## Purpose and process

Actively refine a project's concepts while designing, rather than merely read
existing terminology. The [process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/SKILL.md)
challenges overloaded words, checks spoken claims against code, and uses concrete
edge cases to expose disagreement. Settled definitions are written immediately,
so the glossary is an output of the exchange rather than a retrospective summary.

The glossary contains project-specific definitions and rejected synonyms, never
implementation plans. A separate architecture decision record is offered only
when a choice is costly to reverse, surprising without its context, and based
on a real trade-off. This high threshold intentionally leaves many conversation
decisions outside both artifacts.

No initial scaffold or tracker is necessary. A root glossary suits a single
context; an existing glossary map directs writes to relevant context glossaries.
Directories and files appear lazily. Side effects are direct documentation
edits; loading this reference underneath an interview therefore matters.
It does not automatically search historical issue discussions or reconcile
an established alternative ADR convention. Its canonical vocabulary can help
human coordination but is not evidence that domain jargon improves model reasoning.

## Supporting contexts

- [GLOSSARY-FORMAT.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md): short definitions, rejected synonyms, relationships through referenced terms, and single-/multi-context layouts.
- [ADR-FORMAT.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/ADR-FORMAT.md): sequential decision files; minimal context-choice-reason prose and optional status, alternatives, consequences.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/agents/openai.yaml): interface metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/domain-modeling.md): glossary bloat, dependency-loading failures, and historical naming.

## Reusable connections

[[Concepts/Software Engineering/Domain language and decision records]] ·
[[Concepts/Software Engineering/Context engineering]] ·
[[Sources/Skills/Matt Pocock/grill-with-docs]]

The source specifies modeling practice, not verified semantic correctness.
