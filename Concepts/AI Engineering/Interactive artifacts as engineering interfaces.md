---
title: Interactive artifacts as engineering interfaces
aliases:
  - HTML artifacts for human-agent review
tags:
  - ai-engineering
  - human-agent-collaboration
  - interactive-artifacts
visibility: public
publish: true
accessed: 2026-11-29
---

# Interactive artifacts as engineering interfaces

An interactive artifact can be **a temporary interface for reaching an engineering decision**, rather than simply a prettier document. Visual options make a proposal concrete; annotations identify disputed details; explicit controls turn the reviewer's final selections into structured feedback.

Source example: [[Sources/Repositories/Kun Chen/lavish-axi]], within [[Maps/Kun Chen AI Engineering]].

## The useful separation

1. **Artifact:** an agent-authored representation of the proposal, ideally portable and inspectable outside its review tool.
2. **Review surface:** annotations, questions, diagrams and conversation around that artifact.
3. **Transport:** an explicit delivery path from the person's feedback to the agent.
4. **Implementation:** changes the agent makes after receiving and interpreting that feedback.
5. **Durable knowledge:** the rationale, approved decision, evidence and unresolved risks retained in notes or project records.

This separation prevents confusing a polished prototype with implemented behavior, or a feedback-delivery receipt with a verified fix. In Lavish, the HTML/Mermaid source remains authoritative; a whiteboard scene is review input that the agent must reconcile.

## Design principles worth reusing

- **Point at the object of disagreement.** Element/text anchors and stable item IDs preserve specificity better than “the second thing.”
- **Separate selection from commitment.** A reviewer should be able to change a radio button without sending an instruction on every click. Make local selection, queued answer and sent feedback visibly different.
- **Choose interaction for a reason.** Comparisons, prototypes, dependencies and architecture often benefit; a short factual answer may not.
- **Keep review state and source distinct.** A durable artifact does not imply durable unsent feedback. Explain tab-local drafts, sidecars and retention limits.
- **Let the human request action.** Passive diagnostic findings can be inspectable without automatically starting agent work.
- **Keep portable content portable.** The author owns styling and source. Editor-specific chrome should not silently become a requirement for understanding the saved result.

These are source-supported design lessons, not comparative performance findings. A structured batch can ask for complete item accounting, but still needs independent verification.

## Relationship to a knowledge vault

A Markdown vault organizes reusable ideas, provenance, links and decisions over time. An interactive HTML artifact makes a particular review easier now. They are complementary representations, not competing file extensions that force a migration.

A practical handoff is: **proposal → annotated discussion → explicit decision → durable rationale → implementation → validation**. Preserve meaningful decisions and sources in notes; retain an artifact where its interaction or visual evidence remains valuable. Do not retain every transient UI state as if it were settled knowledge.

## Evidence and limits

The [June workflow captions, 24:25–28:29](https://www.youtube.com/watch?v=iQyg-KypKAA&t=1465s) describe Kun contrasting text planning with project-styled HTML options, targeted comments and in-page decisions before asking the agent to build. This is testimony from a non-automatic English caption track, not verified screen behavior or a productivity experiment.

The later [Lavish vision](https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/VISION.md), [input playbook](https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/playbooks.js) and [delivery-receipt design](https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/docs/delivery-acks.md) support these distinctions at revision `952b80866d6076773667e1b2ff2abe22eb79fd97`, accessed **2026-11-29**. They do not prove that June's version had every November feature.

Active HTML also carries execution and network risks. Local-first review does not itself establish offline operation, confidentiality, agent-input trust, or safe publication.
