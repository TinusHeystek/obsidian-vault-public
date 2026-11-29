---
title: 'Matt Pocock - setup-ts-deep-modules'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/setup-ts-deep-modules/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: in-progress
---

# Matt Pocock - setup-ts-deep-modules

## Purpose and process

This draft turns a TypeScript package layout into import boundaries enforced by dependency-cruiser. Each immediate package child has public root files and private nested files; several small entry points are preferred over one giant barrel.

The workflow detects package manager and layout, merges existing configuration, installs a development dependency, adds a boundary check to the existing verification path, and scaffolds an example. Completion requires an observed clean pass, failure after a deliberately forbidden test import, and another pass after restoration. A package-local README and agent-context pointer document the convention.

## Dependencies and limits

It invokes [[Sources/Skills/Matt Pocock/codebase-design|codebase-design]] for vocabulary and assumes dependency-cruiser, TypeScript configuration, and a flat packages root. Setup changes manifests, checks, example files, and instructions; it asks for a committed example but grants no commit permission.

The prose describes four conceptual rules, while the actual config has five forbidden entries, including a separate tests-folder privacy rule. Tests may use entry points and their own fixtures, not implementation internals. Layering is only a commented extension point; path rules do not prove good interfaces or runtime isolation.

This beta is intentionally excluded from the plugin and main README, may disappear, and was not executed here.

Related ideas: [[Concepts/Software Engineering/Deep modules|Deep modules]] and [[Concepts/Agent Design/Observable completion criteria|Observable completion criteria]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/setup-ts-deep-modules/SKILL.md): installation, wiring, example, and mutation check.
- [CJS configuration](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs): depth patterns, same-package backreferences, five error rules, resolver options, and optional layering stub; read only.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/setup-ts-deep-modules/agents/openai.yaml): labels and explicit invocation.
