---
title: Unity Gaming Services CLI
aliases:
  - UGS CLI
tags:
  - source/documentation
  - unity
  - ugs
url: https://docs.unity.com/en-us/services-cli/2.0.0
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity Gaming Services CLI

## Original sources

- [Unity Gaming Services CLI — Overview](https://docs.unity.com/en-us/services-cli/2.0.0), last updated 2026-10-01. The maintained [original overview link](https://services.docs.unity.com/guides/ugs-cli/latest/general/overview) resolves to this documentation.
- [Unity Gaming Services CLI — Install the CLI](https://docs.unity.com/en-us/services-cli/2.0.0/manual/general/get-started/install-the-cli), last updated 2026-10-01.
- [UGS CLI repository README](https://github.com/Unity-Technologies/unity-gaming-services-cli/blob/7676145084149af42a82d5b8c30162c74337c614/README.md), pinned repository revision dated 2026-11-16.
- [UGS CLI Reference — Unity build-live-game skill](https://github.com/Unity-Technologies/skills/blob/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3/skills/build-live-game/references/ugs-cli.md), pinned to a different skills repository revision.

Publisher: Unity Technologies. All sources were accessed 2026-12-05. The
service documentation identifies version 2.0.0; update and revision dates are
not asserted publication dates.

## Findings

The Services CLI manages Unity Gaming Services resources and deployments; it
is distinct from local Editor-project scaffolding. The install guide and
repository README document a standalone `ugs` executable. The current pinned
Unity skill recommends the managed Unity CLI plugin route, `unity ugs`; its
preference does not erase the standalone route. The skill describes UGS CLI
2.0.0+ for Hub authentication.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Verification and limitations

The overview, installation and compatibility guidance, repository README,
and relevant managed-plugin, authentication, and deployment sections were
read. Building the public source can require inaccessible internal dependencies.
No service account, cloud resource, installation, or deployment was tested.
