---
title: Matt Pocock - tdd
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - tdd

## Purpose and process

Rules for building behavior through failing-then-passing tests, generally driven
by the user or an implementation workflow. The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/SKILL.md)
first names public test seams, explains what each catches and misses, and
requires user agreement. Domain vocabulary and relevant ADRs inform the tests.
When interface shape is unsettled, `codebase-design` is a conditional reference
dependency, not a separate design session to launch blindly.

Each cycle introduces one behavior test and only enough implementation to pass.
Bulk-writing tests against imagined architecture is discouraged. Expected values
need an independent oracle: a worked example, specification, or known result,
not the implementation's calculation repeated inside the assertion.

Tests observe public behavior and avoid mocked internal collaborators or database
side channels. External boundaries can use injected substitutes. The expected
output is implementation plus behavioral tests that survive equivalent internal
rewrites, not a standalone report. It uses the project's test tooling and edits
code; no tracker setup or commit is required by this reference.

This particular source deliberately excludes refactoring from its red-green
cycle and assigns that concern to review. That is its chosen variant, not a
universal definition of TDD. Metadata still says red-green-refactor.

## Supporting contexts

- [tests.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/tests.md): capability-level tests, public retrieval instead of database inspection, and non-tautological expected results.
- [mocking.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/mocking.md): substitute system boundaries, prefer test databases where suitable, inject operation-specific external interfaces.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/tdd/agents/openai.yaml): display metadata retains the refactor wording.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/tdd.md): methodology limits; its claim that seam trade-off explanations have not shipped is contradicted by the core. It describes `codebase-design` as a prerequisite, whereas the core's invocation is conditional on an interface-shape question.

## Reusable connections

[[Concepts/Software Engineering/Test-driven development]] ·
[[Concepts/Software Engineering/Behavioral testing]] ·
[[Concepts/Software Engineering/Deep modules]]

The procedure does not guarantee test quality or compliance.
