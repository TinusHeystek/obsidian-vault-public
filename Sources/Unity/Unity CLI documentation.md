---
title: Unity CLI documentation
aliases:
  - Use the Unity command-line interface (CLI)
tags:
  - source/documentation
  - unity
  - cli
url: https://docs.unity.com/en-us/unity-cli/use-unity-cli
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity CLI documentation

## Original sources

- [Use the Unity command-line interface (CLI)](https://docs.unity.com/en-us/unity-cli/use-unity-cli), last updated 2026-12-03.
- [Introduction to the Unity command-line interface (CLI)](https://docs.unity.com/en-us/unity-cli/unity-cli), last updated 2026-11-12.
- [Unity Editor and project commands for the Unity CLI](https://docs.unity.com/en-us/unity-cli/reference/editor-project-commands).
- [Unity CLI output formats and automation](https://docs.unity.com/en-us/unity-cli/reference/output-formats), last updated 2026-12-03.

Publisher: Unity Technologies. All pages were accessed 2026-12-05. The dates
above are page-update dates, not asserted publication dates.

## Findings

The standalone `unity` CLI manages Editors and projects without requiring the
Hub desktop app. The guide documents Windows 10 21H1 or newer, macOS 14 or
newer, and supported Linux distributions with glibc 2.31 or newer. It also
describes headless and package-manager installation. Consult its current
compatibility list rather than assuming every Linux distribution is supported.

`unity projects create MyGame --no-cloud` requests an unlinked local project.
By default creation links Unity Cloud and attempts additional setup. The guide
lists Pipeline, applicable Cinemachine, Run In Background and URP material
setup, plus authentication, Remote Config, and Cloud Save when linked. It
identifies `data.steps` as the JSON setup record. `--bare` omits default
scaffolding; the cloud choice remains separate.

The output reference documents JSON and NDJSON envelopes, error codes, and
progress frames. Piped default output is TSV. Failed JSON/NDJSON commands still
return a result on standard output, so consumers must inspect it.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Verification and limitations

The short introduction was read in full. Installation, compatibility,
creation, scaffolding, authentication, version-pinning, relevant command
catalog, and output-format sections were read; the complete command catalog
was not exhaustively audited. These rolling documents describe intended
behavior, not a local execution. Installed-version help and release notes can
be more specific about a command or error code.
