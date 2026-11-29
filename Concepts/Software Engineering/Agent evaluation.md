---
title: Agent evaluation
aliases:
- skill-evaluation
- agent-evals
tags:
- software-engineering
- ai-assisted-development
- evaluation
visibility: public
publish: true
updated: 2026-11-29
---

# Agent evaluation

## Core idea

Evaluate an agent or customization using representative tasks and observable
outcomes. User feedback and repeatable evaluations provide different forms of
evidence; neither should be mistaken for universal proof.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]]
  at [1:21:30](https://www.youtube.com/watch?v=mU8WKII1gpk&t=4890s), he
  describes relying heavily on user feedback and reproducing reported issues.
  This is his maintenance practice, not evidence that formal evals lack value.
- **Complementary primary guidance:** Anthropic's
  [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
  recommends explicit tasks, multiple trials, suitable graders, and checking
  actual outcomes rather than an agent's success narrative.
- **Research synthesis:** A small repeatable case can catch a known regression
  cheaply, while real-world feedback reveals cases the test designer missed.
  Do not hide this distinction by merging the two approaches into one claim.

## Practical use

Start with the behavior a customization is intended to change. Check normal
operation and a few meaningful failure cases, recording environmental
assumptions and distinguishing deterministic checks from subjective judgments.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]
- **Related:** [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]]
