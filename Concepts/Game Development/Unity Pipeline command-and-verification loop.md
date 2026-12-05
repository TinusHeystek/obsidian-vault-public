---
title: Unity Pipeline command-and-verification loop
aliases: []
tags:
  - unity
  - pipeline
  - agent-verification
visibility: public
publish: true
---

# Unity Pipeline command-and-verification loop

## Idea

The Unity Pipeline package exposes an authenticated local command interface to
a running Editor. Unity's CLI and skills describe command discovery, scene and
object authoring, C# evaluation, compilation, and test operations. This is a
separate layer from creating a project: an Editor must be running, compatible,
and ready before its available commands can be used.
[[Sources/Unity/Unity Pipeline documentation|Pipeline documentation]] ·
[[Sources/Unity/Unity agent plugins and skills|Pinned Pipeline skill]]

## A documented loop, not a trial

The following examples illustrate documented commands and were not run:

```shell
unity open ./UnityProjects/AgentGame --until-ready --timeout 600 --format json
unity status --until-ready --project-path ./UnityProjects/AgentGame
unity command --project-path ./UnityProjects/AgentGame
unity command console status --project-path ./UnityProjects/AgentGame
unity command test list --mode editor --project-path ./UnityProjects/AgentGame
```

1. Open the intended project and wait for readiness. If it is already open,
   `unity open` reports that instance without waiting; use `unity status` to
   wait for it.
2. Target the project explicitly and discover the commands and schemas exposed
   by that Editor before making changes.
3. Make the intended edit, recompile, and inspect compiler and console results.
   After a failed compile, tests can run against the last successful assemblies,
   so their results do not prove the latest edit.
4. Run relevant Editor or Play Mode tests and observe the requested behavior.
   Record the actual outputs; an open Editor, successful scaffold, or image
   alone is not evidence that a gameplay loop works.

[[Sources/Unity/Unity agent plugins and skills|Pinned CLI and Pipeline skills]] ·
[[Concepts/Software Engineering/Agent feedback loops|Agent feedback loops]]

## Failure and version boundaries

Pipeline requires Unity 6 or later. Editors 6000.5.0 through 6000.5.2 cannot run
it; Unity documents updating to 6000.5.3f1 or later. Safe Mode, compile errors,
package resolution, an unfocused Editor, sandbox visibility, or a modal dialog
can prevent readiness or command execution. A connection timeout is not proof
that a mutation did not happen; inspect state before retrying.
[[Sources/Unity/Unity CLI release history|December release notes]] ·
[[Sources/Unity/Unity agent plugins and skills|Unity skills]]

The pinned Pipeline skill says some dialogs cannot be answered through the CLI.
The later CLI 1.3.0 notes say direct dialog commands are answered only by Unity
7.0 Editors. These statements describe different versions; neither proves that
all dialogs or legal decisions can be automated.
[[Sources/Unity/Unity CLI release history|Release notes]] ·
[[Sources/Unity/Unity agent plugins and skills|Pipeline skill]]

## Machine-readable results

Select `--format json` for the `success`, `command`, `data`, `errors`, and
`warnings` envelope, or `--format ndjson` for supported streamed progress and
a final result. Piped default output is TSV. Failed JSON and NDJSON results
still appear on standard output; inspect error codes and the command-specific
result. Match consumers to the installed CLI and release notes rather than
assuming a schema stays unchanged across all 1.x versions.
[[Sources/Unity/Unity CLI documentation|Output reference]] ·
[[Sources/Unity/Unity CLI release history|Release history]]

## Connections

- **Broader:** [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]
- **Related:** [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- **Safety:** [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Sources

[[Sources/Unity/Unity Pipeline documentation]] ·
[[Sources/Unity/Unity agent plugins and skills]] ·
[[Sources/Unity/Unity CLI documentation]] ·
[[Sources/Unity/Unity CLI release history]]
