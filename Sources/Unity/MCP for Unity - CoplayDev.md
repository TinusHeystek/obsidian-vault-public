---
title: MCP for Unity — CoplayDev
aliases:
  - CoplayDev unity-mcp
tags:
  - source/repository
  - unity
  - third-party
  - mcp
url: https://github.com/CoplayDev/unity-mcp/blob/81542a7e86292b5c4c21b1782c5af23b567f45ce/README.md
repository: https://github.com/CoplayDev/unity-mcp
revision: 81542a7e86292b5c4c21b1782c5af23b567f45ce
publisher: CoplayDev
accessed: 2026-12-05
visibility: public
publish: true
---

# MCP for Unity — CoplayDev

## Original source

[MCP for Unity](https://github.com/CoplayDev/unity-mcp/blob/81542a7e86292b5c4c21b1782c5af23b567f45ce/README.md), CoplayDev, pinned source revision dated 2026-10-19, accessed 2026-12-05. The README identifies Aura as sponsor and maintainer.

## Findings

This is a **third-party project**, and its README explicitly says it is not
affiliated with Unity Technologies. The README advertises natural-language
Editor control through an MCP client and its package/server, Unity 2021.3 LTS
through 6.x, and Python 3.10+ with `uv`. It lists version 10.0.0 as released
2026-06-30. These are maintainer claims, not independently tested compatibility
or proof that the tool bootstraps a project on an empty machine.

MCP is a protocol; an MCP server is not automatically an official Unity tool.
This project is not a necessary dependency of Unity's standalone CLI.

## Concepts

- [[Concepts/Game Development/Unity command-line interfaces|Unity command-line interfaces]]
- [[Maps/Unity Agent-assisted Development|Unity agent-assisted development]]

## Verification and limitations

The README, requirements, quickstart, and non-affiliation disclaimer were read.
There was no installation, benchmark, end-to-end trial, or third-party security
review, and no recommendation to install this tool follows from the source.
