---
title: Domain language and decision records
aliases:
- shared-vocabulary
- glossary-and-adrs
tags:
- software-engineering
- software-design
- domain-modeling
- documentation
visibility: public
publish: true
updated: 2026-11-29
---

# Domain language and decision records

## Core idea

Use consistent names for domain concepts and preserve the rationale behind
important decisions. A glossary explains what terms mean; an architecture
decision record explains why a consequential choice was made.

## Evidence and limits

- The [[Sources/Videos/mU8WKII1gpk|Pocock interview]] at
  [12:35](https://www.youtube.com/watch?v=mU8WKII1gpk&t=755s) demonstrates
  clarification informed by repository context and an existing glossary.
- At [20:13](https://www.youtube.com/watch?v=mU8WKII1gpk&t=1213s), he connects
  the process to domain modeling and ADRs. The original
  [Grill with Docs skill](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/grill-with-docs/SKILL.md)
  explicitly combines grilling with domain modeling.
- **Speaker practice:** Grow terminology around current work rather than
  documenting the entire system up front.
- **Research qualification:** Consistent language improves the available
  context; it does not ensure the model or the underlying domain model is correct.

## Practical use

When several names describe the same thing, agree on the concept before
renaming code. Record expensive-to-reverse decisions and their rationale,
without turning every minor choice into an ADR.

## Pinned skill evidence

[[Sources/Skills/Matt Pocock/domain-modeling]] distinguishes active concept
refinement from passively reading the glossary. Its
[glossary format](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md)
keeps definitions short, names rejected synonyms, and excludes implementation
detail. A context map is justified by distinct domains, not by bloated prose.

Its [ADR format](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/domain-modeling/ADR-FORMAT.md)
requires all three: costly reversal, surprising rationale, and a real trade-off.
An ADR can be a short context-choice-reason paragraph. This deliberately does
not capture every settled behavior. [[Sources/Skills/Matt Pocock/grill-with-docs]]
therefore leaves important answers in the conversation for later specification
synthesis; a glossary is not a substitute for acceptance criteria.
These are this source's conventions, not authority to replace established
project documentation formats.

## Connections

- **Broader:** [[Maps/Software Design|Software design]]
- **Related:** [[Concepts/Software Engineering/Strategic and tactical programming|Strategic and tactical programming]]
- **Related:** [[Concepts/Software Engineering/Context engineering|Context engineering]]
- **Related:** [[Concepts/Software Engineering/Deep modules|Deep modules]]
