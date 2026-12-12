# TinkerMaker releases

## v0.1.0 · December 11, 2026

First public release of the two reference apps. **Remix it** copies a link to the [guide](REMIX.md) and a link to that app's exact HTML, including its public documentation, decisions and release record. A blank idea starts a conversation. Copying a prompt neither uploads nor attaches a file.

| Source | Behavior | Identity and data |
| --- | --- | --- |
| [Spokes](examples/spokes.html) | Log bicycle maintenance by part and date. Export and restore a separate JSON backup. | `spokes`, no ancestors, `spokes@1` |
| [Loop](examples/loop.html) | Play an eight-step beat on four tracks. The pattern resets on reload. | `loop`, no ancestors, no persistent records |

Both use [Tinker 0.1](SPEC.md). The version above identifies these source files, not a new backup format. [Publishing convention](PUBLISH.md) · [Decision 0001](docs/adr/0001-release-snapshots.md)
