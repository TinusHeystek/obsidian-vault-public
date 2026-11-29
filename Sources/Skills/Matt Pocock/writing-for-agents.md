---
title: 'Matt Pocock - writing-for-agents'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - writing-for-agents

## Purpose and process

This reference addresses predictable processes in agent-facing documents, including instructions, skills, specifications, and runtime prompts. It separates always-loaded context cost from the human effort of remembering what to invoke. Conditional pointers should say both what a resource contains and when to load it.

The proposed hierarchy keeps ordered actions visible, nearby reference co-located, and branch-specific detail behind pointers. Completion criteria should be checkable and demanding. Pruning removes duplicated meanings, stale environment caches, irrelevant material, and instructions that change nothing relative to the model's default behavior. Compact shared terms can coordinate intent, but their effect needs observation.

## Dependencies and limits

The skill invokes no other skill; it conditionally reads its mechanics file. It is guidance, not an automated evaluation suite. Claims about leading words, negation, or shorter instructions are author hypotheses and heuristics rather than universal model laws. Behavioral deletion tests must preserve mandatory safeguards.

Related ideas: [[Concepts/Agent Design/Progressive disclosure for agent instructions|Progressive disclosure for agent instructions]] and [[Concepts/Agent Design/Observable completion criteria|Observable completion criteria]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL.md): hierarchy, pointers, completion, pruning.
- [SKILL-MECHANICS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/SKILL-MECHANICS.md): author-described invocation/frontmatter tradeoffs, shared reference, and router discovery. These host semantics are not universal.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/writing-for-agents.md): former name, manual testing, and overfitting caution.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/writing-for-agents/agents/openai.yaml): host interface labels, not authoring behavior.
