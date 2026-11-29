---
title: Strategic and tactical programming
aliases:
- strategic-vs-tactical-programming
- long-term-engineering
tags:
- software-engineering
- ai-assisted-development
- maintainability
visibility: public
publish: true
updated: 2026-11-29
---

# Strategic and tactical programming

## Core idea

Tactical work solves the immediate problem. Strategic work preserves the
system's long-term ability to change: boundaries, vocabulary, verification,
and future development cost matter alongside the next feature.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]]
  at [05:03](https://www.youtube.com/watch?v=mU8WKII1gpk&t=303s), he argues
  that agents need human direction on long-term engineering quality.
- He relates this distinction to Ousterhout's
  [A Philosophy of Software Design](https://web.stanford.edu/~ouster/cgi-bin/book.php).
  The book is a design reference, not evidence comparing agent performance.
- **Speaker interpretation:** Benchmark-driven training explains agents'
  tactical bias. The interview does not establish that causal claim or prove
  that models cannot contribute to strategy.
- **Research synthesis:** Delegating implementation does not remove ownership
  of requirements, design trade-offs, and consequences.

## Practical use

When accepting a change, ask both "does this work now?" and "does this make the
next change easier or harder?" Prefer a small durable improvement over
unnecessary architecture or speculative abstraction.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Concepts/Software Engineering/Specification-driven work|Specification-driven work]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]
- **Related:** [[Concepts/Software Engineering/Domain language and decision records|Domain language and decision records]]
