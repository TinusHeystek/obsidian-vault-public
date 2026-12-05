---
title: Unity Editor command line arguments
aliases:
  - Unity Editor command line arguments reference
tags:
  - source/documentation
  - unity
  - editor
url: https://docs.unity.com/en-us/engine/6000.0/manual/unity-editor/command-line-arguments/editor
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity Editor command line arguments

## Original source

[Unity Editor command line arguments reference](https://docs.unity.com/en-us/engine/6000.0/manual/unity-editor/command-line-arguments/editor), Unity Technologies, Unity Editor 6000.0 manual, last updated 2026-11-12, accessed 2026-12-05. The [legacy Unity 6000.0 manual URL](https://docs.unity3d.com/6000.0/Documentation/Manual/EditorCommandLineArguments.html) is also recorded.

## Findings

The 6000.0 Editor executable documents `-createProject` for a new empty
project, `-cloneFromTemplate` with it for a template archive or directory, and
`-executeMethod` for a static method in an Editor script. `-projectPath`,
`-batchmode`, `-quit`, `-nographics`, and `-logFile` have separate roles and
limitations. In particular, a project cannot be opened simultaneously by two
Editor instances; `-nographics` does not provide equivalent graphical
evidence; and `-quit` is not a blanket solution for tests or asynchronous work.

These are Editor-launch arguments, not standalone `unity projects create`
options. Combining documented flags into an example does not establish that it
was executed or that it adds Pipeline scaffolding.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]

## Verification and limitations

The introduction and relevant argument entries were read, not every argument
family. The page points to a later manual as latest; this record is scoped to
6000.0 and does not establish unchanged behavior for every Editor release. No
Editor command was run.
