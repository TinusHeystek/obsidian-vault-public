---
title: 'Matt Pocock - to-questionnaire'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/to-questionnaire/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - to-questionnaire

## Purpose and process

This workflow addresses missing knowledge held by another person rather than extracting answers from the requester. It asks two things: who will receive the document, and which concrete facts or decisions must come back. Those answers set tone, context, and coverage.

The output is a Markdown questionnaire in the working directory. It explains purpose, sender, recipient, intended use, response effort and deadline, then groups important questions first. Each question addresses one idea with space to answer; partial answers and explicit uncertainty are welcome. A final catch-all catches missed issues.

## Dependencies and limits

No separate skill or delivery integration is invoked. It requires user input and file-writing capability. Prior [[Sources/Skills/Matt Pocock/grilling|grilling]] context can inform drafting if it remains in the same conversation, but there is no dedicated ingest phase.

The questionnaire is static, not a branching interview, and targets one recipient per run. It does not send email, post tickets, or deliver messages. Before sharing, the sender still reviews sensitive context and obtains required approval. Its coverage check is traceability from requested information to questions, not proof the recipient can answer correctly.

Related ideas: [[Concepts/Agent Design/Interviewing for alignment|Interviewing for alignment]] and [[Concepts/Learning and Writing/Audience-centered structured writing|Audience-centered structured writing]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/to-questionnaire/SKILL.md): two-exchange interview and document structure.
- [Documentation](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/productivity/to-questionnaire.md): single-recipient, nonbranching, manual-delivery boundaries.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/productivity/to-questionnaire/agents/openai.yaml): interface labels and disabled implicit invocation.
