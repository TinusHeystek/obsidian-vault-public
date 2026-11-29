# Public knowledge vault

Open this repository's folder as an Obsidian vault.

- [[index|Home]]
- [Published website](https://TinusHeystek.github.io/knowledge-graph/)
- [Editing conventions](AGENTS.md)

Merges to `main` validate the vault and dispatch the Quartz publisher for that
exact commit. The `QUARTZ_PUBLISH_TOKEN` repository secret must have Actions
read/write access only to `TinusHeystek/knowledge-graph`.

All committed content is public, even when `publish: false` excludes it from
the website. Raw transcripts and sensitive captures belong in a private vault.
