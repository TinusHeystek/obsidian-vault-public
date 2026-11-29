---
title: Kun Chen - no-mistakes
aliases:
  - no-mistakes research
tags:
  - source
  - ai-engineering
  - validation
visibility: public
publish: true
url: https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/README.md
accessed: 2026-11-29
revision: ffe70cb983ca80c650917dfca264cea5a05840d8
---

# Kun Chen - no-mistakes

## What it is

A Go CLI, local daemon, Git gate, TUI, and agent-facing interface for moving a
change through validation and PR delivery. It is not just a prompt or a claim
that AI-generated code will contain no mistakes.

The [gate model](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/concepts/gate-model.md)
adds a deliberately selected local bare-repository remote while retaining
`origin`. Accepted work is processed in a disposable worktree and forwarded to
the configured real target. Ordinary pushes outside that route are not thereby
universally prevented.

## Process and code cross-check

The [pipeline documentation](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/concepts/pipeline.md)
and [AllSteps implementation](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/internal/types/types.go)
agree on nine core phases:

`intent -> rebase -> review -> test -> document -> lint -> push -> pr -> ci`

Findings can require approval, receive bounded automatic fixes, be explicitly
skipped, or stop the run. Extra repository gates add checks; their presence does
not make model judgments infallible. A result containing skips needs a different
interpretation from an unqualified complete validation.

The [CI repair implementation](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/internal/pipeline/steps/ci_fix.go)
checks continuity with the reviewed head before directly publishing a repair.
It otherwise restarts validation from Review; `ci.revalidate_repairs` requests
re-review for every repair. Lineage checks protect a specific history contract,
not the semantic correctness of every repair.

## Dependencies and Windows

- **Use:** a release binary, Git, and a runnable supported agent CLI. Agent
  accounts/API quota remain separate from this MIT-licensed program.
- **PR/CI integration:** a suitable authenticated forge CLI, such as `gh` for
  GitHub. Some alternative agent routes require an ACP adapter.
- **State:** embedded SQLite and disposable worktrees; no separate database
  server is required.
- **Build from source:** [go.mod](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/go.mod)
  declares Go 1.25.0. That is not a requirement to install Go for a prebuilt binary.
- **Windows:** the [installation guide](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/start-here/installation.md)
  documents a native executable and a Task Scheduler managed daemon, with a
  detached-process fallback. It must be used from a terminal; installation is
  not merely copying a skill file.

## Side effects and privacy

`init` changes repository remotes/hooks, starts the daemon, and normally installs
a user-level agent skill. Runs can rebase, modify files, commit fixes, push,
create/update PRs, and continue monitoring remote CI.

The [trusted configuration reference](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/reference/repo-config.md)
describes reading executable gate settings from a freshly resolved default branch,
rather than allowing an arbitrary submitted branch to choose commands.

Review the [runner permission defaults](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/reference/global-config.md)
before adoption: some agent adapters default to reduced approval/sandbox prompts.
A disposable worktree is not an operating-system security sandbox.

Intent can be inferred from local agent histories on some entry paths. In contrast,
the current [agent skill](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/skills/no-mistakes/SKILL.md)
requires explicit intent when driving a new AXI run. Those are different paths,
not evidence that transcript discovery has disappeared.

The [environment reference](https://github.com/kunchenguid/no-mistakes/blob/ffe70cb983ca80c650917dfca264cea5a05840d8/docs/src/content/docs/reference/environment.md)
documents analytics enabled in official builds, an opt-out, and which metadata
is sent. Its analytics exclusions do not mean the selected cloud AI provider
never receives code or context. Evidence publishing and PR intent also require
review for sensitive material.

## Maintenance and evidence limits

- Source snapshot: 2026-11-27, MIT license.
- Latest non-prerelease observed: [v1.106.1, 2026-10-31](https://github.com/kunchenguid/no-mistakes/releases/tag/v1.106.1).
- Newer observed releases through v1.111.0 on 2026-11-05 are marked prerelease.
  Main-branch behavior must not be assumed identical to the stable installer.
- [[Sources/Videos/iQyg-KypKAA|The June workflow video]], especially
  [29:48](https://www.youtube.com/watch?v=iQyg-KypKAA&t=1788s), describes the
  author's intended review bottleneck reduction. It is an anecdotal workflow
  demonstration, not a comparative effectiveness benchmark.

This assessment used documentation and selected implementation paths, not a
complete code audit or a live gate run. No installer, daemon, or review backend
was executed.

## Fit and connections

The closest fit here is optional automation around existing branch/PR validation,
not replacement of the Obsidian vault or a blanket addition to shared instructions.
Pilot an isolated, non-sensitive repository before enabling autonomous delivery.

- [[Maps/Kun Chen AI Engineering|Comparison of the three tools]]
- [[Concepts/AI Engineering/Intent-bound delivery gates|Intent-bound delivery gates]]
- [[Concepts/Software Engineering/Risk-based review|Existing knowledge: risk-based review]]
