---
title: Matt Pocock - retro
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/retro/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - retro

## Purpose and process

Learn from a coding session by proposing improvements to the agent's environment,
not rewriting the delivered feature. The [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/retro/SKILL.md)
loads `writing-for-agents`, reads the specified session's primary record or the
current session, and presents improvement candidates by severity.

Categories include navigation, checks, review standards, oversized steering files,
expensive tools, ineffective instructions, and missing information access. It
first inspects existing commands and CI: an already-written but disconnected
check is a wiring problem, not an invitation to duplicate it. Mechanical mistakes
belong in deterministic enforcement; judgment calls belong in reviewer-facing
standards. The reference favors sparse global steering and pointers to relevant
documents.

The expected immediate output is proposals grounded in particular session
events. It does not automatically install hooks or authorize additional service
access. Session-log availability and the writing reference are dependencies;
the privacy implications of reading or quoting logs remain the adopter's
responsibility. A retrospective over one difficult run can overfit that run,
and proposed checks can block good changes. Existing rules need later pruning;
the procedure does not provide a longitudinal audit of their usefulness.
Suggested environment repairs still need ordinary validation and approval.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/retro/agents/openai.yaml): explicit-only invocation and interface metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/retro.md): clarifies proposal-only behavior, current-session versus log-based review, generic-advice risk, and absent check-pruning feedback.

## Reusable connections

[[Concepts/Software Engineering/Agent feedback loops]] ·
[[Concepts/Software Engineering/Continuous integration and delivery]] ·
[[Sources/Skills/Matt Pocock/writing-for-agents]] ·
[[Sources/Skills/Matt Pocock/code-review]]

This is a learning procedure, not evidence that every additional guardrail helps.
