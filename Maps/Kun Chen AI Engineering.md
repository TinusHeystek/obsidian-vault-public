---
title: Kun Chen AI Engineering
aliases:
  - Kun Chen tool research
tags:
  - map
  - ai-engineering
visibility: public
publish: true
---

# Kun Chen AI engineering

Research into the requested repositories and related videos, accessed
2026-11-29. Nothing here installs the tools or grants them permission to operate.

## Complementary layers

| Project | Role | Research record |
| --- | --- | --- |
| Firstmate | Coordinate work through a primary agent and other workers. | [[Sources/Repositories/Kun Chen/firstmate\|Pinned source and platform details]] |
| Treehouse | Lease and recycle isolated Git worktree directories for workers. | [[Sources/Repositories/Kun Chen/treehouse\|Pinned source, Windows, and Matt Pocock compatibility]] |
| no-mistakes | Gate a branch through review, validation, PR delivery, and CI. | [[Sources/Repositories/Kun Chen/no-mistakes\|Pinned source and operational limits]] |
| lavish-axi | Work with interactive HTML artifacts and agent feedback. | [[Sources/Repositories/Kun Chen/lavish-axi\|Pinned source and artifact model]] |

These are complementary roles, not competing Markdown knowledge-graph
applications. A combined workflow is a possible design, not a requirement to
adopt all four or proof that they improve throughput.

## Reusable ideas

- [[Concepts/AI Engineering/Vision-guided decision boundaries|Vision-guided decision boundaries]]
- [[Concepts/AI Engineering/Intent-bound delivery gates|Intent-bound delivery gates]]
- [[Concepts/Agent Design/Bounded autonomous work and durable memory|Existing knowledge: bounded autonomous work and durable memory]]
- [[Concepts/AI Engineering/Interactive artifacts as engineering interfaces|Interactive artifacts as engineering interfaces]]

## Video sources

| Published | Video | Why it was selected |
| --- | --- | --- |
| 2026-11-22 | [[Sources/Videos/X3bhjQbxnMg\|Your Agents Need Your Vision]] | Durable project principles, hypothetical decisions, and a Lavish feedback example. |
| 2026-11-13 | [[Sources/Videos/_cVWs9pPFDI\|Agentic Engineering in Grok Bot]] | Explicit Firstmate demonstration in a cloud-agent host. |
| 2026-09-13 | [[Sources/Videos/MSbacZ99E14\|High Throughput Agentic Engineering with Kun]] | Firstmate/secondmate coordination and no-mistakes chapters. |
| 2026-06-20 | [[Sources/Videos/iQyg-KypKAA\|L8 Principal's Agentic Engineering Workflow]] | Interactive artifacts, validation pipeline, and the original workflow framing. |

The research used four English caption tracks. Some are automatic;
even the non-automatic track does not establish human authorship or perfect
accuracy. Chapter selections and reviewed scope are recorded with each source.
Caption review is not independent visual verification of the demos.

## How to interpret the evidence

- Repository notes distinguish requirements for use from requirements for building.
- Source revisions are pinned. The older videos are not current installation guides.
- Existing tests and documentation are evidence of design intent, not test runs
  performed during this investigation.
- Free/open-source licensing does not remove model-subscription, API, or compute costs.
- An isolated worktree does not imply isolated credentials, network access, or OS permissions.
- "No mistakes" is a product name, not a guarantee of zero defects.

## Relationship to the current knowledge workflow

Obsidian/Markdown remains the knowledge source of truth; Quartz remains its
approved publishing interface. These tools address coordination, validation,
and richer work-in-progress artifacts, not automatic replacement of that setup.

Windows and VS Code considerations:

- **no-mistakes:** the most direct candidate for a controlled PR-pipeline pilot,
  because it documents native Windows operation. It adds a daemon, agent
  execution, Git mutations, and policy choices; review those before enabling it.
- **Lavish:** relevant when text-only planning is the bottleneck. Its Node/browser
  workflow is intended to support Windows, but local-first does not make sharing,
  active HTML, or tailnet exposure harmless. Keep approved durable decisions in Markdown.
- **Firstmate:** the largest adoption surface here: a Bash/Unix-oriented agent
  distro with multiple external tools and backend contracts. It is not a
  drop-in Copilot SDK skill. A separate, explicitly approved trial would be
  more appropriate than copying its instruction file wholesale into `.base`.
- **Treehouse:** a Windows-documented CLI, not a Copilot skill. Its pool can
  complement `implement-spec`, but branch-base selection, actual worker working
  directories, lease ownership, and return/cleanup semantics need a controlled
  integration test. The inspected source snapshot is newer than the latest release.

These are workflow-fit judgments from source inspection, not tested compatibility
or an instruction to install any project. No tool was installed or run for this
research.

Related knowledge:

- [[Maps/Matt Pocock Skills|Matt Pocock skill collection]]
- [[Maps/Agent Design|Agent design]]
- [[Concepts/Software Engineering/Risk-based review|Risk-based review]]
- [[Concepts/Knowledge Management/Curated skill maintenance and adoption|Curated skill maintenance and adoption]]
