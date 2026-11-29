---
title: Context engineering
aliases:
- context-management
- context-budget
tags:
- software-engineering
- ai-assisted-development
- context
visibility: public
publish: true
updated: 2026-11-29
---

# Context engineering

## Core idea

Select and organize the information an agent needs for its current decision.
The advertised context-window capacity is not a guarantee of equally reliable
reasoning over every part of a long session.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]],
  [25:51](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1551s) introduces his
  "smart zone" and "dumb zone" framing.
- **Primary engineering guidance:** Anthropic describes context degradation,
  selective retrieval, and high-signal information in
  [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).
  This supports context curation, not one universal failure threshold.
- **Personal heuristics:** Pocock's approximately 150k-token comfort limit and
  medium-effort preference at
  [30:00](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1800s) are not
  comparative benchmark results. Appropriate limits depend on model and task.

## Practical use

Keep tasks bounded, retrieve relevant files rather than entire repositories,
and preserve decisions in linked artifacts for later sessions. Improve code
navigability before assuming repository size alone is the problem.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Specification-driven work|Specification-driven work]]
- **Related:** [[Concepts/Software Engineering/Domain language and decision records|Domain language and decision records]]
- **Related:** [[Concepts/Software Engineering/Deep modules|Deep modules]]
