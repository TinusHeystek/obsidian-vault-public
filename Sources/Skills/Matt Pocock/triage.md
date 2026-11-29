---
title: Matt Pocock - triage
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - triage

## Purpose and process

Turn incoming reports into evaluated, actionable work rather than re-triage
already-prepared implementation tickets. The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/SKILL.md)
assigns exactly one category and one state, flags conflicting states, and waits
for maintainer direction after recommending an outcome.

It reads the full report and discussion, searches for existing behavior and
prior rejection by concept, verifies a bug or attached change, and uses `grilling`
plus `domain-modeling` when clarification is necessary. Outcomes include a
durable brief, specific reporter questions, or closure with reasons.
Already-implemented requests are not rejected-feature knowledge.

Tracker operations and role mappings must be configured. External PR discovery
is opt-in, although an explicitly named PR can be evaluated regardless of author.
PR verification entails checking out and running contributor code, an important
trust boundary. Other side effects include labels, public comments, closure,
glossary/ADR edits, and rejection records; posted comments/issues require AI
disclosure. State overrides confirm intended actions but skip the full interview.

Five states do not model every blocked, deferred, or completed workflow. A readiness
label is not itself proof a runner should start. The website's missing-label
complaint is stale relative to setup's current state-label creation step.

## Supporting contexts

- [AGENT-BRIEF.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/AGENT-BRIEF.md): current/desired behavior, interfaces, verifiable criteria, exclusions; a PR brief describes remaining work, not a fresh implementation.
- [OUT-OF-SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/OUT-OF-SCOPE.md): durable enhancement rejections grouped by concept; reconsideration is a human choice, not automatic denial.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/triage/agents/openai.yaml): explicit-only metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/triage.md): workflow boundaries and reported bulk-context/state gaps.
- [Repository label mapping](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/agents/triage-labels.md): this upstream repository's mapping and scope pointer, not a universal adopter policy.

## Reusable connections

[[Concepts/Software Engineering/Issue triage]] ·
[[Concepts/Software Engineering/Systematic debugging]] ·
[[Sources/Skills/Matt Pocock/setup-matt-pocock-skills]]

The state machine specifies intended handling, not correct classification by itself.
