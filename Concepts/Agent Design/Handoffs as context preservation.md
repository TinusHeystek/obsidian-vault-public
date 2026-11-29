---
title: Handoffs as context preservation
aliases: []
tags: [agent-design, context, collaboration]
visibility: public
publish: true
---

# Handoffs as context preservation

## Focused idea

A handoff preserves the intent needed for work to travel. It should carry unresolved reasoning and next actions while pointing to stable artifacts for settled detail. It is not necessarily better compression than continuing or compacting a session.

## Evidence and limits

[[Sources/Skills/Matt Pocock/handoff|Handoff]] describes targeted summaries, artifact references, suggested skills, and redaction in its [primary instructions](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/handoff/SKILL.md). Its documentation distinguishes moving across hosts, repositories, colleagues, or side tasks from merely changing phases.

The beta [[Sources/Skills/Matt Pocock/claude-handoff|Claude handoff]] adds [immediate background launch](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/claude-handoff/SKILL.md). That draft requires a specific CLI and shell environment; it is not a universal host feature or a validated recommendation.

## Practical implications

Distinguish verified facts, assumptions, failures, and next decisions. Preserve the “why,” not just a checklist of changes. Review redaction and destination access before transfer. Check that linked artifacts will still exist and are readable by the recipient.

Upstream's temporary-directory prescription is fragile and does not override local storage rules. Choose an authorized location appropriate to the needed lifetime. Writing a brief, transmitting it, and starting another agent are separate actions with separate approval and cost implications.

Related: [[Concepts/Software Engineering/Context engineering|Context engineering]].
