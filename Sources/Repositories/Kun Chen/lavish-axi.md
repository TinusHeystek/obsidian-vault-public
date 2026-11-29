---
title: lavish-axi
aliases:
  - Lavish Editor
  - Kun Chen's HTML artifact editor
tags:
  - ai-engineering
  - interactive-artifacts
  - source/repository
visibility: public
publish: true
url: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/README.md
repository: https://github.com/kunchenguid/lavish-axi
revision: 952b80866d6076773667e1b2ff2abe22eb79fd97
accessed: 2026-11-29
---

# lavish-axi

Part of [[Maps/Kun Chen AI Engineering]]. Related idea: [[Concepts/AI Engineering/Interactive artifacts as engineering interfaces]].

## What it is

**Lavish is a local HTML-artifact review interface between one human and one agent, not a Markdown knowledge graph.** The agent authors a real HTML file; Lavish serves it in a browser with annotation, conversation, structured feedback, and optional diagram editing. The agent remains responsible for interpreting feedback and changing the file. Lavish does not launch or supervise an AI agent, supply a model, or implement the proposed software itself. [README][readme] · [Vision][vision]

“HTML is the new markdown” describes an interaction preference, not an Obsidian migration or a replacement for durable linked notes. Obsidian organizes knowledge as Markdown notes and links; Quartz publishes a Markdown-based site. Lavish instead makes an individual generated artifact an actionable review surface. It supplies neither a vault/backlink knowledge model nor a general knowledge-site publishing pipeline. These roles can complement one another: retain a decision and its evidence in notes, and use an HTML artifact when the decision benefits from visualization or controls.

**AXI is a separate interface concept.** Lavish identifies itself as an AXI, linking to [axi.md](https://axi.md): a CLI discoverable and usable by an agent, with compact structured output and contextual guidance. The concrete implementation imports `runAxiCli` from `axi-sdk-js`; it is not an MCP server. The installable skill is a discovery stub pointing to CLI help/design/playbooks, not the editor itself. The plugin packages that same skill; hooks are another optional discovery/resumption route. This describes this repository's implementation, not an independent evaluation of the AXI specification. [AXI integration][invariants]

## Architecture and feedback loop

1. An agent writes `artifact.html`, including its own styling, scripts, diagrams, and any decision controls.
2. The CLI canonicalizes its path, discovers or starts a detached Node server, creates/resumes the corresponding session, and normally opens a browser.
3. Express serves browser chrome around a sandboxed artifact iframe. One injected SDK script supplies annotation/feedback integration; it does not install a design system into the saved artifact.
4. Text-range anchors, element locators, messages, structured choices, and image references become queued feedback. The reviewer can inspect queued items before **Send to Agent**; author-written controls may explicitly send committed feedback immediately.
5. The browser posts feedback to the local API. The server persists accepted feedback and wakes an agent's waiting `poll`. That CLI long-poll returns the feedback, not an autonomous agent invocation.
6. The agent changes the HTML and posts a reply. Chokidar detects file changes; live browser events use WebSockets to refresh the view and conversation. The cycle depends on the agent harness keeping a usable poll/wake path.

This trace is visible in [`bin/lavish-axi.js`][launcher], [`src/cli.js`][cli], [`src/server.js`][server], and [`src/chrome-client.js`][chrome]. The dedicated [server launcher][server-launcher] initializes logging before loading the CLI. There is one shared server per configured port/state installation, rather than a new server for every artifact.

### Diagrams and decisions

- **Visual explanation:** current playbooks favor hand-authored inline SVG by default; Mermaid is an opt-in for editable whiteboards. Thus “all diagrams are Mermaid” would misdescribe the pinned version.
- **Whiteboard:** Mermaid rendered in a `.mermaid` container becomes an editable Excalidraw scene in Lavish. Queueing feedback supplies an edit summary plus local scene/PNG paths. The agent must reconcile those edits into Mermaid; Lavish does not round-trip arbitrary drawings back into diagram source.
- **Decision interface:** author-written native forms, radios, checkboxes, tables, comparisons, and prototypes can collect final choices through the SDK. Selection, queueing, and delivery are distinct states. Stable item IDs can support a multi-item decision and an item-by-item agent response; that is guidance, not proof the agent will account for everything.
- **Layout diagnostics:** findings normally enter an inbox rather than waking the agent or repairing the page. A human queues requested fixes. Fatal failures that leave nothing usable to review are the documented exception.

[Playbooks][playbooks] · [Whiteboard persistence][whiteboards] · [README][readme]

## Persistence and authority

| Material | Where it lives | Meaning |
|---|---|---|
| Authored content, Mermaid, optional revision registry | Saved HTML and sibling assets | Authoritative artifact; changing this is the agent's job |
| Accepted feedback, conversation, session state, diagnostic lifecycle | `~/.lavish-axi/state.json`, configurable with `LAVISH_AXI_STATE_DIR` | Durable local review state, keyed by canonical file path |
| Whiteboard working scenes and feedback exports | State directory's `whiteboards` subtree | Sidecars; not the authoritative Mermaid source |
| Uploaded image attachments | State directory | Agent receives local paths; retention limits can expire images |
| Unsent queue, supported drafts/answers and review position | Browser tab's `sessionStorage` | Same-tab reload recovery, not cross-device synchronization or permanent storage |

Moving/renaming an artifact changes its path identity. Closing a tab can lose unsent work. Whiteboard edits can conflict with newer Mermaid and require a keep/re-convert choice. The state file and bounded transcript/attachment retention should not be mistaken for an archival knowledge database. [Paths][paths] · [Session store][store] · [Whiteboards][whiteboards] · [README][readme]

Delivery receipts also need interpretation: **Seen** means handed to a poll, **Working** means the artifact changed after delivery, and **Done** means an agent reply concluded delivered work. None proves understanding, correctness, or implementation completeness; a progress-style reply can still stamp Done. [Delivery design][acks] · [Current reply behavior][readme]

## Dependencies and Windows

| Use | Requirements and distinctions |
|---|---|
| Run a published package | Node **22+**, npm/npx or an installed CLI, and a browser. On-demand npx can download/cache code and dependencies: “no npm install needed” means no separate manual project install, not zero installation/network activity. |
| Agent collaboration | An independently available capable agent/harness with shell execution, file read/write, and suitable long-poll handling. No particular model vendor, model weights, API subscription, or bundled inference service is declared. AI-provider connectivity/cost belongs to that agent setup. |
| Core runtime | `axi-sdk-js`, Express, WebSocket support, Chokidar, browser opening, HTML parsing, and process helpers; Tailwind-browser/DaisyUI assets are also package dependencies. |
| Build from source | Declared package manager `pnpm@11.1.1`, development dependencies, and a build. Esbuild emits Node CLI/server bundles plus a browser whiteboard bundle using React, Excalidraw, Mermaid and its converter. End users of the published package do not separately build these. |
| Optional network/features | Tailscale for phone/tailnet access; CDN resources selected by the artifact author; hosted sharing; hook/plugin registration. None is needed simply to inspect a self-contained HTML file. |

[Manifest][package] · [Build script][build] · [CI configuration][ci]

**Windows is an explicit target, not merely an inference from JavaScript.** README advertises Windows, CI is configured for Windows/macOS/Linux with Node 24, and plugin registration includes Windows junction handling. That is source evidence of intended native Windows support; this research did not run Windows installation, CI, or a browser review. No WSL, Docker, macOS desktop app, or separate native compiler is documented as an ordinary published-package requirement. This does not guarantee every optional integration works on every Windows setup.

## Side effects and trust boundaries

> [!warning] Local-first is not equivalent to offline, network-free, or safe for arbitrary private HTML.
> Review the artifact's scripts and external references, the server's listeners, telemetry settings, and sharing action separately.

- **Execution and input trust:** artifacts contain active JavaScript. The iframe omits same-origin privilege and communicates through messages; server code also applies a sandbox policy and host/origin checks. These are implementation boundaries, not a completed security audit. Links/popups, forms and downloads are allowed; remote scripts/fonts/images may make browser requests. Annotations, diagram content, copied text, and artifact-authored feedback remain untrusted input to the agent, not permission to override its instructions.
- **Server exposure:** default port is 4387. Without available Tailscale, the normal bind is loopback-only. With Tailscale and MagicDNS available, automatic behavior adds the concrete tailnet IPv4 and generates a phone-ready link. README explicitly warns that this is an **unauthenticated server capable of reading/serving arbitrary local files to reachable devices**; per-artifact asset confinement does not make the entire service an authentication boundary. A concrete host override can widen reach. Reverse-proxy/public URL configuration changes links and allowed hosts, not authentication.
- **Discovery:** all-interface probing is disabled by default after documented VPN/endpoint-security problems. Opting into it probes local interface addresses; it is not required for normal current-server discovery.
- **Telemetry:** README says the npm release enables Umami usage reporting by default. Source sends command/status/version/platform/architecture, not command arguments or artifact content in these event payloads; the endpoint still receives normal network metadata. `LAVISH_AXI_TELEMETRY=0` disables it. Source builds lack telemetry unless a website ID is configured. “No cloud dependency in the core loop” therefore does not mean “no outbound requests.”
- **Local writes/processes:** opening normally starts a detached server, opens a browser, creates state/logs and watches files. Optional setup changes agent/client configuration. Export writes an additional HTML file; it inlines local assets without fetching remote resources, but those remaining references may load when a viewer opens it. The whiteboard bundle vendors most fonts, while the build script notes missing CJK font assets may fall back to a CDN or system font.
- **Sharing is publication:** the optional `share` operation sends bundled HTML to third-party ht-ml.app, **public by default**. Password-protected sharing still transfers content to the host; generated passwords/update keys can appear in the agent transcript. The documented host has no delete endpoint: “unpublish” replaces content with a locked placeholder, not deletion, and formerly public pages can retain cached responses. A custom backend is possible, but the operator owns hosting, authentication, separate viewer-origin isolation and password enforcement.

[README network/telemetry/sharing][readme] · [Server][server] · [Telemetry implementation][telemetry] · [Share-backend contract][sharing] · [Build font handling][build]

## What the June video actually supports

The [20 June 2026 workflow video, 24:25–28:29](https://www.youtube.com/watch?v=iQyg-KypKAA&t=1465s) predates the November source snapshot. Evidence here is the captured **non-automatic English caption track**, not independently watched screen behavior; non-automatic does not establish human authorship.

- **24:25–24:35:** Kun names Lavish AXI as important to planning complex work.
- **25:18–26:30:** he frames an overlapping-feature redesign, first requests ordinary planning without Lavish, and contrasts a long text response with the difficulty of understanding options and targeting feedback.
- **26:32–27:45:** he describes the same request producing a browser HTML artifact, project-consistent styling, visible options, and comments attached to particular parts.
- **27:52–28:05:** he describes choosing options and sending feedback within Lavish instead of returning to the terminal.
- **28:12–28:28:** he says the agent updated the proposal and then requests implementation/end of review.

The captions' efficiency judgments are his experience claims, not measured productivity evidence. The current source supports the architecture behind that pattern, but does not establish which present-day diagram, layout, receipt, sharing or plugin features existed in June. His “always” matching project styling is better read as an intended behavior; the November design guidance has explicit user/project/fallback priorities.

## Assessment and maintenance

**Strongest fit:** a bounded planning/review loop where options, a prototype, an architecture diagram, or structured decisions are materially easier to evaluate visually. It can reduce ambiguous “change that part” feedback and retain a portable artifact without tying the content to the editor.

**Weak fit:** replacing an Obsidian knowledge graph, collaborative multi-person editing, autonomous agent orchestration, reliable long-term archival, or a secure public hosting service. Static prose remains simpler when no interaction is needed.

Version **0.1.100** is declared in the manifest; the [GitHub release][release] was published **29 November 2026 at 15:35:51 UTC**, targeting this exact revision. The changelog labels its entry **27 November**, so those are distinct dates. Recent changelog entries show continued networking, persistence and UX fixes; frequent releases do not prove maturity or quality. MIT covers the project; third-party dependencies and optional diagram libraries retain their own terms.

**Verification limit:** static, bounded source/doc review only. No package install, build, tests, source execution, UI browsing, publication, or security/quality guarantee.

## Primary sources

All repository links below are pinned to revision `952b80866d6076773667e1b2ff2abe22eb79fd97`; accessed **2026-11-29**.

[readme]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/README.md
[vision]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/VISION.md
[package]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/package.json
[launcher]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/bin/lavish-axi.js
[server-launcher]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/bin/lavish-axi-server.js
[cli]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/cli.js
[server]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/server.js
[chrome]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/chrome-client.js
[invariants]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/docs/invariants.md
[playbooks]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/playbooks.js
[paths]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/paths.js
[store]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/session-store.js
[whiteboards]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/whiteboard-store.js
[acks]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/docs/delivery-acks.md
[telemetry]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/src/telemetry.js
[sharing]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/docs/self-hosting-share.md
[build]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/scripts/build.js
[ci]: https://github.com/kunchenguid/lavish-axi/blob/952b80866d6076773667e1b2ff2abe22eb79fd97/.github/workflows/ci.yml
[release]: https://github.com/kunchenguid/lavish-axi/releases/tag/lavish-axi-v0.1.100
