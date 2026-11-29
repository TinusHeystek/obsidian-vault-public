---
title: 'Matt Pocock - wait-what'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/wait-what/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - wait-what

## Purpose and process

This small, user-invoked conversational repair asks the agent to explain again from the point where understanding broke down. The aim is not merely fewer words: restore missing context, simplify the language, and reuse established domain nouns.

Its body names ASD-STE100 Simplified Technical English and asks for vocabulary from `GLOSSARY.md`, following `GLOSSARY-MAP.md` when several glossaries exist. These references orient expression; they do not establish formal standards compliance. No glossary is shipped with this skill and no other skill is invoked.

## Dependencies and limits

The current conversation supplies the material to re-pitch. Local glossary files improve vocabulary alignment when present; documentation says the clarification still works without them. The output is a revised explanation, not a file, glossary update, or implementation.

Documentation argues that naming the listener's confusion produces better repair than generic brevity requests. That explanation is an author heuristic, not comparative evidence about model behavior. Simpler wording can still preserve a mistaken premise, so factual review remains necessary. The skill is explicitly user-triggered because only the listener can reliably report that the explanation failed.

Related ideas: [[Concepts/Learning and Writing/Audience-centered structured writing|Audience-centered structured writing]] and [[Concepts/Software Engineering/Domain language and decision records|Domain language and decision records]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/wait-what/SKILL.md): repair request and vocabulary dependencies.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/wait-what.md): listener-centered rationale and absent-glossary fallback.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/wait-what/agents/openai.yaml): presentation and explicit-invocation policy.
