---
title: 'Matt Pocock - loop-me'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/loop-me/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: in-progress
---

# Matt Pocock - loop-me

## Purpose and process

This draft uses [[Sources/Skills/Matt Pocock/grilling|grilling]] to specify recurring activities rather than immediately automate them. It treats a workflow as the specification and a loop as a running instance. Workspace notes capture the person's tools, channels, and terminology; individual specifications live under `workflows/`.

Its vocabulary distinguishes triggers, human checkpoints, and concise decision briefs. An event or schedule starts a run; a checkpoint may request verification or a choice. The suggested design bias is to prepare useful work before interrupting the person, presenting a brief with links rather than a raw draft.

## Dependencies and limits

The output is workflow specifications only, not schedules, integrations, or deployed agents. Nothing mandates AI, automation, a checkpoint, or even a schedule. The declared completion criterion is that an implementer could build without further questions, an aspiration requiring explicit review rather than literal proof of exhaustive understanding.

It depends on interactive answers, the `grilling` primitive, and workspace file access. It permits creating, editing, and deleting specifications as decisions change; deletions and sensitive life-context records remain subject to local approval and privacy rules.

This beta is intentionally excluded from the plugin and main README, may change or disappear, and is not a validated automation recommendation.

Related ideas: [[Concepts/Agent Design/Interviewing for alignment|Interviewing for alignment]] and [[Concepts/Agent Design/Bounded autonomous work and durable memory|Bounded autonomous work and durable memory]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/loop-me/SKILL.md): workflow vocabulary, specification scope, and workspace side effects.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/loop-me/agents/openai.yaml): interface labels and disabled implicit invocation.
