---
title: Test-driven development
aliases: [tdd, red-green]
tags: [software-engineering, testing, feedback]
visibility: public
publish: true
---

# Test-driven development

## Core idea

Use a failing behavioral example to guide a small implementation increment,
then verify the outcome before choosing the next increment. The essential
feedback is a test capable of disagreeing with the implementation.

## Evidence and limits

[[Sources/Skills/Matt Pocock/tdd]] requires one agreed public seam, one failing
test, and enough code to pass before the next slice. Its
[pinned rules](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/SKILL.md)
reject bulk tests of imagined behavior, internal-collaborator mocking, and
expected values recomputed exactly like the implementation.

This source deliberately uses a red-green variant and assigns refactoring to
review. That is a local methodological choice, not a claim that the broader
term TDD excludes refactoring. Its metadata retains older red-green-refactor
wording. Nor does an instruction establish that an agent actually saw the
test fail before implementation.

## Practical implications

Agree what each seam catches and misses. Obtain expected results from a
specification, worked example, or independent known value. Check the observed
failure is the intended missing behavior rather than broken setup.

The [mocking reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/mocking.md)
prefers injected, operation-specific external interfaces and real local
substitutes where suitable. Avoid mocking owned internals merely to assert
call order. The [examples](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/tests.md)
show observable retrieval rather than bypassing an interface to inspect storage.

Not every configuration edit has an independent behavioral oracle worth a new
test. Match verification effort to the change rather than generating tautologies.

## Connections

[[Concepts/Software Engineering/Behavioral testing]] ·
[[Concepts/Software Engineering/Deep modules]] ·
[[Concepts/Software Engineering/Specification-driven work]] ·
[[Sources/Skills/Matt Pocock/implement]]
