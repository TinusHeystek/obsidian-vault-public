---
title: Matt Pocock Skills
aliases:
  - AI Hero skills
  - Matt Pocock skill catalog
tags:
  - map
  - agent-skills
visibility: public
publish: true
---

# Matt Pocock Skills

A research map of **39 current repository entries**, including their supporting
context, at revision `255351f0a1d3a3a1b6fcf87200c1110f5e8c5777`.
Read the [[Sources/Collections/Matt Pocock Skills|collection source and methodology]]
for scope, maintenance status, documentation gaps, and limitations.

These are descriptions of another project's workflows, not instructions to
execute them here. The managed plugin includes **27 promoted skills**, not all 39.

## Engineering

The 20 engineering skills form the promoted code-work collection. A skill being
promoted means the author ships it, not that its effectiveness is independently proven.

| Skill and research record | Main purpose |
| --- | --- |
| [[Sources/Skills/Matt Pocock/ask-matt\|ask-matt]] | Route a situation to the appropriate skill or workflow. |
| [[Sources/Skills/Matt Pocock/code-review\|code-review]] | Review specification fit separately from engineering standards. |
| [[Sources/Skills/Matt Pocock/codebase-design\|codebase-design]] | Share module, interface, seam, and design-alternative vocabulary. |
| [[Sources/Skills/Matt Pocock/diagnosing-bugs\|diagnosing-bugs]] | Build a reproducer and work through evidence-driven diagnosis. |
| [[Sources/Skills/Matt Pocock/domain-modeling\|domain-modeling]] | Challenge domain terms and maintain glossary/decision records. |
| [[Sources/Skills/Matt Pocock/grill-with-docs\|grill-with-docs]] | Combine requirements interviewing with domain documentation. |
| [[Sources/Skills/Matt Pocock/implement\|implement]] | Implement agreed work with test-driven seams and review. |
| [[Sources/Skills/Matt Pocock/implement-spec\|implement-spec]] | Coordinate a specification's dependency-aware implementation graph. |
| [[Sources/Skills/Matt Pocock/improve-codebase-architecture\|improve-codebase-architecture]] | Survey and discuss opportunities to deepen module boundaries. |
| [[Sources/Skills/Matt Pocock/pr\|pr]] | Explain changes with evidence, reversibility, and blast radius. |
| [[Sources/Skills/Matt Pocock/prototype\|prototype]] | Answer a design question with a disposable logic or UI experiment. |
| [[Sources/Skills/Matt Pocock/research\|research]] | Gather primary-source findings into a cited research artifact. |
| [[Sources/Skills/Matt Pocock/retro\|retro]] | Improve the agent's environment after observed session failures. |
| [[Sources/Skills/Matt Pocock/setup-matt-pocock-skills\|setup-matt-pocock-skills]] | Configure tracker, triage labels, and domain-document pointers. |
| [[Sources/Skills/Matt Pocock/tdd\|tdd]] | Implement behavioral slices through red-green; this snapshot moves refactoring to review. |
| [[Sources/Skills/Matt Pocock/to-spec\|to-spec]] | Synthesize an existing discussion into a specification. |
| [[Sources/Skills/Matt Pocock/to-tickets\|to-tickets]] | Split work into implementation issues and blocking relationships. |
| [[Sources/Skills/Matt Pocock/triage\|triage]] | Move issues through explicit triage roles and readiness states. |
| [[Sources/Skills/Matt Pocock/wayfinder\|wayfinder]] | Resolve a large effort through linked decision questions. |
| [[Sources/Skills/Matt Pocock/wizard\|wizard]] | Guide human-only setup and operational steps with an interactive script. |

## Productivity

These seven non-code workflow skills are also in the promoted plugin.

| Skill and research record | Main purpose |
| --- | --- |
| [[Sources/Skills/Matt Pocock/grill-me\|grill-me]] | Enter the reusable interviewing discipline without domain-document work. |
| [[Sources/Skills/Matt Pocock/grilling\|grilling]] | Resolve a plan's uncertain branches through an interview. |
| [[Sources/Skills/Matt Pocock/handoff\|handoff]] | Preserve the state another agent needs to continue work. |
| [[Sources/Skills/Matt Pocock/teach\|teach]] | Run a stateful, adaptive learning workflow across sessions. |
| [[Sources/Skills/Matt Pocock/to-questionnaire\|to-questionnaire]] | Prepare an asynchronous decision questionnaire for another person. |
| [[Sources/Skills/Matt Pocock/wait-what\|wait-what]] | Re-explain a message using missing context and domain vocabulary. |
| [[Sources/Skills/Matt Pocock/writing-for-agents\|writing-for-agents]] | Design discoverable, focused instructions and context pointers. |

## Frozen miscellaneous skills

These four entries remain available in source but are **unmaintained**, excluded
from the plugin, and not a production-ready recommendation.

| Skill and research record | Narrow use |
| --- | --- |
| [[Sources/Skills/Matt Pocock/git-guardrails-claude-code\|git-guardrails-claude-code]] | Claude Code Git-command hooks; not a security sandbox. |
| [[Sources/Skills/Matt Pocock/migrate-to-shoehorn\|migrate-to-shoehorn]] | A specific TypeScript test-assertion migration. |
| [[Sources/Skills/Matt Pocock/scaffold-exercises\|scaffold-exercises]] | Scaffold a particular exercise/solution directory convention. |
| [[Sources/Skills/Matt Pocock/setup-pre-commit\|setup-pre-commit]] | Establish a particular Node-oriented pre-commit toolchain. |

## In-progress and beta skills

These eight entries are intentionally excluded from the managed plugin. They
may change or disappear without warning and have no promoted docs pages.

| Skill and research record | Experimental direction |
| --- | --- |
| [[Sources/Skills/Matt Pocock/chief-of-staff\|chief-of-staff]] | Delegate tasks and retain dated knowledge across sessions. |
| [[Sources/Skills/Matt Pocock/claude-handoff\|claude-handoff]] | Start a fresh Claude background session using a handoff. |
| [[Sources/Skills/Matt Pocock/loop-me\|loop-me]] | Develop workflow specifications in a persistent planning workspace. |
| [[Sources/Skills/Matt Pocock/setup-ts-deep-modules\|setup-ts-deep-modules]] | Enforce TypeScript module boundaries with dependency-cruiser. |
| [[Sources/Skills/Matt Pocock/software-factory\|software-factory]] | Model autonomous tasks and the platform services that run them. |
| [[Sources/Skills/Matt Pocock/writing-beats\|writing-beats]] | Develop an article as a sequence of reader-facing beats. |
| [[Sources/Skills/Matt Pocock/writing-fragments\|writing-fragments]] | Gather heterogeneous raw material before committing to an article. |
| [[Sources/Skills/Matt Pocock/writing-shape\|writing-shape]] | Deliberately shape raw material into an article. |

## Choosing a route

This is a synthesis of the author's [current routing overview](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/README.md),
not a requirement to replace a project's existing workflow.

| Situation | Starting point |
| --- | --- |
| Unclear requirements in a codebase | [[Sources/Skills/Matt Pocock/grill-with-docs\|grill-with-docs]] |
| A small, already-agreed change | [[Sources/Skills/Matt Pocock/implement\|implement]] |
| Substantial work with an agreed direction | `to-spec -> to-tickets -> implement-spec` |
| A destination too uncertain for implementation planning | [[Sources/Skills/Matt Pocock/wayfinder\|wayfinder]] |
| A defect without a trustworthy diagnosis | [[Sources/Skills/Matt Pocock/diagnosing-bugs\|diagnosing-bugs]] |
| Repeated workflow or quality failures | [[Sources/Skills/Matt Pocock/retro\|retro]] |
| Learning or communicating a concept | [[Sources/Skills/Matt Pocock/teach\|teach]] or [[Sources/Skills/Matt Pocock/wait-what\|wait-what]] |

## Related knowledge

- [[Concepts/Knowledge Management/Curated skill maintenance and adoption|Curated skill maintenance and adoption]]
- [[Maps/Agent Design|Agent design concepts]]
- [[Concepts/Software Engineering/Systematic debugging|Systematic debugging]]
- [[Concepts/Software Engineering/Test-driven development|Test-driven development and this collection's variant]]
- [[Concepts/Software Engineering/Architecture experiments|Architecture experiments]]
- [[Concepts/Software Engineering/Issue triage|Issue triage]]
- [[Concepts/Software Engineering/Decision mapping|Decision mapping]]
- [[Maps/AI-assisted Development|AI-assisted development]]
- [[Maps/Software Design|Software design]]
- [[Maps/Learning and Knowledge Work|Learning and knowledge work]]
- [[Sources/Collections/Matt Pocock Skills|Source coverage and adoption limits]]
