---
title: Architecture experiments
aliases: [design-experiments, design-it-twice]
tags: [software-engineering, software-design, prototyping]
visibility: public
publish: true
---

# Architecture experiments

## Core idea

When a design question cannot be settled confidently in prose, compare
meaningfully different interfaces or build a bounded demonstration that exposes
the uncertainty. Evaluate an answer to a stated question, not the polish of a demo.

## Evidence and limits

[[Sources/Skills/Matt Pocock/codebase-design]] includes a
[parallel-design procedure](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/codebase-design/DESIGN-IT-TWICE.md):
hold constraints constant while varying priorities such as minimal surface,
flexibility, and common-caller convenience. Compare contracts, invariants,
error modes, hidden complexity, adapter strategy, and trade-offs.

[[Sources/Skills/Matt Pocock/prototype]] instead raises the fidelity of a single
question through runnable code. Its
[logic branch](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/LOGIC.md)
separates pure state logic from a shareable HTML shell;
its [UI branch](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/UI.md)
compares structural alternatives inside realistic application context.

Both are process proposals. Several agents can share assumptions, and an
interactive prototype with no tests, production persistence, or robust error
handling is not production evidence. Those deliberate shortcuts must not
silently become shipping standards.

## Practical implications

State the question and stop condition first. Change structure or interface
priorities, not just colors or names. Record the chosen answer and why rejected
options lost. Preserve useful runnable evidence outside production, with a
durable pointer; the source proposes separate Git branches, but preservation
and publication still require explicit project authorization.

Use a survey to select worthwhile candidates rather than redesigning everything:
[[Sources/Skills/Matt Pocock/improve-codebase-architecture]] prioritizes active
areas and asks the user to choose before deeper design.

## Connections

[[Concepts/Software Engineering/Deep modules]] ·
[[Concepts/Software Engineering/Decision mapping]] ·
[[Concepts/Software Engineering/Strategic and tactical programming]]
