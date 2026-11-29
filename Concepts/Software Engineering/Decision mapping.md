---
title: Decision mapping
aliases: [planning-frontier, decision-ticket-map]
tags: [software-engineering, planning, decision-making]
visibility: public
publish: true
---

# Decision mapping

## Core idea

For a genuinely uncertain multi-session effort, track questions and their
dependencies separately from implementation work. The map indexes what is known,
what can be decided next, what is still too vague to formulate, and what is
deliberately excluded.

## Evidence and limits

[[Sources/Skills/Matt Pocock/wayfinder]] supplies the
[pinned process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wayfinder/SKILL.md):
name a destination, chart precise questions as child tickets, claim an open
unblocked question before working, and keep each answer in its ticket with
only a gist and pointer in the map.

A question can be precise but blocked; vagueness, not inability to answer now,
puts it in the unformulated section. Out-of-scope work is different again:
it does not automatically graduate as the route becomes clearer.

This is a planning prescription, not proof that exhaustive upfront maps help.
Charting too far ahead can lock in assumptions, and separate sessions can
make inconsistent decisions. An assignee-based claim is not an atomic lock.
The source's editable execution exemption is especially weak as an authority
boundary: an agent-authored note cannot grant permission to deploy or mutate
production.

## Practical implications

Keep the destination bounded. Choose research for missing facts, prototypes
for experiential questions, live interviews for judgment, and prerequisite
tasks only to unlock decisions. Do not have the agent impersonate the human
side of a decision.

After uncertainty clears, synthesize linked decisions into buildable requirements
before slicing implementation tickets. A map of closed questions is not itself
a delivery backlog. Small, already-understood work should skip this overhead.

## Connections

[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Architecture experiments]] ·
[[Concepts/Software Engineering/Context engineering]] ·
[[Sources/Skills/Matt Pocock/to-spec]]
