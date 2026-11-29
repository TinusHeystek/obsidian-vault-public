---
title: Observable completion criteria
aliases: []
tags: [agent-design, verification]
visibility: public
publish: true
---

# Observable completion criteria

## Focused idea

Define completion through an observable condition that covers the intended scope, rather than through production of an artifact alone. A configuration file can exist while enforcing nothing; a questionnaire can exist while missing the decision that motivated it.

## Evidence and limits

[[Sources/Skills/Matt Pocock/writing-for-agents|Writing for agents]] argues for criteria that are both clear and demanding in its [primary reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL.md). [[Sources/Skills/Matt Pocock/to-questionnaire|To questionnaire]] uses coverage of each requested information gap as an acceptance condition.

The beta [[Sources/Skills/Matt Pocock/setup-ts-deep-modules|TypeScript boundary setup]] offers a concrete [pass/fail/pass example](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/setup-ts-deep-modules/SKILL.md): clean imports pass, a prohibited import fails, restoration passes. This is a draft procedure, not validation of the supplied configuration. No upstream code was executed for these notes.

## Practical implications

State what must be observed and what must be covered. For enforcement tooling, include a safe negative case and restore the baseline afterward. For prose, trace outputs to the recipient's needs. Avoid pretending that fuzzy criteria such as “nothing left to ask” are mechanically exhaustive.

Completion does not authorize the next phase. An interview may be complete while implementation or publication still requires approval. This complements [[Concepts/Software Engineering/Behavioral testing|Behavioral testing]] without equating documentation checks with runtime correctness.
