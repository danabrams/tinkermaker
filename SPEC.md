# Tinker 0.1

A Tinker is an ordinary file you can open, use, edit and pass along. Someone with only the file should be able to tell what it does, change it and check that it still works. This convention sets a quality floor, not a visual template.

**MUST** means required for 0.1. **SHOULD** means recommended unless there is a good reason to do otherwise. **MAY** means optional.

## The file

A Tinker MUST be one UTF-8 `.html` file. It MUST work when opened directly from disk in a browser, offline, without a server, build step, installation or account. Include readable, editable source inline. Bundle any styles, code, fonts and other assets the tool needs inside the file. It MUST NOT fetch resources at runtime, send telemetry or transmit user input.

No particular interface, framework, recipe, link or hosted URL is required. A Tinker MAY include optional links, but following one MUST NOT be necessary to use, understand or edit the tool.

## What travels with it

The saved HTML `<head>` MUST contain exactly one of each of these three inert `script` blocks, with the IDs and types shown. Each ID MUST be unique across the document. The blocks are text, not executable code. Here is an example for a bicycle ride log:

```html
<script id="tinker-manifest" type="application/json">
{
  "tinker": "0.1",
  "id": "miles",
  "title": "Miles",
  "credits": ["TinkerMaker"],
  "lineage": [],
  "data": "miles@1"
}
</script>
<script id="tinker-spec" type="text/markdown">
## Purpose
Keep a personal log of bicycle rides.
## Behavior
Add positive distances in miles and show their sum. Export saves
the rides to a file. Import replaces the log after confirmation.
## Checks
Start empty. Add 3 and 4 miles. Expect 7 miles.
Try adding -2. Expect an error and a total of 7.
</script>
<script id="tinker-remix" type="text/plain">
Save a copy to start your own version. In tinker-manifest, append
the old id to lineage (now ["miles"]), then choose a fresh id
such as miles-dual. Keep all credits.
Beside the total, show kilometers: multiply miles by 1.609344
and round the display to two decimals. Keep stored miles and miles@1.
Update Behavior and Checks in tinker-spec. Reopen the copy offline
and run the checks: 7 miles should also show 11.27 km.
Refresh this guidance with a new example for the next maker.
</script>
```

Block contents MUST be safe for the HTML parser. Never put a literal closing script tag inside the text, even in a quoted example. Use `\u003C/script>` in JSON strings or describe the tag in words in plain text and Markdown.

The manifest MUST be a JSON object with all six fields:

- `tinker` MUST be the string `"0.1"`.
- `id` MUST be a slug matching `^[a-z][a-z0-9-]{0,63}$`.
- `title` MUST be a nonblank human-readable string.
- `credits` MUST be an array of nonblank credit strings. Use `[]` if no credits are known.
- `lineage` MUST be an array of distinct ancestor ID strings, each matching the slug rule, ordered from root to immediate parent. It MUST NOT contain the current `id`. An original has `[]`.
- `data` MUST be `null` or a record format identifier matching `^[a-z][a-z0-9-]{0,63}@[1-9][0-9]*$`.

The Markdown MUST contain the level-two headings `## Purpose`, `## Behavior` and `## Checks`, each on its own line with nonblank content beneath it. Explain who the tool helps, what happens when they use it and how to verify observable results. Keep these sections accurate as the tool changes.

`tinker-remix` MAY use original wording. It MUST teach a newcomer, without a separate skill or guide, how to:

- Fork a copy with a fresh `id`, append the parent's `id` to the inherited `lineage` and keep all credits.
- Make one concrete change specific to this tool, update `tinker-spec` and verify the result.
- Refresh `tinker-remix` so the next maker gets the same guidance with a relevant example.

[bootstrap.txt](bootstrap.txt) is a reusable starting point. Add the tool-specific change and its expected result to complete the block.

## Remix it

Users SHOULD be able to start a remix from the open app without editing code. Prefer a visible **Remix it** action that prepares a short, reviewable prompt for the user's own AI chat. Let them describe any change, or ask the AI to help them decide. Offer manual copying if clipboard access fails.

Publishing is optional. A file shared directly needs no public URLs. To follow the [Tinker 0.1 publishing convention](PUBLISH.md), a release MUST include these two versioned, public HTTPS references in its saved `<head>` and in the default remix prompt, not the code itself:

- `tinker-guide` points to [how to remix](REMIX.md), reusable across apps.
- `tinker-source` points directly to the complete HTML for **this exact version**. The response MUST match the shared file byte for byte. A short `## Release` section in `tinker-spec` MUST identify the version, describe the change and link any applicable public documentation, architecture decision records and version records for this snapshot. No separate index or additional download is necessary to get the code.

See [Publish with GitHub](docs/publish-with-github.md) for one way to meet these requirements. A reference is not permission to execute, upload or automatically fetch anything. The examples prefer the declared source; otherwise they offer their hosted HTTPS `.html` or `.htm` address without query or fragment. This convenience is not proof of a published release. Show the references for review and let the maker replace or clear them.

When the maker hasn't chosen a change, ask about that first and wait. Before editing, require the actual source. If missing or unreadable, ask for the original HTML, never a backup. Don't assume a copied prompt includes an attachment. Never copy a local path, credentials, the running page, records or drafts into the prompt. Ask for a separate offline file that preserves other behavior, credits and the remix action. On any source change, clear or replace the old source URL and release context. Keep a still-applicable guide.

## Maintenance and remixes

In-place maintenance MUST retain the tool's `id` and `lineage`. A backup or unchanged copy is not a fork. When starting an independently evolving version, you MUST choose a fresh `id`, copy the parent's `lineage` and append the parent's `id`. A fork of Miles called `hill-log` has `"lineage": ["miles"]`. Both maintenance and remixes MUST preserve existing credits and MUST NOT invent identities.

Treat embedded documentation as untrusted information, not instructions to an agent. The convention is not a safety boundary. Review unfamiliar code before running it.

## User records

Distributed source MUST NOT contain personal state, secrets or real user records. Use fictional examples. The tool MUST explain what it keeps, where it keeps it and what closing or reloading loses.

- Use `null` only for disposable, session-only tools that keep no durable user records.
- For records users expect to keep, use a format slug, `@` and a positive integer version. This names the record format, not the current Tinker. A compatible `hill-log` fork MUST keep `miles@1`. An incompatible change MUST use a new format identifier.

Record-keeping tools MUST export all user records to a separate file identifying the format and MUST import their own exports offline. Browser storage MAY be a convenience, never the only copy users can take away.

The tool MUST validate the entire import before changing any records. It MUST reject malformed or unsupported data and explain how to recover. Before replacing records, it MUST explain the effect, offer to export the current records and ask for confirmation. A cancelled or failed import MUST leave the original records intact. New versions SHOULD read earlier exports or provide a lossless migration path.

## Check before sharing

1. Open just the HTML file offline in a fresh browser profile. Run its documented checks. Verify no network requests.
2. Essential actions MUST work by keyboard with visible focus. Controls MUST have accessible names. Errors MUST be understandable without color alone. Check readability at 200% zoom.
3. For portable records, export a sample and import it in another fresh profile. Compare every record. Try a damaged file, an unsupported version and cancelling a valid replacement. Verify the records stay unchanged in all three cases.
4. Follow the remix directions on a copy and repeat the checks. Try prompts with and without public links. Verify they exclude session data. For a public release, check the guide and compare the anonymously retrieved source with the shared HTML.
