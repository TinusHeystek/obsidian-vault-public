---
title: Matt Pocock - wizard
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wizard/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: current
---

# Matt Pocock - wizard

## Purpose and process

Generate a human-operated Bash procedure for steps an agent genuinely cannot
perform, such as dashboard access, credential capture, or a manual cutover.
The [core](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wizard/SKILL.md)
first inspects configuration and CI references, confirms ordered stages and
value destinations, and verifies the exact human journey rather than inventing
dashboard instructions.

The generated script reuses a fixed helper library and customizes only stages.
Generation ends with syntax checking, optional ShellCheck, static tracing, and
human handoff—not an end-to-end agent run. One-off procedures are ephemeral;
committing a repeatable setup path is a separate proposed action.

Runtime needs Bash and common Unix utilities, including `mktemp`; Windows needs
a compatible shell, with WSL/Windows URL-opening fallbacks rather than native
PowerShell execution. Authenticated `gh` enables remote secret/variable writes;
missing access records warnings instead of failing those operations.

Hidden entry reduces terminal exposure, not all credential risk. The template
writes plaintext dotenv values, preserves an existing file's mode, and follows
symlinks. Newly created dotenv files use restrictive permissions, but temporary
files and destinations still deserve review. Irreversible actions depend on
authored confirmation gates, not a universal rollback mechanism. The helper
displays stage counts, not a measured time estimate.

## Supporting contexts

- [template.sh](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wizard/template.sh): executable helper behavior for browser opening, hidden prompts, rerun defaults, dotenv replacement, `gh` writes, confirmations, and a parsed-before-run stage function. `set_var` successes are not tracked in the final written-secret list.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/wizard/agents/openai.yaml): display metadata.
- [Website context](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/docs/engineering/wizard.md): generation/runtime distinction and no back button; “time remaining” overstates the actual template.

## Reusable connections

[[Concepts/Software Engineering/Continuous integration and delivery]] ·
[[Concepts/Software Engineering/Risk-based review]] ·
[[Sources/Skills/Matt Pocock/setup-matt-pocock-skills]]

The source specifies a setup experience, not a security guarantee or authorization to change infrastructure.
