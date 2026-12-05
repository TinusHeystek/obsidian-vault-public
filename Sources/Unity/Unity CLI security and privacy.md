---
title: Unity CLI security and privacy
aliases:
  - Unity CLI security and best practices
  - Unity CLI data collection and privacy
tags:
  - source/documentation
  - unity
  - security
  - privacy
url: https://docs.unity.com/en-us/unity-cli/unity-cli-security
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity CLI security and privacy

## Original sources

- [Unity CLI security and best practices](https://docs.unity.com/en-us/unity-cli/unity-cli-security), last updated 2026-11-27.
- [Unity CLI data collection and privacy](https://docs.unity.com/en-us/unity-cli/data-collection-privacy-controls), last updated 2026-11-19.

Publisher: Unity Technologies. Both pages were accessed 2026-12-05. The dates
are last-updated dates, not asserted publication dates.

## Findings

Unity documents token-authenticated local access and loopback-only listening
from Pipeline 0.8.0 onward. Earlier versions listened on all interfaces, with
authentication still required. An authenticated command or C# evaluation acts
with the local user's permissions; the token is not a least-privilege sandbox.
Unity recommends trusted projects and tools, isolation where needed, reviewed
changes, controlled credentials, and keeping the runtime server disabled in
production builds.

The telemetry overview applies to CLI 1.0.0-beta.17 and later. It describes
usage count, analytics, and crash reports as enabled by default with separate
controls. Unity calls the usage count anonymous, but says usage analytics links
to the Unity ID when signed in. Unity states that its CLI telemetry does not
send project names, paths, contents, or credentials. That statement does not
cover every explicit cloud command or a third-party model client's separate
network traffic.

The security page says Unity does not provide official CLI Docker/container
support. The later [[Sources/Unity/Unity CLI release history|1.3.0 release notes]]
introduce a narrowly specified official container CI workflow. Preserve
both statements and their dates rather than claiming universal support or
universal lack of support.

## Concepts

- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]
- [[Concepts/Game Development/Agent-driven Unity project creation|Agent-driven Unity project creation]]
- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]

## Verification and limitations

The security model, C# evaluation, Player gating, safeguards, and telemetry
overview were read. Linked detailed telemetry and network subpages were not
audited. No traffic capture, credential access, configuration change, or
security testing was performed; the privacy statements are published claims.
