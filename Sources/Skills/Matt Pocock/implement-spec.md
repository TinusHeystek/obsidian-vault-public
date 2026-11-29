---
title: Matt Pocock - implement-spec
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement-spec/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - implement-spec

## Purpose and process

Orchestrate a specification's ticket graph onto one integration branch. The
[process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement-spec/SKILL.md)
reads blocking edges, optionally shares exploration notes through pointers, and
starts fresh implementers on the ready frontier. Each receives its own branch
and worktree, starts from the integration branch, uses `tdd`, and merges the
latest integration tip before reporting completion. A merger agent lands results.

After every ticket lands, one integration-wide `code-review` feeds all findings
to a fresh fix implementer. The run resolves work according to the tracker,
marks an optional draft PR ready, and removes implementer worktrees. A draft
PR is conditional on tracker conventions or an explicit request, and begins
only after the first merge.

Dependencies include configured issue tracking, useful blocking edges, Git
worktrees, subagent concurrency, and the two invoked engineering skills.
Consequential side effects include resets onto the intended base, merges,
tracker closure, optional publication, and worktree cleanup. Untracked fixtures
may be absent in worktrees. Shared interfaces still conflict, and tracker
closure may lag integration merges; compute readiness from actual landed work
rather than assuming every remote state is current.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement-spec/agents/openai.yaml): interface text and explicit-only invocation.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/implement-spec.md): graph scheduling, offline termination, delayed blocker closure, worktree fixture gaps, and potentially unbounded review/fix repetition.

## Reusable connections

[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Context engineering]] ·
[[Sources/Skills/Matt Pocock/to-tickets]]

Concurrency is a prescribed strategy, not proof of faster or safer implementation.
