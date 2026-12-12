# Tinker 0.1 publishing convention

**One file, two links.** Someone who downloads a published Tinker today should be able to remix that same version next year, even after you release an update.

Publishing is optional. Send the `.html` directly to keep it out of a public repository. If you want a web-enabled assistant to find the source from the prompt alone, [publish with GitHub](docs/publish-with-github.md) or use any host that meets the rules below. You don't need to host a running app.

## What a published copy carries

Keep the [ordinary offline Tinker](SPEC.md). Put exactly one of each of these `meta` elements directly in its saved `<head>`. **Remix it** reads the two values into the default prompt, so it works even when the file is opened from disk.

| Saved metadata → prompt label | What the URL returns |
| --- | --- |
| `tinker-guide` → **How to remix** | A short, versioned guide for the maker and their agent. Reuse the [Tinker guide](REMIX.md) if it fits. |
| `tinker-source` → **Source + docs** | The complete HTML, byte for byte as distributed. No repository page, preview, archive or moving branch. Prefer plain text so a reader sees the code. |

Both URLs must use HTTPS, identify a fixed version and work without sign-in, cookies, credentials, query strings or fragments. The app displays the links; it never fetches them or uploads the file. An assistant that can't read the source should ask for the original HTML before editing, never a records backup. Brainstorming can start without the file.

### Example: Spokes v0.1.0

These are the two lines in the [released Spokes source](https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/examples/spokes.html). Reuse the guide if it fits. **Replace the source URL for your own app.**

```html
<meta name="tinker-guide" content="https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/REMIX.md">
<meta name="tinker-source" content="https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/examples/spokes.html">
```

Inside the existing `tinker-spec` block, add `## Release` with the version, what changed and any constraints worth keeping. Link the relevant public docs, architecture decision records (ADRs) and version history with absolute, versioned URLs. If there are none, the short note is enough. Don't create extra files just to fill the list.

```markdown
## Release
v0.1.0 · First public Spokes. The app is the source; records travel separately
so someone can remix the journal without seeing the cyclist's history.
Documentation: https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/SPEC.md
Decision: https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/docs/adr/0001-release-snapshots.md
Version record: https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/RELEASES.md
```

## What changes between copies

| What you do | Identity | Publication |
| --- | --- | --- |
| Pass along the unchanged file | Keep the ID, lineage and credits. | Keep both links and the release note. |
| Update the same app | Keep the ID, lineage and credits. | Give the changed file a new version and source URL. |
| Start an independent remix | Keep credits, append the parent ID to its lineage and choose a fresh ID. | Publish under your own source URL, or stay unpublished. |

On **any edit**, remove `tinker-source` and the old `## Release` section until you replace them for the new version. Keep a guide that still applies. Never move an old tag or overwrite a published file. Changing a release number alone doesn't change `tinker: "0.1"` or the backup format.

## Before sharing

1. Get the maker's permission. Review the saved source and everything that will become public, including history. Exclude credentials, user records, exports, chat logs and private project files.
2. Pick a new tag or versioned directory **before** saving the links.
3. Open the saved file offline. Run its checks and copy the prompt from **Remix it**. Expect the two links, not code, local paths, user data or a claim that a file is attached.
4. Publish the exact reviewed bytes at the chosen address. Open the copied links signed out. Read the guide, compare the downloaded source with the shared file and check the release references. If anything differs, stop and fix it under a fresh version.

See [the decision](docs/adr/0001-release-snapshots.md) and [release history](RELEASES.md).
