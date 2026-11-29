---
title: Deep modules
aliases:
- deep-module-design
- simple-interfaces
tags:
- software-engineering
- software-design
- encapsulation
visibility: public
publish: true
updated: 2026-11-29
---

# Deep modules

## Core idea

A deep module hides substantial implementation complexity behind a relatively
simple interface. Callers need to understand the contract, not all the details
required to fulfill it.

## Evidence and limits

- In the [[Sources/Videos/mU8WKII1gpk|Pocock interview]]
  at [54:57](https://www.youtube.com/watch?v=mU8WKII1gpk&t=3297s), stable
  boundaries are connected to behavioral tests and reduced review burden.
- His [architecture article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love)
  makes the same case for navigability, simple interfaces, and progressive
  disclosure of complexity.
- **Original design reference:** Ousterhout's
  [A Philosophy of Software Design](https://web.stanford.edu/~ouster/cgi-bin/book.php).
- **Qualification:** Deep does not mean a large file or a universal ban on
  small functions. The aim is useful encapsulation, not a line-count target
  or indiscriminate consolidation.

## Practical use

Look for callers that must coordinate many implementation details or repeat
the same logic. A cohesive module may hide that complexity while exposing
an interface whose behavior can be tested independently.

## Connections

- **Broader:** [[Maps/Software Design|Software design]]
- **Related:** [[Concepts/Software Engineering/Domain language and decision records|Domain language and decision records]]
- **Related:** [[Concepts/Software Engineering/Context engineering|Context engineering]]
- **Related:** [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]]
