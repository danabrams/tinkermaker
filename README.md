# TinkerMaker

A Tinker is a small app you can send as a file. Open it in a browser, keep your own copy, and use a coding agent you already have to change it. The next person needs neither your account nor your conversation.

## Try one

Download [Spokes or Loop from the release](https://github.com/danabrams/tinkermaker/releases/tag/v0.1.1). Open the saved `.html` file in a browser, even offline. Both examples include the [MIT license](examples/LICENSE). Keep that notice when you share a remix.

- [Spokes](examples/spokes.html) is a bike service journal. Record work on a part and export your log **before closing**. The HTML is the tool, not a backup of your entries.
- [Loop](examples/loop.html) is an eight-step drum machine. Change the beat and press Play. Your pattern lasts until you close or reload the page.

Only open HTML you trust. A Tinker is executable software, not a sandbox or proof of authorship. Share the app file, not your personal data export.

## Make it yours

1. Open **Remix it**. Pick a suggestion, describe your own change, or leave the box blank to brainstorm in your AI chat.
2. Check **Your prompt**, then choose **Copy prompt**. If copying is blocked, copy the selected text manually.
3. Paste into your preferred AI chat. Both examples link to [how to remix](REMIX.md) and the exact app source, even when opened from disk. You can brainstorm right away. If your AI can't read the source, attach the original `.html` before editing, never your journal backup.

For example, try “Let me mute each instrument without losing its pattern.” The prompt asks for a separate file. The app never uploads anything, and copies neither its code nor your current work into the prompt.

Choose **Review remix links** to check, change or clear the URLs for this prompt. That does not edit the saved file. Copying a prompt does not attach a file.

The file carries a description of its current behavior, checks, credits and remix notes. Keep the original until you have opened the new copy offline. Try both the change and something that worked before. For a record-keeping tool, export fictional records and restore them in a fresh browser profile before trusting it with your own data.

## Share your Tinker

**Just sending a copy?** Send the `.html` file. No account or public upload required.

**Want someone to remix it with just a prompt?** [Publish with GitHub](docs/publish-with-github.md) using a browser and your own coding assistant. The guide includes a prompt you can copy. The [publishing convention](PUBLISH.md) works on any host: one link teaches the remix, the other returns the exact file they opened.

## Start from an idea

Give [the authoring skill](skills/tinkermaker/SKILL.md) to Claude Code or Codex as guidance, then describe the tool you want. No installation is necessary for this approach. The skill is for the maker, not a runtime dependency.

> Make me a Tinker for choosing tonight's dinner from five family favorites. We want to pass the phone around and each veto one dish.

## Inside the project

- [Convention 0.1](SPEC.md) and [starter notes](bootstrap.txt) define what travels with the app, without prescribing how it looks.
- [Release history](RELEASES.md) and [decision records](docs/adr/0001-release-snapshots.md) explain what's published and why.
- [Vision](VISION.md) covers ownership, sharing and possible community markets.

Optional developer checks, from the repository root with Python 3.10 or newer:

```sh
python3 evaluation/check.py examples/spokes.html examples/loop.html
```

If Node.js is already installed, add `--check-js` to the checker command to catch inline script syntax errors. Neither check proves the app works, is accessible or is safe.

In the research workspace only, `evaluation/README.md` describes the matched controls and `evaluation/RESULTS.md` records the pilot. `python3 evaluation/replay.py pilot-copies` reproduces the frozen experiment in a new directory without model calls. The pilot includes a deliberately preserved failed result; use the examples above for working copies.
