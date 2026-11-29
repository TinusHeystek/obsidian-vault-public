---
title: Curated skill maintenance and adoption
aliases:
  - Skill lifecycle and adoption
tags:
  - knowledge-management
  - agent-skills
  - maintenance
visibility: public
publish: true
updated: 2026-11-29
---

# Curated skill maintenance and adoption

## Core idea

A useful instruction file, a supported distribution, and permission to perform
its actions are three different things. Evaluate the fit of a skill separately
from how it is installed, updated, and constrained in the consuming workspace.

## Evidence and limits

- The [[Sources/Collections/Matt Pocock Skills|Pocock collection research]]
  distinguishes 39 repository skills from the 27 entries actually listed in the
  [managed plugin manifest](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.claude-plugin/plugin.json).
  Finding a file in a repository is not equivalent to finding a maintained plugin feature.
- Its [scope policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md)
  asks for an observed failure and a fit with the author's philosophy. Some
  workflow-specific changes belong in a consuming project or fork instead.
- The [install reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/install-block.md)
  separates managed, read-only bundles from editable copies. A maintained fork
  and an automatically refreshed bundle create different update obligations.
- **Research synthesis:** A process described by a skill is not evidence that
  the process improved outcomes, nor authorization to use its tools. Local
  permissions and [[Concepts/Software Engineering/Agent evaluation|representative evaluation]]
  still matter.

## Practical use

Before adapting a skill, record:

1. The observed problem and why existing instructions do not already solve it.
2. The exact upstream revision and whether the skill is promoted, frozen, or beta.
3. Its tool, host, project-configuration, and data-access assumptions.
4. Which update route owns the installed text and who will maintain deviations.
5. A small success case and failure case, including consequential side effects.

This is an adoption checklist derived from the source distinctions, not an
instruction to install the collection or replace a project's existing workflow.

## Connections

- **Broader:** [[Maps/Matt Pocock Skills|Matt Pocock Skills research]]
- **Related:** [[Concepts/Software Engineering/Agent evaluation|Agent evaluation]]
- **Related:** [[Concepts/Software Engineering/Agent feedback loops|Improving the environment after failures]]
- **Related:** [[Sources/Collections/Matt Pocock Skills|Collection evidence and maintenance boundaries]]
