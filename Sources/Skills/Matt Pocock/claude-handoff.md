---
title: 'Matt Pocock - claude-handoff'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/claude-handoff/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: in-progress
---

# Matt Pocock - claude-handoff

## Purpose and process

This draft combines summary creation with immediate background continuation. It writes a focused handoff to the operating system's temporary directory, references existing artifacts rather than reproducing them, removes sensitive information, and includes suggested skills. Optional arguments narrow the next agent's focus.

Unlike [[Sources/Skills/Matt Pocock/handoff|handoff]], which stops at a portable file, this version launches a named Claude CLI background agent in the current directory and returns immediately. The user manages that process through Claude's agent interface.

## Dependencies and limits

Its concrete runtime assumptions include a compatible `claude` executable supporting background and naming options, an appropriate shell with `cat` and command substitution, available authentication, and accessible referenced files. The file-reading shell expression is intended to avoid reinterpreting summary contents as shell code; it is not a universal cross-shell invocation recipe.

Starting a worker changes the risk profile: it begins work, may consume paid resources, and may perform subsequent side effects under that host's permissions. Redaction, temporary-file durability, receiving-agent scope, and launch authorization must be reviewed separately. Suggested skills are names to load later, not dependencies automatically guaranteed present.

This beta is intentionally absent from the plugin and main README, may disappear, and has not been validated here.

Related idea: [[Concepts/Agent Design/Handoffs as context preservation|Handoffs as context preservation]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/claude-handoff/SKILL.md): summary, launch command, names, and redaction.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/claude-handoff/agents/openai.yaml): labels and explicit-invocation policy; it does not supply Claude runtime support.
