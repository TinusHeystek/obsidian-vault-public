---
title: Unity Hub CLI and migration
aliases:
  - Hub CLI reference
  - Migrate from the Hub CLI to the Unity CLI
tags:
  - source/documentation
  - unity
  - hub
url: https://docs.unity.com/en-us/hub/hub-cli-reference
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity Hub CLI and migration

## Original sources

- [Hub CLI reference](https://docs.unity.com/en-us/hub/hub-cli-reference), last updated 2026-11-13.
- [Migrate from the Hub CLI to the Unity CLI](https://docs.unity.com/en-us/unity-cli/reference/migrate-hub-cli), last updated 2026-11-02.

Publisher: Unity Technologies. Both pages were accessed 2026-12-05. Their
last-updated dates are not asserted publication dates.

## Findings

The reference scopes the headless interface to Unity Hub 3. Its Windows
invocation begins `"Unity Hub.exe" -- --headless`; the documented commands
manage Editors and modules. The Hub CLI is deprecated from Hub 3.18.0, and Hub
4.0 or later no longer runs those commands. The documented CLI command list and
migration guide do not list a project-create command; that is not a claim that
the Hub's graphical interface cannot create projects.

The migration guide contrasts this interface with the standalone `unity` CLI,
including invocation, commands, and errors. Prefer current installed help and
full option names when adapting a script.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]

## Verification and limitations

The Hub 3 scope, deprecation, invocation, Editor/module commands, and relevant
migration sections were read. No Hub or standalone CLI was installed or run.
