---
title: Agent-driven Unity project creation
aliases:
  - Conversational Unity project scaffolding
tags:
  - unity
  - agents
  - project-creation
visibility: public
publish: true
---

# Agent-driven Unity project creation

## Idea

An agent can translate a person's project request into explicit CLI operations;
the standalone CLI itself is not documented as a natural-language interface.
Unity's official `new-unity-project` skill describes an idea-to-running-project
flow, but its opinionated defaults include cloud linkage, diagnostics, player
identity, and additional game systems. A skill's instructions are evidence of
its intended workflow, not permission to accept terms or perform cloud writes.
[[Sources/Unity/Unity agent plugins and skills|Pinned Unity skills]]

## Documented creation and defaults

Unity documents a local-only creation command:

```shell
unity projects create MyGame --no-cloud
```

Without `--no-cloud`, creation defaults to linking Unity Cloud and requires a
signed-in user; that default can create a cloud project entry. A signed-out run
or service-account authentication fails with exit 3 before default cloud-linked
creation. The CLI guide says the initial link does not upload local files,
assets, or settings, but linked creation can separately create Remote Config
server-side settings.
`--bare` skips default scaffolding; it does **not** disable cloud linking or
requested source-control operations. `--bare --no-cloud` requests a template-only,
unlinked project, not a guarantee of zero network traffic. A valid license and
any software-terms decisions remain separate prerequisites.
[[Sources/Unity/Unity CLI documentation|Unity CLI guide]] ·
[[Sources/Unity/Unity agent plugins and skills|Project and template reference]]

For supported Unity 6+ Editors, normal creation attempts to add Pipeline. It
also adds Cinemachine for applicable 3D projects, enables Run In Background,
and sets the URP material version when applicable. A successful cloud link can
add player authentication, Remote Config, and Cloud Save, including a possible
server-side `liveops_enabled` switch. `--bare` omits these additions. Existing
template content and unsupported versions can change which steps apply.

## A fully specified example

The following commands are **documentation-based examples, not executions**.
The Editor version is illustrative, not a latest-patch recommendation or a
detected installation. Check the installed version's help and discover its
available templates before using any example.

```shell
unity templates --editor-version 6000.3.7f1 --brief --format json
unity projects create AgentGame --output-dir ./UnityProjects --editor-version 6000.3.7f1 --template com.unity.template.urp-blank --no-cloud --non-interactive --format json
```

The project name and output directory determine a new or empty destination;
hidden files count. `--template` can select a registered ID, an archive, or a
directory. Supply the name, parent directory, Editor version, template, cloud
choice, and machine output explicitly: the pinned reference warns that
`--non-interactive` alone does not suppress every terminal prompt. The CLI may
need a template download, and an unreadable license state is not proof of an
active license. [[Sources/Unity/Unity agent plugins and skills|Project and template reference]]

Read `data.steps`, warnings, and package state, not just exit code 0: a setup
step can fail while the project remains usable. A failed cloud link can leave a
local project; some explicitly requested cloud-project failures return a nonzero
result while retaining local files. Inspect the result before attempting another
mutation. [[Sources/Unity/Unity CLI documentation|CLI guide]] ·
[[Sources/Unity/Unity agent plugins and skills|Pinned command reference]]

## A possible conversational request

> Create a local-only Unity 6 URP 3D prototype named AgentGame. Use a verified
> compatible Editor and template. Do not link Unity Cloud, publish, buy assets,
> accept terms, or change credentials without my approval. Read installed CLI
> help, use JSON, report setup warnings, and verify compilation and a small
> playable behavior.

This prompt illustrates a proposed agent-mediated workflow. It was not tried;
it does not establish voice input, a particular agent adapter, or fully
hands-off creation. A later evaluation should check the created files and
resolved packages, wait for the intended Editor, verify compilation and
relevant tests, and observe the requested gameplay. A scaffold or screenshot
alone does not prove a playable behavior.

## Connections

- **Broader:** [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]
- **Related:** [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- **Next:** [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- **Safety:** [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Sources

[[Sources/Unity/Unity CLI documentation]] ·
[[Sources/Unity/Unity CLI release history]] ·
[[Sources/Unity/Unity agent plugins and skills]]
