---
title: Unity agent plugins and skills
aliases:
  - New Unity Project agent skill
  - Unity CLI agent skill
tags:
  - source/repository
  - unity
  - agent-skills
url: https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/new-unity-project/SKILL.md
repository: https://github.com/Unity-Technologies/skills
revision: 47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity agent plugins and skills

## Original sources

- [About Unity's plugin](https://docs.unity.com/en-us/ai/unity-plugin/about-unity-plugin), last updated 2026-11-17.
- [Unity CLI agent skill](https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/unity-cli/SKILL.md).
- [Projects, releases & templates — unity-cli command reference](https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/unity-cli/references/projects-templates.md).
- [New Unity Project agent skill](https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/new-unity-project/SKILL.md).
- [Unity Pipeline agent skill](https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/unity-pipeline/SKILL.md).

Publisher: Unity Technologies. All sources were accessed 2026-12-05. The
repository links pin one revision; the CLI skill's metadata says version 1.3.0.

## Findings

The official plugin page names Claude Code, Codex, Grok, and Google Antigravity
and requires Unity 6.0+. The plugins supply agent-side skills, not a new model
or a Unity Package Manager package. The `new-unity-project` skill describes a
flow from an idea to a running project. Its default paved path is opinionated:
it uses the create command's cloud default and describes diagnostics, player
identity, additional game systems, and human sign-in, license, and publish
gates. A minimal request follows a different path.

The project reference documents names, `--output-dir`, `--editor-version`, and
`--template`; a template can be a registered ID, archive, or directory. The
project destination must be new or empty. It warns that `--non-interactive`
alone does not suppress every prompt on a terminal. Normal creation can report
failed setup steps while returning success, and `--bare` does not disable cloud
linking. Read the actual machine result and current installed help.

The Pipeline skill describes explicit project targeting, command discovery,
compilation, console and test checks. It also says some modal dialogs cannot be
answered through the CLI; compare the later, version-specific
[[Sources/Unity/Unity CLI release history|CLI 1.3.0 dialog notes]].

## Concepts

- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Verification and limitations

The plugin page and relevant workflow, project, template, targeting, safety,
and Pipeline sections were read. The new-project skill's later detailed
implementation and delegated references were not exhaustively audited. These
source instructions were read as evidence, not executed or adopted as
permission. No voice-input capability, specific agent adapter, or end-to-end
conversation was verified.
