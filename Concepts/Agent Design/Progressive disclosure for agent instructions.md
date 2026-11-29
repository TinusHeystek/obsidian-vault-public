---
title: Progressive disclosure for agent instructions
aliases: []
tags: [agent-design, context, instruction-design]
visibility: public
publish: true
---

# Progressive disclosure for agent instructions

## Focused idea

Keep the current process legible by separating what every run needs from reference material needed only on particular branches. A useful pointer names both its target and the condition for reading it. Moving detail out of a file without a discoverable pointer merely hides it.

## Evidence and limits

[[Sources/Skills/Matt Pocock/writing-for-agents|Writing for agents]] distinguishes ordered steps, in-file reference, and disclosed reference. It also distinguishes always-loaded context cost from the human burden of remembering tools. Its [primary reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL.md) proposes branch-specific disclosure and co-location of related rules and caveats.

The accompanying [skill mechanics](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) discusses invocation and router tradeoffs in the author's assumed host. Those semantics must be checked locally; descriptions and named dependencies do not reliably activate skills everywhere. These are authoring heuristics, not experimental proof of improved reliability.

## Practical implications

- Inline shared prerequisites; disclose genuinely conditional detail.
- Put a definition beside its constraints, rather than scattering fragments.
- Fix a weak trigger before duplicating its entire target.
- Prune stale environment summaries, but retain required safeguards.
- Verify that the intended reader actually discovers the resource.

This specializes [[Concepts/Software Engineering/Context engineering|Context engineering]] at the document-design level.
