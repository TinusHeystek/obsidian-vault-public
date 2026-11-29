---
title: Issue triage
aliases: [agent-ready-briefs, incoming-work-triage]
tags: [software-engineering, issue-tracking, requirements]
visibility: public
publish: true
---

# Issue triage

## Core idea

Separate evaluating an incoming request from implementing it. A useful triage
result states what was verified, which decision remains human, and what observable
outcome would make further work complete.

## Evidence and limits

[[Sources/Skills/Matt Pocock/triage]] specifies one category and one state per
item, full discussion review, concept-level redundancy and prior-rejection
checks, verification, then a maintainer-directed outcome. Its
[brief guidance](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/AGENT-BRIEF.md)
prefers behavioral contracts, important interfaces, independently verifiable
criteria, and exclusions over fragile file/line instructions.

The [rejection reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/OUT-OF-SCOPE.md)
groups durable enhancement rejections by concept, not issue. Already-built
functionality must not enter that rejection store. Similarity triggers human
reconsideration, not an irrevocable veto.

These rules do not prove accurate classification. Five readiness states cannot
express every blocked, deferred, implemented, or verification-pending situation.
Labels are a coordination representation, not evidence that a job is safe to
start.

## Practical implications

Use listing for selection, not as a substitute for reading comments. Distinguish
failed reproduction from insufficient information. Verify contributor code only
in an appropriate trust boundary: the
[triage process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/SKILL.md)
can check out and execute a PR.

Keep prepared implementation tickets out of repeated intake triage. Publish
clear AI disclosure and inspect labels, comments, and closures before they
trigger autonomous workers. Tracker adapters and role names belong in local
configuration, not duplicated into every workflow.

## Connections

[[Concepts/Software Engineering/Systematic debugging]] ·
[[Concepts/Software Engineering/Specification-driven work]] ·
[[Concepts/Software Engineering/Domain language and decision records]] ·
[[Sources/Skills/Matt Pocock/setup-matt-pocock-skills]]
