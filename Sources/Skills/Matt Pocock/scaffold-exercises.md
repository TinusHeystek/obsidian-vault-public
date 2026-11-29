---
title: 'Matt Pocock - scaffold-exercises'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/scaffold-exercises/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: frozen/unmaintained
---

# Matt Pocock - scaffold-exercises

## Purpose and process

This course-specific scaffolder translates a plan into numbered sections and exercises under `exercises/`. Variants distinguish the learner's problem, a reference solution, and a conceptual explainer. Unspecified stubs default to explainers with meaningful, nonempty readmes.

Its process creates folders and stub content, runs the existing AI Hero internal linter, and fixes structural errors. Renumbering uses `git mv` before linting again. The linter requirements include readable primary material, valid links, and code entry files when a variant is not readme-only.

## Dependencies and limits

It assumes a repository already equipped with `pnpm ai-hero-cli internal lint`, the expected course layout, and Git. No other skill is invoked. The opening also calls for a commit; that is an upstream instruction requiring separate authorization, not research permission.

There is a useful internal nuance: the variants discussion allows problem, solution, or explainer, but the lint summary requires a problem or explainer-style primary folder. A solution-only scaffold therefore should not be assumed sufficient.

These are structural acceptance criteria, not evidence that the exercises teach effectively. Upstream misc is frozen and unmaintained, excluded from the plugin, and its issues are closed. Reuse the distinction between structure and pedagogy, not an unverified tool contract.

Related idea: [[Concepts/Agent Design/Observable completion criteria|Observable completion criteria]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/scaffold-exercises/SKILL.md): naming, variant rules, linting, moves, and commit side effect.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/scaffold-exercises/agents/openai.yaml): host labels only.
- [SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md): maintenance boundary.
