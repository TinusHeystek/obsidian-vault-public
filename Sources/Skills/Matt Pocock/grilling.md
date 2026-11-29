---
title: 'Matt Pocock - grilling'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grilling/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - grilling

## Purpose and process

The reusable interview primitive represents a subject as decisions and their prerequisites. Each round asks the current frontier: all decisions that can be answered without assuming another unresolved answer. Numbered questions include recommended answers; subsequent rounds are recomputed from actual replies.

Facts and decisions have different owners. The described process delegates environmental fact-finding to fresh-context subagents, while only the person settles choices. Research blocks dependent questions, not the entire round. An empty frontier ends questioning, but implementation still requires confirmation that understanding is shared.

## Dependencies and limits

This model-discoverable primitive underlies [[Sources/Skills/Matt Pocock/grill-me|grill-me]] and several engineering workflows. Its research branch presumes a host with delegation tools and authorized access; the interview itself is not a permission grant.

The frontier is inferred by a model, not calculated from a formal graph. Questions thought independent may turn out coupled and need reopening. Documentation supports sequential questioning as an accessibility preference, reports skipped confirmation gates, and acknowledges unreliable inter-skill loading. Recommendations can also bias agreement. No empirical decision-quality guarantee follows from the process.

Related idea: [[Concepts/Agent Design/Interviewing for alignment|Interviewing for alignment]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grilling/SKILL.md): frontier, research, and confirmation rules.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/grilling.md): dependency mistakes, accessibility, composition failures, and caller relationships.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grilling/agents/openai.yaml): interface labels only.
