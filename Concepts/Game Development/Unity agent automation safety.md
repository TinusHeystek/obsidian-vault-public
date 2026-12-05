---
title: Unity agent automation safety
aliases: []
tags:
  - unity
  - agent-safety
  - privacy
visibility: public
publish: true
---

# Unity agent automation safety

## Idea

A local authenticated endpoint is not a sandbox. Unity says Pipeline 0.8.0+
listens on loopback and authenticates requests, but authenticated commands and
C# evaluation run with the local user's permissions. Earlier Pipeline versions
listened on all interfaces while still requiring a token. The project-local
connection descriptor contains a token and should remain private. Hiding an
`eval` tool from an MCP client does not prevent an agent with shell access
from invoking it. [[Sources/Unity/Unity CLI security and privacy|Unity security guide]]

## Practical boundaries

- Use trusted projects, packages, and agent tools; prefer isolated copies or
  machines, limited credentials, and review of changes.
- Keep the Pipeline runtime server disabled in production builds. Unity treats
  builds with the runtime server enabled as development artifacts.
- Decide separately whether to sign in, activate a license, accept terms,
  link cloud services, create remote resources, purchase, or publish.
- `--no-cloud` declines the create command's cloud link; it does not switch off
  telemetry, package downloads, or an external model provider's network calls.
  `--bare` controls scaffolding rather than the cloud choice.
- Treat a dropped connection or unclear outcome as unknown, not as permission
  to repeat a potentially mutating command.

[[Sources/Unity/Unity CLI security and privacy|Security and privacy]] ·
[[Sources/Unity/Unity agent plugins and skills|Project creation reference]]

## Telemetry and scope

Unity's CLI privacy overview, applicable from 1.0.0-beta.17, describes separate
usage-count, usage-analytics, and crash-report controls enabled by default.
Unity describes the usage count as anonymous, but says usage analytics links to
the Unity ID when signed in. Unity says its CLI telemetry does not send project
names, paths, contents, or credentials. This is Unity's published policy claim,
not a traffic measurement; explicit cloud commands and third-party model clients
have separate data flows.
The detailed telemetry and network subpages were not audited.
[[Sources/Unity/Unity CLI security and privacy|Privacy overview]]

## Dated documentation disagreements

- **Containers:** The security page updated 2026-11-27 says Unity does not
  provide official CLI Docker or container support. CLI 1.3.0 release notes
  dated 2026-12-03 introduce a specific `unity ci init --container` workflow
  using Unity's `unity/editor-base`, Unity 6000.7+, a self-hosted Linux x64
  runner, and floating licensing. The newer narrow workflow is not evidence
  that arbitrary container setups are supported.
- **Dialogs:** The pinned Pipeline skill says some modal dialogs cannot be
  answered through the CLI; the 1.3.0 notes say direct dialog commands are
  answered only by Unity 7.0 Editors. Version-match the capability and retain
  human decisions where required.
- **Compatibility:** The 1.0 announcement promises compatible commands, flags,
  and output across 1.x, while later release notes label some interface changes
  as breaking. Review installed help, skills, and output schemas rather than
  assuming invariance.

[[Sources/Unity/Unity CLI security and privacy|Earlier security guidance]] ·
[[Sources/Unity/Unity CLI release history|Newer release notes and announcement]] ·
[[Sources/Unity/Unity agent plugins and skills|Pinned Pipeline skill]]

## Connections

- **Broader:** [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]
- **Related:** [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- **Related:** [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- **Related:** [[Concepts/Software Engineering/Risk-based review|Risk-based review]]

## Sources

[[Sources/Unity/Unity CLI security and privacy]] ·
[[Sources/Unity/Unity CLI documentation]] ·
[[Sources/Unity/Unity CLI release history]] ·
[[Sources/Unity/Unity agent plugins and skills]]
