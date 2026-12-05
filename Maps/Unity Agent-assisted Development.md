---
title: Unity agent-assisted development
aliases:
  - Unity CLI research
  - Conversational Unity project creation
tags:
  - map
  - unity
  - agent-assisted-development
visibility: public
publish: true
---

# Unity agent-assisted development

Unity documents a standalone CLI that can create projects and Unity-maintained
agent skills that describe turning an idea into a project. A conversational
workflow is a plausible combination of those interfaces, not an end-to-end
trial or evidence that the CLI itself understands natural language.
[[Sources/Unity/Unity CLI documentation|CLI documentation]] ·
[[Sources/Unity/Unity agent plugins and skills|Agent plugins and skills]]

## A possible workflow

1. A person describes the project, desired boundaries, and expected behavior.
2. A shell-capable agent checks the installed CLI, Editor, license, template,
   output location, and whether cloud linking is wanted.
3. The agent invokes the standalone CLI, inspects the creation result and
   warnings, then opens the chosen project in a compatible Editor.
4. With Pipeline available, the agent targets that Editor, discovers its
   commands, edits, recompiles, tests, and observes the requested behavior.
5. The person retains sign-in, license and software-terms decisions, and
   approval for cloud writes, purchases, and publication.

This is a research synthesis, not a verified recipe for a particular agent.
Voice input, a specific agent integration, and unattended creation of every
kind of project were not verified. A created scaffold is not yet a playable game.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]] distinguishes the standalone CLI, Hub CLI, Editor arguments, Services CLI, and third-party MCP tools.
- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]] covers templates, local-only creation, defaults, and an example prompt.
- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Unity Pipeline command-and-verification loop]] covers a running Editor and observable checks.
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]] covers permissions, privacy, and version-sensitive limits.

## Version boundaries

The sources were accessed on 2026-12-05; rolling documentation can change.

| Interface | Documented boundary at access | Source |
| --- | --- | --- |
| Standalone Unity CLI | Release 1.3.0 was dated 2026-12-03. The 1.0.0 binary was dated 2026-11-12; the separate 1.0 announcement followed on 2026-11-17. | [[Sources/Unity/Unity CLI release history\|Release history]] |
| Pipeline package | The `@1.0` manual resolved to package 1.0.1. Pipeline requires Unity 6 or later; Editors 6000.5.0–6000.5.2 cannot run it, with 6000.5.3f1 or later documented as the correction. | [[Sources/Unity/Unity Pipeline documentation\|Pipeline documentation]] · [[Sources/Unity/Unity CLI release history\|Release notes]] |
| Unity agent plugin | Unity documents Claude Code, Codex, Grok, and Google Antigravity and requires Unity 6.0 or later. | [[Sources/Unity/Unity agent plugins and skills\|Plugin and skills]] |
| Hub CLI | The documented headless interface is for Hub 3, deprecated from 3.18.0; Hub 4.0 and later do not run those commands. | [[Sources/Unity/Unity Hub CLI and migration\|Hub reference]] |
| Gaming Services CLI | The cited Services CLI guide is for 2.0.0 and manages service resources rather than local Editor-project scaffolding. | [[Sources/Unity/Unity Gaming Services CLI\|Services CLI]] |
| MCP for Unity | CoplayDev advertises Unity 2021.3 LTS through 6.x; it explicitly says it is not affiliated with Unity Technologies. Compatibility was not tested. | [[Sources/Unity/MCP for Unity - CoplayDev\|Third-party source]] |

## Source records

- [[Sources/Unity/Unity CLI documentation|Unity CLI guide, commands, and output]]
- [[Sources/Unity/Unity CLI release history|CLI releases and 1.0 announcement]]
- [[Sources/Unity/Unity Pipeline documentation|Pipeline package and connectivity]]
- [[Sources/Unity/Unity agent plugins and skills|Unity agent plugin and pinned skills]]
- [[Sources/Unity/Unity CLI security and privacy|CLI security and privacy]]
- [[Sources/Unity/Unity Hub CLI and migration|Hub CLI and migration]]
- [[Sources/Unity/Unity Editor command line arguments|Editor command-line arguments]]
- [[Sources/Unity/Unity Gaming Services CLI|Unity Gaming Services CLI]]
- [[Sources/Unity/MCP for Unity - CoplayDev|CoplayDev MCP for Unity]]

The records preserve original links, dates, source ownership, and reading
limits. No Unity installation, license activation, project creation, cloud
configuration, agent integration, or gameplay trial was performed for this research.

## Connections

- **Broader:** [[Maps/AI-assisted Development|AI-assisted development]]
- **Related:** [[Maps/Software Engineering|Software engineering]]
- **Sources:** [[Maps/Sources|Source library]]
