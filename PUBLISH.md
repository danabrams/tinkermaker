# Publishing a Tinker

You can send the HTML file directly. Publishing is optional. It lets someone paste a short prompt into a fresh AI chat without also finding and attaching the file, provided their chat can read public URLs.

## Two links, no service required

| Prompt line | What the URL returns |
| --- | --- |
| **How to remix** | A short, versioned guide for the maker and their agent. Reuse the [Tinker guide](REMIX.md) if it fits. |
| **Source + docs** | The **complete, readable HTML of the exact release**, not a live preview, repository homepage or moving branch. The file includes its behavior, checks, credits, lineage and a short index of public context. |

Both links should work over HTTPS without sign-in, browser cookies or expiring tokens. Serve the source as plain text when possible so a reader gets the script and markup, not just the visible page. The app itself never fetches either URL.

## Make a release

1. **Choose what is public.** Start with the saved source, never a running page, records backup, private repository dump or chat transcript. Review the files and their history for personal information and credentials. Confirm the maker wants to publish and has permission to share the material.
2. **Reserve a new version.** Use a versioned directory or a Git tag you will never move. Give every changed release a new URL, including small fixes. A release number is distinct from the Tinker ID, the convention version and the backup format.
3. **Set both links in the HTML head.** This actual Spokes release shows the format. Substitute your own source URL; the shared guide can stay.

   ```html
   <meta name="tinker-guide" content="https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/REMIX.md">
   <meta name="tinker-source" content="https://raw.githubusercontent.com/danabrams/tinkermaker/v0.1.0/examples/spokes.html">
   ```

4. **Include context in `tinker-spec`.** Under `## Release`, give the version and what changed. Summarize important constraints. Link the public docs, architecture decision records (ADRs) and version history that apply to this exact copy, using absolute versioned URLs. Omit anything private or unavailable. Someone with only the HTML must still be able to remix it.
5. **Publish the reviewed files.** Any static host will do. If using a Git repository, publish the reviewed files at the reserved tag. Don't push unrelated working history, issue databases, personal exports or drafts.
6. **Check as a stranger.** Without signing in, open both URLs from the copied prompt. The first should explain how to remix; the second should match the distributed file byte for byte. Check the context links. Try a blank prompt in a fresh chat, then request a change. Open the returned file offline and make sure its next prompt doesn't point back to the parent as its own source.

**For an unpublished edit**, clear the old `tinker-source` and remove the old Release section. Keep a still-applicable guide. If a source is unavailable, the original HTML file is the fallback. Never substitute a different release.

See [the decision](docs/adr/0001-release-snapshots.md) and [release history](RELEASES.md).
