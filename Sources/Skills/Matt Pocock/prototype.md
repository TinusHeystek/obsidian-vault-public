---
title: Matt Pocock - prototype
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - prototype

## Purpose and process

Use temporary code to answer one unsettled design question, not build an entire
application cheaply. The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/SKILL.md)
branches on whether the question concerns state/logic or visual organization.
When the user is unavailable, it chooses from surrounding context and states
the assumption. The question and runnable result must be explicit.

The logic branch creates an installation-free HTML demonstration around a pure
module, with visible state, free exploration, and resettable scenarios. The UI
branch compares structurally different variants, preferably inside an existing
page with its real context. Both favor in-memory state, minimal error handling,
and no prototype tests or speculative abstraction. These shortcuts are explicitly
not production standards.

Expected outputs are an answer and its runnable evidence. The decision is
absorbed into real work; the prototype is preserved on a separate branch with
an implementation-issue pointer, not left to decay on main. Thus “throwaway”
does not mean erased. Creating commits and tracker pointers is consequential
and requires separate authorization in any adopting environment. UI prototypes
depend on the project's framework/task runner; logic demos need only a browser.
Real mutations and production persistence are not default test materials.

## Supporting contexts

- [LOGIC.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/LOGIC.md): one inline HTML/CSS/JS file, pure liftable logic, domain labels, visible state, free-play and guided edge-case scenarios.
- [UI.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/UI.md): normally three variants, maximum five, URL selection and keyboard-aware switcher; stub mutations and remove prototype controls from production.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/prototype/agents/openai.yaml): interface metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/prototype.md): one-question scope and preservation rationale; broad claims about separate directories should not override the core's nearby-code guidance.

## Reusable connections

[[Concepts/Software Engineering/Architecture experiments]] ·
[[Sources/Skills/Matt Pocock/wayfinder]] ·
[[Sources/Skills/Matt Pocock/to-spec]]

An interactive demonstration is evidence about a design hypothesis, not production correctness.
