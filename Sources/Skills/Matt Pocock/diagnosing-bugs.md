---
title: Matt Pocock - diagnosing-bugs
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - diagnosing-bugs

## Purpose and process

An evidence-first procedure for a named hard defect or performance regression,
not a general bottleneck audit. The [source](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/SKILL.md)
requires an already-exercised command that detects the exact symptom before
theorizing. Possible loops include tests, HTTP requests, replay, differential
execution, fuzzing, and bisection. Flaky failures need an increased, understood
reproduction rate rather than a pretended deterministic result.

After reproduction, minimize the case, rank three to five falsifiable explanations,
and show their predictions before probing. Instrument one variable at a time;
performance work starts with measurement. Convert the minimal case to a failing
regression test only at a seam that reaches the real failure pattern, fix it,
and rerun the original scenario. Missing testability is itself a finding.

Outputs include reproduction evidence, the supported cause, regression evidence
or a documented missing seam, and removal of tagged instrumentation. Tooling
depends on the chosen environment; only the last-resort human loop needs Bash.
The hypothesis checkpoint does not block when the user is absent, and no separate
fix-approval gate is specified. Environment access and production instrumentation
remain consequential actions.

## Supporting contexts

- [scripts/hitl-loop.template.sh](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh): Bash prompt/capture helpers print observations as key-value output; signing in belongs to a manual step, not captured credentials.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/diagnosing-bugs/agents/openai.yaml): interface metadata only.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/diagnosing-bugs.md): gates and reported overactivation. Its claim that redaction is absent is stale: the pinned core explicitly requires redaction.

## Reusable connections

[[Concepts/Software Engineering/Systematic debugging]] ·
[[Concepts/Software Engineering/Behavioral testing]] ·
[[Sources/Skills/Matt Pocock/retro]]

The source's numerical confidence rhetoric is not empirical proof.
