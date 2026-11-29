---
title: Matt Pocock Skills - Collection Research
aliases:
  - AI Hero skill collection research
tags:
  - source
  - agent-skills
  - research
visibility: public
publish: true
url: https://www.aihero.dev/skills
accessed: 2026-11-29
repository: https://github.com/mattpocock/skills
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
plugin_version: 1.3.2
---

# Matt Pocock Skills - Collection Research

## Scope and navigation

The [AI Hero skills landing page](https://www.aihero.dev/skills) links to the
author's source repository. This research inventories the current files at
[revision 255351f](https://github.com/mattpocock/skills/tree/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777),
not every skill the author has ever published.

Start at [[Maps/Matt Pocock Skills|the complete skill catalog]]. Each skill has
its own source record with its process, outputs, requirements, context-file
references, and limitations. Reusable ideas are linked as separate concept notes.
No upstream skill or supporting script was executed or installed for this research.

## Inventory and maintenance status

| Bucket | Skills | What the source establishes |
| --- | --- | --- |
| Engineering | 20 | Promoted code-work collection. |
| Productivity | 7 | Promoted non-code workflow collection. |
| Miscellaneous | 4 | Frozen/unmaintained; not in the plugin. |
| In progress | 8 | Public beta work; excluded from the plugin and promoted docs. |
| Deprecated folder | 0 | Empty; deleted historical skills are not current entries. |
| **Total** | **39** | All current `SKILL.md` entries, including unpromoted ones. |

The [plugin manifest](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.claude-plugin/plugin.json)
is version **1.3.2** and lists exactly **27 promoted skills**. A full repository
inventory is therefore larger than a managed-plugin installation. This is a
packaging fact, not a quality ranking or a measured performance result.

The individual skill bundles contain **70 supporting files**: 28 Markdown
references, 38 agent-adapter YAML files, three shell scripts, and one CJS
configuration. Adapter metadata is not interchangeable with runtime behavior.
Human-facing docs and shared repository policies provide additional context.
The beta `software-factory` entry has no `agents/openai.yaml` in this snapshot;
the adapter count is intentionally 38, not an assumed one-per-skill 39.

The coverage audit accounts for all **109 skill-bundle files**, **27 matching
human-facing docs**, the archived conflict-resolution page and repository triage
labels document, plus **29 shared metadata/policy files**. Changelog entries were
consulted selectively for naming and removal history, not treated as current
instructions.

Maintenance classifications come from
[SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md),
the [beta README](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/README.md),
and the [frozen-misc policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/frozen-misc-skills.md).
The author shipping a skill does not establish that it works on every host.

## Shared context that changes interpretation

- **Invocation and composition:** The author's
  [invocation convention](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/invocation.md)
  distinguishes user-only orchestrators from model-reachable reusable disciplines.
  Local host permissions remain authoritative; source instructions do not grant them.
- **Hard versus soft prerequisites:** The
  [setup-pointer decision](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md)
  separates skills needing concrete tracker/label mappings from ones that merely
  benefit from domain documents. A glossary pointer is not active domain modeling.
- **Distribution and versioning:** The
  [install reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/install-block.md)
  distinguishes managed bundles from editable copies. The
  [distribution ADR](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/adr/0002-ship-as-a-claude-code-plugin.md)
  has dated updates: its early decision to defer Codex support was subsequently
  revised. Its heading alone is not the current compatibility statement.
  Update behavior is reported from that documentation, not independently tested
  here; the install reference itself says its Copilot auto-update settings entry
  had not been exercised by the maintainer.
- **Docs are a navigation layer:** The
  [docs-writing reference](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.agents/writing-docs.md)
  treats human-facing pages as aids for choosing a skill, not copies of its runbook.
  Our research retains author attribution and evidence limits rather than adopting
  that project's publishing voice.
- **Tracker support:** The
  [tracker policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/mainstream-issue-trackers-only.md)
  provides first-class GitHub, GitLab, and local-Markdown templates. A prose
  customization for another tracker is not a tested built-in integration.
- **Author preferences are not universal rules:** Policies concerning
  [question interfaces](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/native-question-tool.md),
  [question counts](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/question-limits.md),
  [harness name collisions](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/harness-name-collisions.md),
  and [subagent recursion](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/subagent-recursion.md)
  explain upstream design choices. They do not override a consuming workspace's
  question tools, authorization gates, or concurrency limits.
- **Customization remains local work:** The
  [contribution guidance](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/CONTRIBUTING.md)
  and [new-skill policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/new-skills.md)
  describe a deliberately curated project, not a promise to maintain every user's fork.
- **Read the rationale as well as a proposed optimization:** The
  [writing-guide loading policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/lazy-load-writing-for-agents.md)
  says retrospective assessment needs that guide even before an edit. The
  [setup verification policy](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/.out-of-scope/setup-skill-verify-mode.md)
  favors asking the existing setup workflow for a verification-only pass rather
  than adding a second verification entry point. Both are author design decisions,
  not general evidence that lazy loading or dedicated checks are bad.

## Website differences and historical names

The landing page's featured labels include `domain-model`, `to-prd`, and
`to-issues`; those are not current skill-directory names in this snapshot.
Use the catalog's actual names rather than assuming old labels still install.
The [changelog](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/CHANGELOG.md)
explicitly documents `to-prd -> to-spec` and the consolidation of `to-plan` and
`to-issues` into `to-tickets`.

The archived `resolving-merge-conflicts` docs page is not a fortieth current skill.
The changelog records its removal without a dedicated replacement.

All six category-overview URLs linked from the live landing page returned
HTTP 404 during this research: Getting Started, The Main Flow, Shaping,
Engineering, Productivity Skills, and Reference Skills. Their absence was not
filled with invented page contents; pinned repository skill files and docs
were used instead.

## What reading the full context changed

The review recorded **14 text-level disagreements or ambiguities**. These are
not 14 reproduced runtime bugs. The per-skill records retain both the claim and
the evidence rather than silently harmonizing them.

| Record | Difference that matters |
| --- | --- |
| [[Sources/Skills/Matt Pocock/diagnosing-bugs\|diagnosing-bugs]] | Core instructions include redaction requirements, although the human-facing FAQ says that guidance has not shipped. Presence of an instruction is not proof of effective redaction. |
| [[Sources/Skills/Matt Pocock/setup-matt-pocock-skills\|setup]] and [[Sources/Skills/Matt Pocock/triage\|triage]] | Docs describe missing label creation, but the setup core now requests creation of missing configured state labels. That is a real write-side effect, not merely a documentation output. |
| [[Sources/Skills/Matt Pocock/tdd\|tdd]] | The core requests per-seam catch/miss notes, makes design guidance conditional, and explicitly assigns refactoring to review. Some docs/metadata describe older requirements or conventional red-green-refactor. |
| [[Sources/Skills/Matt Pocock/codebase-design\|codebase-design]] | The alternative-design context uses generic fresh subagents rather than the specific Agent-tool spelling claimed in the docs. |
| [[Sources/Skills/Matt Pocock/improve-codebase-architecture\|architecture improvement]] | Core behavior includes selected glossary/ADR writes. Its single-file HTML scaffold also downloads external assets, so single-file packaging is not offline self-containment. |
| [[Sources/Skills/Matt Pocock/prototype\|prototype]] | Current guidance favors nearby code or existing UI routes; a separate prototype directory is not the universal case. |
| [[Sources/Skills/Matt Pocock/wizard\|wizard]] | The template's progress display is a stage count, not the time estimator or full configuration summary described in its docs. |
| [[Sources/Skills/Matt Pocock/teach\|teach]] | Current instructions request varied correct-answer positions despite a docs claim that this is unaddressed. The instruction does not prove the reported bias is fixed. |
| [[Sources/Skills/Matt Pocock/setup-ts-deep-modules\|setup-ts-deep-modules]] | Prose describes four rules, while the bundled configuration contains five forbidden entries. Inspect the actual configuration before adopting it. |
| [[Sources/Skills/Matt Pocock/scaffold-exercises\|scaffold-exercises]] | Its variant overview and lint summary leave solution-only validity ambiguous; this is also a frozen skill. |

Two additional discovery/layout cautions are documented in the relevant records:
the `teach` glossary format exists without a direct core link, and beta
`chief-of-staff` sibling references may assume a flattened installed layout.
Neither means the supporting file was skipped in this research.

## Evidence limits and adoption

These sources establish **what the instructions request**, their interfaces,
and their supporting context. They are not controlled evaluations of quality,
cost, safety, productivity, or cross-host compatibility.
Historical user reports, private author workspaces, and external framework
claims quoted by the docs were not independently investigated. Those limits
are separate from complete coverage of the pinned skill bundles themselves.

Before adapting a skill, choose an observed problem, compare it with existing
workflow, inspect prerequisites and side effects, and test a small representative
case. Credentials, repository writes, publishing, background processes, and
delegation still require the consuming environment's normal authorization.
Reading this collection does not install it or change standing instructions.

Original source material is
[MIT-licensed](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/LICENSE),
copyright 2026 Matt Pocock. These notes paraphrase the source and link to it;
they do not republish the instruction files, scripts, or templates.

## Connections

- [[Concepts/Knowledge Management/Curated skill maintenance and adoption|Distinguishing usefulness, distribution, and operational authority]]
- [[Maps/Matt Pocock Skills|All 39 skill research records]]
- [[Maps/AI-assisted Development|AI-assisted development]]
- [[Maps/Learning and Knowledge Work|Learning and knowledge work]]
- [[Sources/Videos/mU8WKII1gpk|Earlier interview research]]
