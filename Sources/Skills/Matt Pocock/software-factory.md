---
title: 'Matt Pocock - software-factory'
aliases: []
tags: [source, agent-skills]
visibility: public
publish: true
url: https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/SKILL.md
accessed: 2026-11-29
revision: 255351f0a1d3a3a1b6fcf87200c1110f5e8c5777
status: in-progress
---

# Matt Pocock - software-factory

## Purpose and process

This draft supplies a design vocabulary, not a deployer. Reusable tasks produce bounded runs on disposable runners. Tickets, Git artifacts, and the orchestrator hold durable state; a run ends rather than waiting indefinitely for human input.

A design names its ticket tracker, ticket sources, Git host, orchestrator, runners, and optional observability platform. Each task specifies trigger, reads/writes, successors, human re-entry, and duplicate-work prevention. Each source needs deduplication. The proposed brakes are deterministic checks, independent automated review, human review, throttled triggers, and capped retry loops.

## Dependencies and limits

No separate skill or fixed vendor is invoked. Actual automation would require chosen services, credentials, event delivery, concurrency controls, and lifecycle management. The surveys are dated October 2026 and explicitly require fresh primary-source research. Product prices, features, limits, and ownership are not independently verified here.

This beta is intentionally excluded from the plugin and main README, may disappear, and is not a validated factory blueprint. Designing tasks does not authorize publication, infrastructure purchases, transcript export, or merging.

Related idea: [[Concepts/Agent Design/Bounded autonomous work and durable memory|Bounded autonomous work and durable memory]].

## Reviewed resources

- [SKILL.md](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/SKILL.md): vocabulary and completeness questions.
- [EXAMPLE-TASKS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/EXAMPLE-TASKS.md): explore, implementation, review/rework, decomposition, ratchets, monitors, nonrecursive factory fixes, architecture, and retro.
- [GIT-HOSTS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/GIT-HOSTS.md): platform families, event identity, gates, quotas, and token-chain caveats.
- [TICKET-TRACKERS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/TICKET-TRACKERS.md): six tracker families; routing, threads, outside intake, identity, hosting, webhook acknowledgement.
- [RUNNERS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/RUNNERS.md): five ownership/lifecycle models; timeouts, teardown, networking, billing, and concurrency.
- [OBSERVABILITY-PLATFORMS](https://github.com/mattpocock/skills/blob/255351f0a1d3a3a1b6fcf87200c1110f5e8c5777/skills/in-progress/software-factory/OBSERVABILITY-PLATFORMS.md): four backend choices including none; five export mechanisms, tool-span visibility, retention, cost, and transcript privacy.
