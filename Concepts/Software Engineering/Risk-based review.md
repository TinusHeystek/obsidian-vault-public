---
title: Risk-based review
aliases:
- merge-danger
- reversibility-and-blast-radius
tags:
- software-engineering
- ai-assisted-development
- review
- risk
visibility: public
publish: true
updated: 2026-11-29
---

# Risk-based review

## Core idea

Review the requested behavior and engineering standards separately, then
choose human scrutiny according to reversibility and the consequences of
failure, not simply the number of changed lines.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]],
  [37:22](https://www.youtube.com/watch?v=mU8WKII1gpk&t=2242s) describes spec
  and standards review; the original
  [Code Review skill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/code-review/SKILL.md)
  explicitly separates these axes.
- At [40:18](https://www.youtube.com/watch?v=mU8WKII1gpk&t=2418s), the review
  considers one-way versus two-way doors and blast radius. The original
  [PR skill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/pr/SKILL.md)
  requires a summary, evidence, and merge danger.
- **Boundary:** Pocock qualifies his lighter review practices as appropriate
  for personal software. They are not blanket permission to skip review in
  financial, medical, sensitive-data, or other high-consequence systems.
- **Research qualification:** Another agent review is not independent proof;
  reviewers may share the implementer's mistaken assumptions.

## Practical use

Require evidence of the outcome and inspect high-impact paths carefully.
Deleting data or notifying customers can be difficult to reverse even when
the corresponding code change is tiny.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Specification-driven work|Specification-driven work]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]
- **Related:** [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]]
- **Related:** [[Concepts/Software Engineering/Continuous integration and delivery|Continuous integration and delivery]]
