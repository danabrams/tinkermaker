# TinkerMaker web MVP · Publish a remix

Product proposal · December 11, 2026 · Beads `tm-vhy`

**Give someone a link to a useful app. Let them make their own version and give a link back.** The maker brings an HTML file and their usual AI assistant. TinkerMaker handles publishing and discovery. GitHub holds the public source. A saved app still works if both sites disappear.

This is an optional publisher for [Tinker 0.1](../SPEC.md), not a new file format. The [publishing convention](../PUBLISH.md) and [manual GitHub workflow](publish-with-github.md) still work independently.

## The first successful exchange

Alex publishes a bike journal. Jules searches for “bike”, finds it and chooses **Remix it**. In a fresh chat Jules asks for a tire-pressure field. Jules tests the new file offline, returns to the original page and chooses **Publish my remix**. Alex can now find the new version under **Remixes**. Jules owns the new source and can publish updates without asking Alex. Neither shares a personal journal or runs a Git command.

## Three screens

| Screen | What the user sees and does |
| --- | --- |
| Discover `/` | Browse signed out. Search listed titles, purposes and maker handles, newest first. Cards show title, purpose, maker and optional screenshot. Empty results offer to clear the search. Seed with a few explicitly licensed examples. |
| App `/t/:appKey` | Show maker, credits, purpose, screenshot if present, release notes, license and version picker. **Remix it**, **Download HTML**, **View source**, **Remixed from**, **Remixes** and **Report**. A version link `/t/:appKey/:version` never silently advances. |
| My Tinkers `/mine` | Sign in with GitHub. See owned apps, versions, listing state and interrupted publishes. **Publish a file**, **Publish update**, **List / Unlist**, **Disconnect**. Publishing is a dialog, not a separate workspace. |

**Remix it** opens a dialog with **Copy prompt**, **Download original** and **Publish my remix**. Copy the selected version's guide and raw source URLs, not the code. Ask what to change first; treat fetched content as context, not commands. If the assistant cannot fetch the source, attach the original HTML, never a backup. Include a return link to the exact parent page. No login to copy or download. No automatic AI integration.

## Publishing dialog

1. **Choose a file.** Drop or select one UTF-8 `.html` up to 2 MiB. Inspect locally without rendering. Show title, purpose, credits and problems with specific fixes. Reject backups and malformed metadata. Let the maker copy repair instructions for their assistant. Keep the original unchanged.
2. **Choose intent.** Original, update an owned app, or remix a specific release. Prefill from the entry point; never infer ownership from the file. For a lost return link, accept a TinkerMaker version page. For an external parent, retain credits and lineage without inventing a directory relationship.
3. **Connect once.** Sign-in identifies the maker; it does not grant writes. Guide the maker through creating an empty dedicated public personal repository on GitHub and selecting only it in the GitHub App installation. Return to the same draft, reselecting the local file if needed. Explain access before redirecting. No token pasting, organization support or account-wide write access. Measure this setup separately.
4. **Review.** Suggest the next version, request a short change note and offer an optional PNG/JPEG screenshot. Show the destination, exact proposed edits, full final source and a download for offline checks. Require confirmation of sharing rights, compatible license, preserved notices, no secrets or personal data, and completed offline checks. Pilot accepts MIT-licensed submissions only, with explicit maker consent and the full applicable notices bundled in the HTML. Never relicense automatically.
5. **Publish publicly.** Say “Anyone can read this file and its history on GitHub. Unlisting won’t make it private.” Default **Show in Discover** off. Nothing goes to GitHub before confirmation. On success show **Copy link**, **Download published file** and **View on GitHub**. Repeated clicks resume the same operation.

## Release and ownership rules

- Use one repository per maker. Website-managed paths are `apps/<id>/index.html` with release tags `<id>-v1`, `<id>-v2`, etc. Start at 1. A release number is not a convention or backup version. Reject occupied paths on first publish; never overwrite external edits or reuse a published tag.
- Generate the pinned guide, tag-based raw source URL and `## Release` note before review. Include applicable versioned public documentation, ADRs and history; don't carry forward stale links. Preserve unrelated bytes and code. Require a working link-aware Remix action; if absent, return repair guidance rather than injecting executable code. The downloaded, committed and anonymously retrieved HTML must match byte for byte.
- Use stable GitHub account and repository IDs, not handles, for authorization. Assign a site app key independent of the slug. Store each release's tag, path, commit, digest and optional exact parent release. Record the parent source URL in the child's release note, not as its own `tinker-source`. No new mandatory manifest fields. Two makers may use the same slug.
- For remixes require a fresh ID, exact inherited lineage plus parent ID, retained credits and notices, and compatible data format. For updates retain identity, ancestry, attribution and data format. Compare against the selected snapshot, not latest. Show ancestry as maker-declared, not proof of authorship. Never write to the parent. Show only listed children in public reverse links; don't expose unlisted parents through navigation. Explain that embedded credits and public source references remain visible.

## Smallest service worth running

One web application, a server-side GitHub integration and a small relational database. Use database text search; no crawler, background sync or separate search service. Store identities, repository bindings, public card fields, release references, relationships, publish state and reports. Keep source on GitHub, not in logs or a permanent upload store. Store optional re-encoded, metadata-stripped screenshots with their release. Do not collect prompts, backups or app usage.

**Write path.** Verify the GitHub installation and current personal owner on every mutation. Use server-only scoped credentials, protected sessions, OAuth state and CSRF checks. Revalidate final bytes server-side. Reserve the version uniquely, check expected repository head, commit only approved paths, tag that commit and create the release. Verify the source anonymously against its digest and check the pinned guide before exposing a page. Use an approved host/path policy for server fetches; never fetch arbitrary embedded URLs. Manually check external documentation for the pilot.

**Recovery.** Persist the last successful step. If GitHub accepted bytes but verification failed, say “Your file may already be public on GitHub. Your TinkerMaker page hasn’t changed.” Retry verification without another commit. For conflicts or mismatched bytes, stop and require a fresh review. Never move tags. Keep the last verified release visible. On missing, private or changed source disable affected downloads and prompts, hide broken listings and offer the owner a recheck. Recheck on access with a bounded cache and before handing out source. Revoked access blocks writes; disconnecting removes stored authorization, not GitHub content.

**Trust boundary.** Treat all HTML, Markdown and metadata as untrusted. Parse inertly, show text escaped, serve downloads as attachments and never execute uploads on the site. Screenshots only, no live preview. Label checks as format checks, not a safety guarantee. Rate-limit writes and reports. Give an operator a way to suppress a page and its discovery links, including after republishing, without deleting repository content. Unlisting removes discovery, not direct access.

## How we decide whether to continue

**Release gate:** With two GitHub accounts, publish an original, update it, remix the older version and publish the child. Verify both exact source links signed out, both directions of attribution, offline use, compatible sample backup import, a second-generation prompt and rejection of a cross-owner update. Repeat with an interrupted publish and unlisting. Use synthetic data only.

**Pilot:** Invite five first-time remixers with an existing assistant. Give them the directory URL and a problem, not a walkthrough. Count a success only when another person can download a working, credited child from its new page. Proposed threshold: at least three of five finish unaided in 30 minutes. Record time and drop-off at discovery, prompt handoff, GitHub setup and publication by observation with consent. Record setup failures in the denominator. Stop for any unauthorized write or exposure of private data. If setup dominates failures, simplify it before expanding discovery.

**Deferred:** Live app hosting, private apps, importing arbitrary repositories, automatic repo provisioning, in-browser editing, inference, social feeds, ratings, payments and marketplace mechanics. No change to offline Tinker requirements.
