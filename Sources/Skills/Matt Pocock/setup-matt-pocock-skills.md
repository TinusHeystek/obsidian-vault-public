---
title: Matt Pocock - setup-matt-pocock-skills
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - setup-matt-pocock-skills

## Purpose and process

Configure repository-specific tracker operations, triage vocabulary, and domain
documentation pointers without modifying the shared skills. The
[core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/SKILL.md)
inspects the remote, existing steering/configuration, legacy glossary names,
and actual monorepo signals. It proposes choices and drafts before writing
`docs/agents` configuration and an agent-skills pointer block.

Tracker selection follows the real workflow: GitHub, GitLab, local files, or a
described alternative. Triage configuration is omitted when that skill is absent.
Single-context documentation is the default, not a request to create empty
glossaries. Existing `CLAUDE.md` takes precedence over `AGENTS.md`, which may
misroute pointers for another harness.

Dependencies vary: GitHub uses authenticated `gh`, GitLab uses `glab`, and local
tracking needs neither remote. Hosted setup verifies a reachable project and can
initialize Git or add a remote when missing. Other side effects include offered
legacy renames, config edits, and creation of missing configured state labels.
The website's claim that labels are never created contradicts this core.
This is a prompt-guided configurator, not a deterministic installer or a global
preferences service. Its broad onboarding description should not turn every
standalone reference into a hard setup dependency.

## Supporting contexts

- [domain.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/domain.md): passive glossary/ADR consumer rules; missing documents are tolerated.
- [issue-tracker-github.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md): `gh` adapter, native dependencies/sub-issues with versioned CLI and API fallbacks, target-repository safeguards, optional external PR surface, and map operations.
- [issue-tracker-gitlab.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/issue-tracker-gitlab.md): `glab` adapter; separate MR numbering, notes-before-close, tier-dependent native blocking with text fallback.
- [issue-tracker-local.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md): per-ticket Markdown, status/comments, numeric blockers, and claim/answer conventions.
- [triage-labels.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/triage-labels.md): five-role mapping seed, not tracker implementation.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/setup-matt-pocock-skills/agents/openai.yaml): display metadata and explicit-only policy.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/setup-matt-pocock-skills.md): onboarding explanation and stale label-creation discussion.

## Reusable connections

[[Concepts/Software Engineering/Context engineering]] ·
[[Concepts/Software Engineering/Issue triage]] ·
[[Concepts/Software Engineering/Domain language and decision records]]

Configuration prose specifies integration behavior; it does not prove adapter compatibility.
