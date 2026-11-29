---
title: Matt Pocock - pr
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/pr/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - pr

## Purpose and process

A pull-request-body format, not a branch-pushing or PR-opening workflow.
The [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/pr/SKILL.md)
asks for a compact visual summary, concrete before/after evidence, and a merge-risk
assessment. It chooses the smallest useful representation: algorithm sketch,
call tree, UI structure, file tree, Mermaid interaction, or a shaped diff.
Domain terminology comes from the repository glossary when present.

Evidence should show an observable change rather than merely assert success:
screenshots suit visual behavior; execution output or a particular failing/passing
case suits other work. Merge danger states reversibility and the scope of
possible harm. Rolling back source code does not itself reverse delivered
notifications, destructive writes, or external effects.

No invoked-skill or tracker setup dependency is specified for formatting a body.
Rendering capabilities vary: Mermaid is not rendered by every terminal or
viewer. The format does not automatically reconcile a repository's existing
PR template, process subsequent review comments, or update stale descriptions.
Its risk call is an author's assessment to challenge, not a safety certification.
Writing a public description can expose evidence or sensitive details even though
this reference itself performs no publication.

## Supporting contexts

- [CREDITS.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/pr/CREDITS.md): attributes visual-summary ideas to Dex Horthy/`show-me`; attribution is not a runtime dependency.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/pr/agents/openai.yaml): interface metadata only.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/pr.md): boundaries, template collisions, evidence selection, and why reversibility needs human scrutiny.

## Reusable connections

[[Concepts/Software Engineering/Risk-based review]] ·
[[Sources/Skills/Matt Pocock/code-review]]

This source prescribes communication, not proof a described change is safe.
