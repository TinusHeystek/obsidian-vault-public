---
title: Matt Pocock - research
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/research/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - research

## Purpose and process

Delegate a bounded factual question to a fresh background reader while the
main session continues. The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/research/SKILL.md)
requires primary sources such as official documentation, source code, specifications,
or first-party APIs, and a single Markdown findings file with claim-level
citations. The reader follows the repository's existing notes convention, or
chooses and reports a sensible location.

The output supplies facts for design and planning; it does not decide the trade-off
for the user. Background-agent support and source access are practical dependencies,
but no separate researched skill or issue tracker is required by this core.
Writing a local findings file is its direct persistent side effect; it does not
instruct a commit or publication.

Important omissions are a reading budget, a stopping test, an allowlist of trusted
origins, automatic reuse, and a prohibition on recursively delegating the same
research. The website reports duplicate nested research runs. Citations make
claims inspectable, not automatically true, and primary sources may still be
incomplete or self-interested. Scope the question, identify version/time assumptions,
and link the result into the decision that needs it rather than treating an
unreferenced file as durable knowledge.

## Supporting contexts

- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/research/agents/openai.yaml): display metadata only.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/research.md): recursive delegation reports, stale-note risk, missing stopping criteria, and `wayfinder`'s separate branch-preservation convention. Its advice against committing findings is commentary, not a rule in the core.

## Reusable connections

[[Concepts/Software Engineering/Context engineering]] ·
[[Concepts/Software Engineering/Agent evaluation]] ·
[[Sources/Skills/Matt Pocock/wayfinder]]

This specifies evidence collection, not verified research quality or a trust guarantee.
