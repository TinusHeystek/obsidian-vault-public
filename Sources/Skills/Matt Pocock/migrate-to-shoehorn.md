---
title: 'Matt Pocock - migrate-to-shoehorn'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/migrate-to-shoehorn/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: frozen/unmaintained
---

# Matt Pocock - migrate-to-shoehorn

## Purpose and process

This specialist recipe replaces TypeScript assertions in tests with helpers from `@total-typescript/shoehorn`. It first asks which test files are troublesome and whether the fixture is incomplete or deliberately invalid. The intended output is smaller test data, helper imports, and a passing type check.

The distinction matters: `fromPartial` describes incomplete but appropriately typed fixture values; `fromAny` permits intentionally wrong values for error tests. `fromExact` is mentioned for complete objects. These are fixture-authoring tools, not runtime validators or evidence that omitted fields are safe for the behavior under test.

## Dependencies and limits

The recipe proposes installing the npm package, searching conventional `.test.ts` and `.spec.ts` files, replacing assertion patterns, and type-checking. It invokes no other skill. Installation and migration modify manifests, lockfiles, imports, and test code; neither was performed during this research.

Its search is an illustrative text pattern, not a complete TypeScript migration or semantic classifier. Review intentional assertions individually and validate exercised behavior, not just compilation. The source explicitly restricts the package to tests, never production code.

Upstream marks misc frozen and unmaintained, excludes it from the plugin, and closes misc issues. This is historical guidance, not a current dependency recommendation.

Related idea: [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/migrate-to-shoehorn/SKILL.md): helper distinctions, migration examples, test-only constraint.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/migrate-to-shoehorn/agents/openai.yaml): display metadata only.
- [SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md): maintenance boundary.
