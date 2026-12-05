---
title: Unity CLI release history
aliases:
  - Unity CLI 1.0 is here
  - Unity CLI 1.3.0
tags:
  - source/documentation
  - unity
  - release-history
url: https://docs.unity.com/en-us/unity-cli/release-notes/2026
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity CLI release history

## Original sources

- [Unity CLI release notes for 2026](https://docs.unity.com/en-us/unity-cli/release-notes/2026), last updated 2026-12-03.
- [Unity CLI release notes for December 2026](https://docs.unity.com/en-us/unity-cli/release-notes/2026/december), last updated 2026-12-03.
- [Unity CLI release notes for November 2026](https://docs.unity.com/en-us/unity-cli/release-notes/2026/november).
- [Unity CLI 1.0 is here](https://unity.com/the-unity-cli-1.0-is-here), by Christopher Addison, published 2026-11-17.

Publisher: Unity Technologies. All pages were accessed 2026-12-05. Page update,
release, and article publication dates are different kinds of date.

## Findings

The release index listed CLI 1.3.0 on 2026-12-03, 1.2.0 on 2026-12-02,
and 1.0.0 on 2026-11-12. The 1.0 announcement appeared on 2026-11-17; it is
not the binary's release date. The announcement describes the CLI as usable
with or without AI and promises compatibility across 1.x. December notes also
label some interface changes as breaking, so that policy is not proof of an
unchanged command or output schema.

The 1.3.0 notes describe direct Editor dialog commands answered only by Unity
7.0 Editors. They also add `unity ci init --container` for a specific CI
workflow using Unity's `unity/editor-base`, Unity 6000.7 or later, a self-hosted
Linux x64 runner, and floating licensing. The earlier
[[Sources/Unity/Unity CLI security and privacy|security page]] made a broader
no-official-container-support statement; do not extend either statement to all
possible containers. December notes also document the Pipeline exclusion for
Editors 6000.5.0–6000.5.2 and identify 6000.5.3f1 or later as the correction.

## Concepts

- [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]
- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Verification and limitations

The announcement and release index were read. Relevant December 1.3.0 and
1.2.0 sections and selected November project-creation and skill changes were
read, not every release-note entry. Product and usage statements are Unity's
claims; no local binary, container workflow, or dialog was tested.
