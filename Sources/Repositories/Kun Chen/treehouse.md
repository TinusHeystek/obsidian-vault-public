---
title: Treehouse
aliases:
  - Kun Chen treehouse
  - Treehouse worktree pool
tags:
  - source/repository
  - ai-engineering
  - git
  - agent-orchestration
visibility: public
publish: true
url: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md
repository: https://github.com/kunchenguid/treehouse
revision: d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8
accessed: 2026-11-29
license: MIT
---

# Treehouse

Part of [[Maps/Kun Chen AI Engineering]]. Compare
[[Sources/Repositories/Kun Chen/firstmate|Firstmate]] and
[[Sources/Skills/Matt Pocock/implement-spec|Matt Pocock's implement-spec]].

## What it is

Treehouse is a **Go command-line tool that pools and reuses Git worktrees**;
it is not itself an agent skill, a Copilot plugin, an agent coordinator, or a
merge tool. A supervisor can lease separate working directories to workers,
then inspect and return them. Worktrees share Git metadata and host resources:
they are not security sandboxes or independent clones. The repository also
documents experimental Jujutsu support. [Overview][readme] · [Commands][commands]

The inspected source is revision `d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8`,
committed 2026-11-29. The latest release found was
[v3.1.8](https://github.com/kunchenguid/treehouse/releases/tag/v3.1.8),
published 2026-10-30. **HEAD is newer than that release.** In particular,
`return --if-clean` was added after v3.1.8; do not assume it exists in the
latest released binary. [Change introducing `--if-clean`][if-clean-change]
The project is MIT-licensed and recently active; activity is not a quality
or compatibility guarantee.

## Requirements and Windows

| Area | Evidence and limitation |
| --- | --- |
| Runtime | The Git backend invokes a `git` executable. The regular pool is stored under the user's Treehouse home by default, not inside the repository. [Storage][storage] · [Git implementation][git] |
| Native Windows | The project documents a Windows PowerShell installer and publishes Windows builds. Source includes Windows-specific locking, process termination, filesystem moves, and hook handling. This is stronger platform evidence than a Unix-only shell script, **not a test of this machine**. [Installation][installation] · [Release workflow][release-workflow] |
| Installation | The documented PowerShell installer downloads the latest release and adds an installation directory to the user PATH. The inspected installer does not verify a checksum or signature. Review the exact release and installer before running it; source builds need the Go toolchain specified in `go.mod`. [Installer][installer] · [Go module][gomod] |
| Shell integration | On Windows, Treehouse launches the default Windows shell (`cmd.exe`), not necessarily the user's PowerShell session. `get --lease` returns a path instead of entering a subshell, making it a more promising integration point for a PowerShell-based coordinator. [Shell behavior][shell] · [Lease interface][leases] |
| Copilot/VS Code | The inspected source and README do not document a native Copilot or VS Code adapter. Using the CLI from those tools is a possible integration, not a verified feature. |

No Treehouse package, shell installer, user PATH change, hooks, or Copilot
configuration was installed or run in this research.

## Allocation and pool lifecycle

- **Acquire:** by default Treehouse fetches `origin` if it exists. `--no-fetch`
  disables that fetch; an unsuccessful fetch otherwise aborts acquisition.
  Acquisition touches the shared Git worktree registry and the pool's locked
  state. Treehouse also checks for updates unless disabled.
  [Acquire implementation][acquire] · [Update check][updates]
- **Base and branch:** a new slot starts at a resolved base in detached HEAD;
  `-b` creates a named branch and fails if that name already exists. `--base`
  takes a branch name. At the inspected HEAD, if local and cached `origin`
  refs both exist, Treehouse chooses local when it is strictly ahead; it
  chooses `origin` when equal, ahead, **or diverged**. `--no-fetch` leaves the
  cached remote ref unchanged, not irrelevant. A successful command alone is
  not evidence that the worker started at the coordinator's expected
  integration commit. [Base selection][base] · [Ref selection][branch-ref]
- **Reuse:** the pool checks slot ownership, lease and cleanliness, and whether
  its HEAD has been merged into the reset target. A reusable slot is reset and
  cleaned. Ignored files may remain: cached dependencies or other ignored
  state can carry across tasks, and copied ignored files may be sensitive.
  `.worktreeinclude` or `--include-file` can seed selected ignored files.
  [Reuse and seeding][reuse] · [Cleanup implementation][clean]
- **Leases:** `get --lease --json` exposes a path and lease identity for an
  external supervisor; `status --json` reports pool state. Treehouse's lease
  identity guards can prevent an old owner from returning a later owner's
  reused slot. Pool leases should not be confused with a Git branch lock or a
  guarantee that another tool will respect the pool. [Lease interface][leases]
- **Hooks:** `post_create` and `pre_destroy` come from user-level
  configuration; repository-configured Treehouse hooks are ignored. They run
  in the worktree and hook failures do not necessarily fail the operation.
  Windows hooks use the Windows command shell. Git's own checkout hooks can
  also run. A hook is therefore not a reliable mandatory validation gate
  without an independently checked result. [Hooks][hooks] · [Hook execution][hook-code]

## Cleanup and data-loss boundaries

Treehouse distinguishes **returning** a slot for reuse from **pruning** or
**destroying** one. Return can terminate lingering processes and reset a slot;
`--force` bypasses the dirty-worktree prompt and can discard changes. The
interactive default can offer to clean a dirty slot, so an unattended session
must not assume the tool will preserve work just because the user did not
approve deletion. [Return documentation][return] · [Subshell exit][get-code]

At the inspected HEAD, `return --if-clean` refuses unsafe return conditions
instead of prompting or terminating processes; it is Git-only and **not in
v3.1.8**. It checks process use, uncommitted work, seeded-file changes, and
whether commits are contained in **any remote-tracking ref or the local base**.
That is not proof the ticket was merged into the intended integration branch.
Ignored files outside the seeded inventory are not checked as uncommitted work;
seeded files have separate handling. Process checks also have race limitations.
[Clean-return checks][clean-check] · [Containment][containment]

An integration must check the actual installed version and handle refusals
rather than treating a failed return as success. `prune` and `destroy` show a
dry run unless explicitly confirmed; destructive destroy options can remove
dirty or unmerged work and terminate processes. Review the exact targets,
lease identity, uncommitted changes, branch integration, and running processes
before cleanup. [Return documentation][return] · [Destroy documentation][destroy]

## Compatibility with Matt Pocock's skills

**Conditional fit, not a drop-in integration:** Treehouse can supply pooled
working directories while
[[Sources/Skills/Matt Pocock/implement-spec|implement-spec]] owns the spec's
ticket frontier, integration branch, worker reviews, and merges. Treehouse does
not perform those orchestration steps. Most of Matt's skills do not prescribe
worktree allocation; in the inspected maintained collection `implement-spec`
is the one that explicitly does so. [Matt's pinned skill][matt]

| Contract | Potential fit | Clash or required adaptation |
| --- | --- | --- |
| Worker isolation | A leased Treehouse slot can provide a separate filesystem worktree per worker. | A separate agent context alone is not a separate working directory. Copilot must actually launch each worker in the leased path; this host behavior was **not tested**. |
| Base and branches | An orchestrator can request a named branch and base. | Matt requires each ticket branch to start from the **integration branch**. Treehouse's base resolution may select a local or remote ref; verify the exact commit before any worker starts. Branch names must be unique. Do not silently reset a dirty or diverged branch to force a match. |
| Parallel completion | Per-slot leases can help identify ownership. | Keep one controller responsible for ready tickets, integration merges, and lease records. Two independent allocators or cleanup processes can race; Treehouse leases do not automatically constrain Git, VS Code, or other tools. |
| Merge and cleanup | A coordinator can merge completed ticket branches, then return verified slots. | Matt says to clean up worker worktrees; returning a slot **recycles** it rather than deleting it. Decide whether reuse satisfies the project's policy, or separately approve a targeted prune/destroy. Do not return or destroy a slot that still holds unpreserved work. |
| Validation | Treehouse can supply a path; Matt's `tdd` and `code-review` provide workflow guidance. | Treehouse hooks can fail without blocking the operation. Neither a hook nor a lease substitutes for tests, final integration review, or explicit approval. |

For a future pilot, use an explicitly approved disposable repository and a
dedicated pool. Have the Chief of Staff or `implement-spec` controller allocate
**one unique lease and branch per ready ticket**, record path and lease identity,
verify `HEAD` against the intended integration commit, and pass the actual path
and rules to the worker. After merging and verifying results, check the exact
lease and the slot's state before an approved return. If the installed version
lacks a safe conditional return or a check fails, stop for review rather than
using forced cleanup. This is a proposed design, not an observed successful run.

The current [[Sources/Repositories/Kun Chen/firstmate|Firstmate]] research
already identifies Treehouse as a worktree backend for certain Firstmate
session backends. That relationship does not make Treehouse a Copilot adapter.
The current research did not evaluate Treehouse performance, security, every
source file, or end-to-end execution with Matt's skills and Copilot on Windows.

## Pinned primary sources

[readme]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md
[commands]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L172-L220
[if-clean-change]: https://github.com/kunchenguid/treehouse/commit/38fcb38
[storage]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L97-L101
[git]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/vcs/gitvcs/gitvcs.go
[installation]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L50-L95
[release-workflow]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/.github/workflows/release.yml
[installer]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/docs/install.ps1
[gomod]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/go.mod
[shell]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/shell/shell.go#L10-L17
[leases]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L284-L327
[acquire]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/pool/pool.go#L428-L468
[updates]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/cmd/root.go#L38-L58
[base]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L561-L589
[branch-ref]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/vcs/gitvcs/gitvcs.go#L139-L169
[reuse]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L145-L168
[clean]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/vcs/gitvcs/gitvcs.go#L886
[hooks]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L744-L763
[hook-code]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/hooks/hooks.go#L1-L38
[return]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L375-L410
[clean-check]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/pool/pool.go#L1058-L1135
[containment]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/internal/vcs/gitvcs/recovery.go#L84-L96
[get-code]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/cmd/get.go#L185-L244
[destroy]: https://github.com/kunchenguid/treehouse/blob/d4ca0bd1dbd1d1c83c99694cfd91c0b6175ca9d8/README.md#L472-L511
[matt]: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/engineering/implement-spec/SKILL.md
