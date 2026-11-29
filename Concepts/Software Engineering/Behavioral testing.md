---
title: Behavioral testing
aliases:
- behavior-focused-tests
- test-public-contracts
tags:
- software-engineering
- software-design
- testing
visibility: public
publish: true
updated: 2026-11-29
---

# Behavioral testing

## Core idea

Test observable behavior through a meaningful interface, rather than merely
repeating implementation details. Useful tests can survive internal refactoring
while still failing when a required outcome breaks.

## Evidence and limits

- The [[Sources/Videos/mU8WKII1gpk|Pocock interview]] at
  [55:15](https://www.youtube.com/watch?v=mU8WKII1gpk&t=3315s) contrasts
  superficial implementation-mirroring tests with tests through a module boundary.
- His [architecture article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love)
  similarly connects public interfaces, behavioral tests, and replaceable internals.
- **Research qualification:** This is a test-design principle, not a demand to
  replace every unit test with an end-to-end test. Check size, speed, failure
  diagnosis, and risk together.
- Passing tests cover only their asserted behavior and conditions; they do not
  establish complete correctness or security.

## Practical use

Choose a meaningful input and required observable result. Verify that a plausible
bug would fail the test and that an equivalent internal implementation could
still pass it. Avoid adding tests that only restate constants or trivial accessors.

## Pinned skill evidence

[[Sources/Skills/Matt Pocock/tdd]]'s
[test examples](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/tests.md)
add a second failure mode beyond implementation coupling: an assertion can be
tautological when its expected value repeats the production calculation.
Use an independent worked result or requirement as the oracle.

Its [mocking guidance](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/mocking.md)
places substitutes at system boundaries and prefers operation-specific injected
interfaces. These are source recommendations, not a universal ban on isolated
unit tests. Tests should reach the actual failure pattern: a single-caller
unit case cannot protect a bug caused by multiple callers merely because it
passes. See [[Concepts/Software Engineering/Test-driven development]] and
[[Concepts/Software Engineering/Systematic debugging]].

## Connections

- **Broader:** [[Maps/Software Design|Software design]]
- **Related:** [[Concepts/Software Engineering/Deep modules|Deep modules]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
- **Related:** [[Concepts/Software Engineering/Agent evaluation|Agent evaluation]]
