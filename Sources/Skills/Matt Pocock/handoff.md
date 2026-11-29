---
title: 'Matt Pocock - handoff'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/handoff/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - handoff

## Purpose and process

This user-invoked workflow produces a targeted conversation summary for a different agent. It preserves live intent, unresolved work, and suggested skills while linking existing specifications, decisions, issues, and diffs instead of duplicating them. Optional arguments identify the next session's focus. Sensitive information is to be redacted before writing.

The documentation distinguishes portability from ordinary compaction. Moving between hosts, directories, people, or parallel side tasks motivates a file; merely advancing a phase in the same environment generally does not. Unlike [[Sources/Skills/Matt Pocock/claude-handoff|claude-handoff]], this version does not launch a background process.

## Dependencies and limits

The prescribed output location is the operating system's temporary directory. That is source behavior, not a recommendation to override local storage rules. Such files and their referenced artifacts may disappear or be inaccessible to the destination. A portable summary still depends on readable linked artifacts and a compatible receiving host.

The summary is secondary evidence: assumptions can become false premises when phrased as verified facts. Review reasoning, uncertainties, redaction, and destination access before transfer. Writing or sharing a handoff remains subject to privacy approval.

Related idea: [[Concepts/Agent Design/Handoffs as context preservation|Handoffs as context preservation]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/handoff/SKILL.md): file production, references, redaction.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/handoff.md): portability, temporary-file loss, shell interpolation, and summary-review limits.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/handoff/agents/openai.yaml): display metadata and explicit-invocation policy.
