---
title: Matt Pocock - code-review
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/code-review/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - code-review

## Purpose and process

Separates conformity to repository standards from fidelity to the originating
specification. The [process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/code-review/SKILL.md)
resolves a supplied Git reference, rejects an empty comparison, locates standards
and requirements, and gives each axis a fresh parallel reviewer. Findings remain
under separate headings, with counts and a worst issue per axis rather than one
blended verdict.

Requirements are sought through commit-linked tracker issues, an explicit path,
matching specification files, then the user. Missing requirements produce a
declared skipped axis. Tracker fetching assumes configured access. Standards
include a twelve-smell Fowler baseline, but repository rules override it; smells
are labeled judgments, and tool-enforced rules are excluded.

The actual comparison is merge-base-to-HEAD: staged and working-tree changes
are invisible. This conflicts with `implement` reviewing before its final
commit unless interim commits exist. The website also reports recursive reviewer
delegation and unverified findings. Separate contexts reduce shared conversational
influence, but do not establish reviewer independence or correctness. No fixes,
merges, or publication are part of this review specification.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/code-review/agents/openai.yaml): interface label and summary only.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/code-review.md): explains scope, name collision with a built-in reviewer, recursion, and the uncommitted-diff limitation.

## Reusable connections

[[Concepts/Software Engineering/Risk-based review]] ·
[[Concepts/Software Engineering/Agent evaluation]] ·
[[Sources/Skills/Matt Pocock/implement]]

The source specifies a review procedure, not evidence that it detects every defect.
