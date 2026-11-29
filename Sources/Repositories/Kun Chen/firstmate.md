---
title: firstmate
aliases:
  - Kun Chen firstmate
  - Firstmate agent distro
tags:
  - source/repository
  - ai-engineering
  - agent-orchestration
visibility: public
publish: true
url: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/README.md
repository: https://github.com/kunchenguid/firstmate
revision: 2d15e1b005b998ff67e5027ed51b91e0b443960c
accessed: 2026-11-29
license: MIT
---

# firstmate

Part of [[Maps/Kun Chen AI Engineering]].

## What it is

**A portable agent operating environment, not a new model or self-contained orchestration application.** A supported coding-agent harness runs inside the cloned repository and adopts its supervisor instructions. Markdown contracts and conditional skills provide judgment and procedure; Bash helpers, harness hooks/extensions, external CLIs, and a session backend provide actual execution. “Not a CLI” does not mean “instructions only”: substantial executable coordination code is bundled. [README][readme] · [Vision][vision]

The intent is one person communicating with one first mate, rather than continuously switching among worker sessions. This is a single-operator command layer, not a human-team collaboration system. `AGENTS.md` is the supervisor entry point; `CLAUDE.md` imports it. `.agents/skills/` contains Firstmate-internal procedures, including project intake and harness adapters. The separate public `skills/stow` is a standalone knowledge-capture skill, **not an installer for the whole fleet**. These were inspected as source data, not adopted as this research session's instructions. [Supervisor][agents] · [Harness router][harness] · [Standalone stow][stow]

## Architecture and task ownership

1. **Intake:** resolve the intended outcome, project, ship versus scout shape, concrete delivery mode, and merge autonomy. A brief separates the user's intent from supervisor-added implementation specifications. Ship mode is explicit; conditional project policy must first resolve to `no-mistakes`, `direct-PR`, or `local-only`. The registry's posture is not a substitute for the task contract. [Brief generator][brief] · [Project intake][projects]
2. **Dispatch:** launch a verified harness at a recorded backend endpoint and acquire an isolated worktree. Treehouse supplies pooled Git worktrees for session-only backends; Orca supplies its own. Representative spawn code checks physical isolation and waits for consecutive matching working-directory observations before accepting a new Treehouse endpoint. Relaunch reuses the recorded copy rather than silently starting elsewhere. [Spawn implementation, lines 6111–6200][spawn]
3. **Supervise:** workers append status events and receive steering through durable inbox records; terminal delivery is a notification, not the only copy of the message. `fm-send.sh` requires explicit `FM_HOME`. A Bash watcher classifies lifecycle/activity evidence, waits or polls, and wakes the supervisor on actionable changes. Hooks and turn-end guards vary by harness. “Zero-token” describes the waiting/classification component, **not free model supervision, tests, network calls, or completed work**. [Send][send] · [Watcher][watch] · [Architecture][architecture]
4. **Deliver:** a ship produces a PR or approved local-ready branch; a scout produces `data/<id>/report.md` and does not publish. No-mistakes owns its selected validation pipeline; direct-PR intentionally omits that pipeline. Merge autonomy (`+yolo`) is separate from delivery rigor. A report, diagnosis, or green check does not itself grant permission. [Supervisor, sections 7–8][agents]
5. **Reconcile and clean up:** preserve task identity, endpoint, worktree, delivery contract, pending decisions, and outcomes on disk. Startup locks the home before mutable recovery, composes a digest, and defers network checks. Teardown has landed-work and unresolved-decision refusal paths. A scout's disposable worktree is not its durable deliverable. These are implemented design boundaries, not a guarantee against data loss. [Startup][startup] · [Teardown][teardown]

### Persistent secondmates and remote operation

Optional secondmates are persistent domain supervisors, each with a separate `FM_HOME`, charter, registries, projects, state, and lock. Their scope routes work; it does not imply exclusive ownership of every clone. The main first mate supervises its direct reports, while each secondmate supervises its own workers. They are idle by default, not authorized to invent work whenever the queue empties. `local-only` delivery stays in the main home. [Architecture, “Optional secondmates”][architecture]

A remote secondmate is an **entire home on the remote host**, not just a local pane running arbitrary SSH commands. Remote entrypoints accept encoded arguments for allowed helper scripts; ordinary remote commands use an account-owned job worker. Remote mate endpoints use Herdr or Rex, with persistent server requirements. The remote account needs its own tools, authenticated harness, and reachable project origins. macOS adds GUI-login/LaunchAgent requirements; Linux uses the queue protocol without that Aqua-session dependency. An unreachable remote is treated as unknown, not permission to create a replacement locally. [Remote secondmates][remote]

### Durable state is distributed, not one magic database

`data/` holds briefs, reports, backlog, preferences, and learnings; `state/` holds runtime metadata, status logs, steering inboxes, and wake coordination; `config/` holds home-local choices; backend sessions and no-mistakes records also matter. Status lines are events, not authoritative current-state snapshots. Startup reconciles these sources. The default documented backlog integration is tasks-axi with Markdown; configurable adapters exist. Do not equate this with the Grok Bot video's SQLite implementation. Gitignored/private-by-convention state is neither encryption nor backup. [Configuration][configuration] · [Architecture, “Restart-proof”][architecture]

## Dependencies: runtime versus development

| Layer | What the pinned source requires or documents |
|---|---|
| Agent host | A supported authenticated terminal harness and its provider access. README recommends Claude Code, Grok, and Pi; other supported primaries have different continuity mechanisms. Copilot is **not listed** in the inspected verified-adapter catalogue. |
| Shell/runtime | Bash and Unix-style process/filesystem tools; Node.js, Git, authenticated `gh`; the inspected spawn permission parser also invokes Perl. This is not a PowerShell implementation. |
| Universal ecosystem | Documented requirements include no-mistakes ≥1.46.0, compatible gh-axi, chrome-devtools-axi, tasks-axi, and quota-axi. These are runtime/operator tools, not merely build dependencies, even though a particular delivery path may not exercise all of them. |
| Backend | Default tmux plus Treehouse; Herdr adds its CLI and jq plus Treehouse. Orca supplies both endpoint and worktree. Other adapters have their own CLI, version, socket, and authentication constraints. Treehouse requires ≥3.0.1 plus lease/root capabilities where used. |
| Optional features | Relay adds curl/jq and pairing credentials; record export adds Python 3; some Herdr features add Python 3; remote operation adds OpenSSH and the remote toolchain. Lavish is optional presentation infrastructure with a plain-text fallback. |
| Development/validation | ShellCheck and actionlint are pinned by the lint scripts; Bash behavior tests, backend-specific lanes, and no-mistakes contribution attestation support development. No firstmate application build is needed simply to read/clone the distro. Dependencies of external tools were not recursively audited. |

[Toolchain configuration][configuration] · [Bootstrap][bootstrap] · [Lint definition][lint] · [Contribution conventions][contributing]

## Approval, installation, and side effects

**High-impact distinction: human merge approval is not tool sandboxing.** The actual spawn parser defaults Claude to `--dangerously-skip-permissions` and Codex to `--dangerously-bypass-approvals-and-sandbox`. Claude `auto`, Codex model-reviewed approval, and Codex `restricted` are configurable alternatives with documented limits. Codex restricted mode can require approvals even for status-channel writes, Git metadata, or network operations, and is not inherited into secondmate homes. T3 runs its supported providers at full access and refuses incompatible restricted choices. [Spawn, lines 846–920][spawn] · [Permission configuration][configuration]

The policy asks consent before installing/upgrading tools, destructive actions, and ordinary merges; `+yolo` is explicit project-scoped standing merge authority. The bootstrap **install subcommand itself executes the selected install commands**; its consent depends on the operator/agent workflow, not an interactive confirmation implemented inside that loop. Install paths include global npm packages, `setup hooks` for some AXI tools, package-manager installs, and downloaded shell installers for Treehouse/no-mistakes. Do not treat “clone and launch” as no-side-effect setup. [Bootstrap, lines 872–878 and 1463–1480][bootstrap]

Even without an install, normal startup can write configuration/state, reconcile backlog, synchronize project clones, fetch/fast-forward safe branches, prune branches under its guards, and recover/converge secondmates. Dispatch creates worktrees, processes, hook/config artifacts, and may initialize no-mistakes in registered projects. Some harness wiring reaches normal user-level harness homes, including Grok hooks. Approved remote repair can install/reload persistent workers and macOS LaunchAgents. Opt-in Relay introduces public X/Discord output; it is not required for local orchestration. [Startup][startup] · [Bootstrap][bootstrap] · [Remote setup][remote] · [Hook configuration][configuration]

Worktrees separate task copies, **not host permissions, credentials, networking, package caches, or all shared Git metadata**. The first mate's mostly-read-only project role and guarded scripts are useful workflow controls, not evidence of an OS security boundary. No runtime, performance, or security guarantees were established here.

## Windows and this workflow

- README advertises macOS/Linux. Most orchestration is Bash; no native PowerShell-first deployment was verified.
- Native Windows is not wholly ignored: the lane-vitals helper has explicit Git Bash/MSYS branches using `powershell.exe`; session locking bridges native Windows process identity. Those are component-level portability evidence, **not full-fleet certification**. [Vitals][vitals] · [Session locks][locks]
- WSL2 is a more plausible evaluation environment than assuming the default tmux stack runs in PowerShell. The docs describe WSL2 host-memory integration, and spawn code mentions observed tmux/WSL working-directory races. This research did not install or validate WSL, tmux, Treehouse, hooks, or authentication.
- cmux and Paseo are explicitly macOS-only in the architecture guide. Experimental backend availability does not establish a working native Windows alternative. [Architecture, “Runtime session backends”][architecture]
- For Windows VS Code/Copilot with the Research vault and `.base`, use this as a **design reference first**, not a drop-in Copilot extension or skill. Keep upstream operational instructions out of `.base`'s automatically loaded instruction paths. Borrow scoped task briefs, independent delivery/approval fields, durable outcomes, and restart reconciliation without inheriting mandatory delegation or permission-bypass defaults.
- Any later trial should use a separately approved disposable home/project and a supported harness/backend, with explicit provider-cost, credential, hook-write, publishing, and permission-mode decisions. No installation or integration was performed.

## Video relationship: claims versus current code

Evidence below is from **automatic English captions**, not visual inspection. Videos predate the pinned November 29 source; captions can misrecognize names and omit UI details.

| Video/time | What the narration supports | Boundary |
|---|---|---|
| [Grok Bot, 03:31–05:33](https://www.youtube.com/watch?v=_cVWs9pPFDI&t=211s) | One FirstMate bot mediates the other bots; Kun says it borrowed from the open-source project and uses skills and a local SQLite task store. | This is a Grok Bot adaptation, not proof the pinned Bash distro uses SQLite or identical runtime APIs. |
| [Grok Bot, 07:00 and 07:54–08:54](https://www.youtube.com/watch?v=_cVWs9pPFDI&t=420s) | He requests another triage worker for Headless and narrates its creation/routine, returning to the first mate rather than interacting with it directly. | A narrated workflow example, not independently verified bot completion or an instruction to create a bot here. |
| [Grok Bot, 08:58–10:25](https://www.youtube.com/watch?v=_cVWs9pPFDI&t=538s) | `VISION.md` records desired direction and boundaries for triage/merge judgment; he describes using hypothetical changes to elicit those boundaries. | A vision improves adjudicable intent; it is not executable authorization or a substitute for tests/review. |
| [High Throughput, 01:03–01:35](https://www.youtube.com/watch?v=MSbacZ99E14&t=63s) | One agent orchestrates the others; he describes cloning Firstmate and launching Pi/Claude Code in that directory. | Confirms the operating model, not absence of runtime/toolchain setup. |
| [High Throughput, 22:14–24:28](https://www.youtube.com/watch?v=MSbacZ99E14&t=1334s) | Domain secondmates reduce the main supervisor's load and retain their own memory/instructions/crews. | Current source adds precise home, routing, and recovery contracts; no throughput benchmark follows from narration. |
| [High Throughput, 38:13–39:40 and 51:20–51:25](https://www.youtube.com/watch?v=MSbacZ99E14&t=2293s) | Project-specific direct-PR/YOLO choices and a no-mistakes task with YOLO merging are described. | These are Kun's grants for particular projects, not this user's permission defaults. |

Parent video-source notes own capture provenance and the full video records.

## Maintenance, limits, and reusable lessons

The cache resolves to `2d15e1b005b998ff67e5027ed51b91e0b443960c`, committed November 29, 2026, with a watcher/ShellCheck test-fix subject referencing #8859. This establishes recent pinned source activity, not stability. Initial release-list evidence supplied with this research returned no release; **no stable release/version was verified**. MIT licensing does not settle the licenses of external tools. Star counts are discovery context, not quality evidence.

Harness adapters and backends have unequal verification: tmux is the reference, Herdr has a dedicated required lane, several others are experimental, and real credential tests are opt-in. Vendor hooks, flags, busy-state signals, process identity, and UI-backed adapters are compatibility surfaces that can change. Current documentation is detailed but cannot prove behavior on this machine. [Backend configuration][configuration] · [Herdr limits/setup][herdr]

**Useful to retain:** durable task/decision records; explicit outcome and delivery contracts; separation of intent from implementation suggestions; worktree identity before launch; one accountable human interface; script-owned exact mechanics with agent-owned judgment; permission configuration considered separately from merge authority. **Do not import wholesale:** a compulsory fleet for every small task, public Relay, automatic updates, or broad worker permissions.

Scope: targeted static inspection of the files cited below and representative implementation sections, plus bounded caption excerpts. No exhaustive source audit, execution of upstream scripts, dependency restore, live fleet test, or security assurance.

## Pinned primary-source references

[readme]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/README.md
[vision]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/VISION.md
[agents]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/AGENTS.md
[harness]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/.agents/skills/harness-adapters/SKILL.md
[projects]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/.agents/skills/project-management/SKILL.md
[stow]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/skills/stow/SKILL.md
[architecture]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/docs/architecture.md
[configuration]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/docs/configuration.md
[remote]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/docs/remote-secondmates.md
[herdr]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/docs/herdr-backend.md
[brief]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-brief.sh
[spawn]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-spawn.sh
[send]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-send.sh
[watch]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-watch.sh
[startup]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-session-start.sh
[teardown]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-teardown.sh
[bootstrap]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-bootstrap.sh
[lint]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-lint.sh
[contributing]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/CONTRIBUTING.md
[vitals]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-lane-vitals-lib.sh
[locks]: https://github.com/kunchenguid/firstmate/blob/2d15e1b005b998ff67e5027ed51b91e0b443960c/bin/fm-session-lock-lib.sh
