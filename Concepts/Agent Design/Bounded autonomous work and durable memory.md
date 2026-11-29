---
title: Bounded autonomous work and durable memory
aliases: []
tags: [agent-design, autonomy, memory]
visibility: public
publish: true
---

# Bounded autonomous work and durable memory

## Focused idea

Separate bounded execution from durable knowledge and human authority. A worker can finish a defined attempt while records preserve what happened and a later human decision triggers new work. Memory is useful only when its provenance and age remain visible.

## Evidence and limits

The beta [[Sources/Skills/Matt Pocock/software-factory|software-factory]] defines disposable runs, durable external state, capped retries, deduplication, and staged triggers in its [design vocabulary](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/SKILL.md).

The beta [[Sources/Skills/Matt Pocock/chief-of-staff|chief-of-staff]] proposes a [dated wiki](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/chief-of-staff/SKILL.md): query before briefing, cite source artifacts, date assertions, and mark superseded claims. Both are excluded draft workflows, not validated architectures. A wiki can persist errors as easily as knowledge.

## Practical implications

Name scope, completion, retry limits, duplicate-work prevention, and where humans re-enter. Keep durable claims distinct from disposable scratch state. Review memory for sensitive preferences, stale conclusions, and unsupported assertions.

[[Sources/Skills/Matt Pocock/loop-me|Loop me]] suggests preparing a decision-ready brief before a checkpoint, but delaying interruption must never delay required approval. Publication, purchases, and permission changes remain independent boundaries.

The frozen [[Sources/Skills/Matt Pocock/git-guardrails-claude-code|Git hook example]] illustrates a limited safeguard: text-pattern hooks are not sandboxes. Tool restrictions, environment isolation, review, and authorization must not be conflated.
