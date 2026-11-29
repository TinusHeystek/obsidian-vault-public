---
title: Matt Pocock - implement
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - implement

## Purpose and process

Build already-decided work from a specification or tickets. The concise
[core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement/SKILL.md)
fetches an explicit tracker reference, states its title, and asks when ambiguous.
It uses `tdd` where possible at pre-agreed seams, runs typechecking and focused
tests repeatedly, then a full suite, `code-review`, and a Git commit on the
current branch.

The workflow assumes that scope and intended behavior were settled upstream.
A small plan can remain in the current conversation; larger work is normally
one self-contained ticket per fresh session. Tracker references require access
to the configured tracker. Neither branch creation nor automatic ticket closure
is specified, and the core does not explicitly require resolving review findings.

Its final commit is an important autonomous side effect, not a harmless formatting
step. Concurrent sessions in one checkout share HEAD and index; worktrees reduce
that collision but still share some Git state. Another integration mismatch is
that the invoked reviewer compares committed HEAD while this driver reviews
before its final commit. A successful test run therefore does not establish that
the review actually saw pending changes.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement/agents/openai.yaml): interface description and explicit-only policy.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/implement.md): intended one-ticket rhythm, current-branch commitment, missing closure, shared-checkout hazards, and the review visibility mismatch.

## Reusable connections

[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Test-driven development]] ·
[[Sources/Skills/Matt Pocock/code-review]] ·
[[Sources/Skills/Matt Pocock/implement-spec]]

These are intended steps and reported limitations, not evidence of delivery correctness.
