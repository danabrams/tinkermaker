# 0001 · Publish the source as a versioned HTML snapshot

Accepted · December 11, 2026

**Problem.** Copying a prompt doesn't attach a local file. A fresh AI chat can't read the maker's filesystem. Pointing at the newest app can silently change what gets remixed, and copying the running page can expose personal records.

**Decision.** Share two public links: a reusable remix guide and the exact, unmodified HTML for the chosen release. Put the version, relevant decisions and documentation links inside the existing `tinker-spec` block. Keep the raw HTML sufficient on its own. A changed copy drops the parent's source URL until its maker publishes it separately.

**Why not a service?** The worked examples only need static files. A service would add accounts, custody of code and ongoing availability costs without helping an agent that can't open links. A future publisher could automate reviewing files, assigning stable URLs and checking anonymous access, using this same format.

**Trade-off.** The publisher must keep old URLs stable. An agent unable to retrieve the exact source must ask for the file before editing. The user can always open, edit and share a saved copy without the publisher.
