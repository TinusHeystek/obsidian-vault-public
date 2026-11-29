---
title: Agent feedback loops
aliases:
- agent-environment-improvement
- trust-through-verification
tags:
- software-engineering
- ai-assisted-development
- verification
visibility: public
publish: true
updated: 2026-11-29
---

# Agent feedback loops

## Core idea

Give agents fast, observable feedback about their changes, and use recurring
failures to improve the environment in which subsequent work happens.

## Evidence and limits

- The [[Sources/Videos/mU8WKII1gpk|Pocock interview]] at
  [44:52](https://www.youtube.com/watch?v=mU8WKII1gpk&t=2692s) connects trust
  to types, runtime tests, linting, and execution-based evidence.
- **Documented behavior:** The original
  [Retro skill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/retro/SKILL.md)
  prefers deterministic checks for mechanical mistakes, checks existing
  guardrails first, and reserves written standards for judgment calls.
- **Research qualification:** Automated checks detect covered failure modes,
  not every possible defect. Passing checks do not prove that requirements,
  security, integrations, or production behavior are correct.

## Practical use

For each recurring failure, identify the cheapest durable prevention:
wire up an existing check, add a focused regression case, repair tool discovery,
or clarify a genuinely ambiguous rule. Keep the feedback fast enough to use.

## Pinned skill evidence

[[Sources/Skills/Matt Pocock/retro]]'s
[later pinned process](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/retro/SKILL.md)
starts from the actual session record and checks the existing lint/check/CI
entry points before proposing new enforcement. A silently disconnected or
broken check is a repair target, not a reason to duplicate the rule.
Mechanical violations become deterministic checks; genuine judgments remain
review standards. Proposed changes are not automatically installed.

[[Concepts/Software Engineering/Systematic debugging]] supplies a tighter local
loop: demonstrate the original failure, test predictions, and rerun the original
scenario after a fix. Neither feedback pattern makes uncovered failures impossible.
Retrospectives over one run can overfit, so verify and later prune their guardrails.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Strategic and tactical programming|Strategic and tactical programming]]
- **Related:** [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]]
- **Related:** [[Concepts/Software Engineering/Agent evaluation|Agent evaluation]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
- **Related:** [[Concepts/Software Engineering/Continuous integration and delivery|Continuous integration and delivery]]
