---
title: 'Matt Pocock - git-guardrails-claude-code'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/git-guardrails-claude-code/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: frozen/unmaintained
---

# Matt Pocock - git-guardrails-claude-code

## Purpose and process

This specialist workflow proposes a Claude Code `PreToolUse` hook for risky Git command strings. It asks for project or global scope, copies a shell resource, merges a Bash-tool hook into existing settings, offers pattern customization, and describes a synthetic verification input.

The script reads JSON from standard input with `jq`, extracts `tool_input.command`, tests regular expressions with `grep`, and returns exit code 2 on a match. Patterns cover pushes, hard resets, force-clean variants, forced branch deletion, and broad checkout/restore commands.

## Dependencies and limits

Dependencies are Claude Code's hook contract and settings paths, Bash, `jq`, and `grep`; OpenAI display metadata does not make the hook portable. Installation changes executable files and project/global settings, potentially affecting unrelated sessions. No separate skill is invoked.

This is command-text pattern matching, not a sandbox or complete Git parser. Alternate command forms, wrappers, other tools, and error handling are outside its demonstrated protection. It cannot replace least privilege, backups, review, or publication approval.

The upstream misc category is explicitly frozen and unmaintained, excluded from the plugin, with misc issues closed. Treat this as a historical example requiring independent host-specific review, not a maintained security recommendation.

Related idea: [[Concepts/Agent Design/Bounded autonomous work and durable memory|Bounded autonomous work and durable memory]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/git-guardrails-claude-code/SKILL.md): setup and scope.
- [Hook script](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/git-guardrails-claude-code/scripts/block-dangerous-git.sh): actual patterns, parsing, and exit behavior; read, not executed.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/git-guardrails-claude-code/agents/openai.yaml): interface labels only.
- [SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md): maintenance boundary.
