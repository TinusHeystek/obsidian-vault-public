---
title: Unity command-line interfaces
aliases:
  - Unity CLI versus Hub CLI
  - Unity CLI versus UGS CLI
tags:
  - unity
  - command-line
  - game-development
visibility: public
publish: true
---

# Unity command-line interfaces

## Idea

Several Unity-related command interfaces have different owners, scopes, and
prerequisites. A project-creation workflow should name the interface and
version rather than treating every command called a Unity CLI as equivalent.

| Interface | Invocation | Purpose and boundary |
| --- | --- | --- |
| Standalone Unity CLI | `unity <command>` | Unity's current standalone tool manages Editors and projects, and reaches a running Editor through Pipeline. Scripts can use it without an AI agent. [[Sources/Unity/Unity CLI documentation\|Guide]] |
| Hub CLI | `"Unity Hub.exe" -- --headless <command>` | The documented Hub 3 interface manages Editors and modules. It was deprecated from Hub 3.18.0; Hub 4.0+ does not run these commands. The documented CLI command list does not include project creation. [[Sources/Unity/Unity Hub CLI and migration\|Hub reference]] |
| Editor executable | `Unity.exe <arguments>` | A specific Editor executable accepts launch, batch, project-creation, and static-method arguments. It is not the standalone `unity` CLI. [[Sources/Unity/Unity Editor command line arguments\|Editor manual]] |
| Unity Gaming Services CLI | `ugs <command>` or the managed plugin's `unity ugs <command>` | Administers or deploys cloud service resources, not local Editor-project scaffolding. Both invocation routes are documented. [[Sources/Unity/Unity Gaming Services CLI\|Services sources]] |
| MCP for Unity | An MCP client plus CoplayDev's package and server | Third-party Editor automation, explicitly not affiliated with Unity Technologies. MCP is a protocol, not proof of an official Unity product. [[Sources/Unity/MCP for Unity - CoplayDev\|Maintainer's README]] |

## Editor executable alternative

The Unity 6000.0 Editor manual documents `-createProject` for a new empty
project and `-cloneFromTemplate` alongside it for a template. These example
combinations were composed from the documented flags, not executed:

```shell
Unity.exe -batchmode -createProject "<new-project-path>" -quit -logFile "<log-file>"
Unity.exe -batchmode -createProject "<new-project-path>" -cloneFromTemplate "<template-archive-or-directory>" -quit -logFile "<log-file>"
```

`-executeMethod` invokes a static method in an Editor script. A project cannot
be held by two Editor instances at once. `-nographics` omits graphics
initialization, so it cannot substitute for graphical evidence; `-quit` has
asynchronous-work and test limitations. These arguments do not imply
natural-language parsing or the standalone CLI's default Pipeline scaffolding.
[[Sources/Unity/Unity Editor command line arguments|Unity 6000.0 manual]]

## Evidence and limits

The [[Sources/Unity/Unity CLI documentation|standalone guide]] documents a
cross-platform tool for terminal, CI, and scripted use. The
[[Sources/Unity/Unity Hub CLI and migration|migration guide]] compares it with
the older Hub interface. The [[Sources/Unity/Unity Gaming Services CLI|Services sources]]
distinguish the standalone `ugs` executable from the managed plugin route.
CoplayDev's compatibility and natural-language examples are maintainer claims,
not a tested project-bootstrap path or a requirement to install MCP.
None of these interfaces was run in this research.

## Connections

- **Broader:** [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]
- **Related:** [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- **Related:** [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Unity Pipeline command-and-verification loop]]

## Sources

[[Sources/Unity/Unity CLI documentation]] ·
[[Sources/Unity/Unity Hub CLI and migration]] ·
[[Sources/Unity/Unity Editor command line arguments]] ·
[[Sources/Unity/Unity Gaming Services CLI]] ·
[[Sources/Unity/MCP for Unity - CoplayDev]]
