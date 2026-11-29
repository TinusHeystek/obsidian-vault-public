---
title: 'Matt Pocock - setup-pre-commit'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/setup-pre-commit/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: frozen/unmaintained
---

# Matt Pocock - setup-pre-commit

## Purpose and process

This setup recipe adds a local commit-time quality gate using Husky, lint-staged, and Prettier. It detects the package manager from lockfiles, installs development dependencies, initializes Husky, configures staged-file formatting, and then runs existing type-check and test scripts. If those scripts are absent, it omits them and reports the gap rather than inventing checks.

The formatting stage touches only staged files and skips unsupported formats. Type-checking and tests are full-project commands afterward. Existing Prettier configuration is retained; defaults are supplied only when none exists.

## Dependencies and limits

Dependencies include a JavaScript package manager, Git, Husky's assumed v9-or-later hook conventions, and the repository's own verification scripts. No separate skill is invoked. Setup changes manifests, lockfiles, hook files, the prepare script, and potentially formatted content.

The recipe ends by staging all changes and committing as a smoke test. That broad action requires independent review and commit approval; it was not performed. Local hooks are not remote enforcement and do not replace CI or protected branches.

Upstream labels misc frozen and unmaintained, excludes it from the plugin, and closes misc issues. Version-sensitive commands should therefore be rechecked before adapting this historical recipe.

Related idea: [[Concepts/Software Engineering/Continuous integration and delivery|Continuous integration and delivery]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/setup-pre-commit/SKILL.md): package-manager detection, hook order, verification, and commit side effect.
- [OpenAI adapter](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/misc/setup-pre-commit/agents/openai.yaml): interface metadata only.
- [SCOPE.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/SCOPE.md): maintenance boundary.
