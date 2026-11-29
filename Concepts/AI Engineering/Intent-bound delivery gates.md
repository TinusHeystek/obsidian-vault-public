---
title: Intent-bound delivery gates
aliases: []
tags:
  - ai-engineering
  - validation
  - delivery
visibility: public
publish: true
---

# Intent-bound delivery gates

## Idea

Bind validation to an explicit intended outcome and a particular change revision.
Separate local implementation from the authority to publish it. A useful gate
records what was reviewed, what evidence exists, what was skipped, and which
revision is actually being sent onward.

## Evidence and limits

[[Sources/Repositories/Kun Chen/no-mistakes|no-mistakes]] embodies this through
an explicit Git gate, worktree execution, ordered validation phases, approval
findings, and guarded publication. Its
[CI repair code](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/internal/pipeline/steps/ci_fix.go)
distinguishes a repair that continues reviewed history from one needing renewed review.

The [[Sources/Videos/iQyg-KypKAA|workflow video]] at
[30:19](https://www.youtube.com/watch?v=iQyg-KypKAA&t=1819s) connects
validation evidence to the author's intent. This motivates a design; it does not
prove that a gate catches every defect.

## Practical implications

- Carry the user's requirements, exclusions, and decisions, not only a diff summary.
- Keep evidence associated with its revision; changed code may invalidate earlier evidence.
- Distinguish passed, inconclusive, explicitly skipped, and failed checks.
- Make publishing and irreversible changes separate authority boundaries.
- Treat worktree isolation and model review as mechanisms, not universal safety guarantees.

## Connections

- [[Maps/Kun Chen AI Engineering|Kun Chen AI engineering]]
- [[Concepts/AI Engineering/Vision-guided decision boundaries|Vision-guided decision boundaries]]
- [[Concepts/Software Engineering/Behavioral testing|Existing knowledge: behavioral testing]]
- [[Concepts/Software Engineering/Agent evaluation|Existing knowledge: agent evaluation]]
