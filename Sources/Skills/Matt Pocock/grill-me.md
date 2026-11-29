---
title: 'Matt Pocock - grill-me'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grill-me/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - grill-me

## Purpose and process

This is a deliberately small, user-invoked entry point for clarifying an idea through conversation. Its entire behavioral body delegates to [[Sources/Skills/Matt Pocock/grilling|grilling]]; installing the wrapper alone does not supply the interview. The interview asks dependency-ready decisions in rounds, offers recommendations, and waits for the person's answers and final confirmation before acting.

The accompanying documentation positions it as stateless: no repository, glossary, or output file is required. The result is shared understanding, not a finished implementation or durable specification. If an artifact is needed afterward, that is a separate step, such as [[Sources/Skills/Matt Pocock/to-spec|to-spec]].

## Dependencies and limits

The concrete dependency is the host's ability to load `grilling`. Documentation reports that named skill composition can fail across hosts and models; a reference is not proof of activation. Questions about appearance or feel may need [[Sources/Skills/Matt Pocock/prototype|prototype]] rather than further discussion. The source warns against passively accepting every recommendation and against oversized interviews. These are author-described practices, not measured evidence that interviewing improves decisions.

Related idea: [[Concepts/Agent Design/Interviewing for alignment|Interviewing for alignment]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grill-me/SKILL.md): wrapper and explicit-invocation setting.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/grill-me.md): scope, active participation, prototype escape hatch, and statelessness.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/grill-me/agents/openai.yaml): display metadata and disabled implicit invocation, not interview behavior.
