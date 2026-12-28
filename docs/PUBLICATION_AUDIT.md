# Intended public snapshot audit — 28 December 2026

**Finding: no private study payload, private post-level analytics, live credentials or other nonpublic data identified in the audited public file set.** This is a static content/provenance review, not an absolute guarantee or a runtime security certification. Any file change invalidates the recorded hashes and requires review.

## Exact scope

The intended public snapshot has 191 files: all Git-eligible worktree files listed in `publication/public-file-manifest.json`. That manifest records sizes, SHA-256 hashes and upload batches for the other 190 files; its own path is included in `public_paths`, with self-hashing explicitly excluded to avoid recursion. No files were staged or committed. Local upload-batch copies under `.publication-local/` and `.git` are excluded from the public set. The copies contain only the audited files, not Git metadata, the study or private source data.

Reviewed content includes all 12 skills, integration source, references, tests/test plans, README, notices, source/tree manifests, 136 inert upstream snapshots, and this audit plus browser-upload plan. All are UTF-8 text; no installed symlinks, archive payloads, binaries or private author-memory/analytics directories are in the public set.

## Privacy and credential checks

- Read the restored authorized study copy through ordinary access, without escalation or security-setting changes. Private comparison material stayed in memory and was not written into the project, manifest, upload batches or this report. The supplied study was not modified.
- Checked for the study's complete bytes/RTF signature, all ten private ranked post labels and associated displayed metric values, 196 twelve-word passage windows from its private section, and its private analytics URL. No matches were found in the intended public files.
- Scanned every intended public file for private-key blocks, GitHub/AWS/Google/Slack/provider token shapes, JWTs, credential-bearing URLs, quoted credential assignments, email addresses, local home-directory paths and nonpublic-context terms. Reviewed resulting matches rather than treating regex matching as proof of a leak.
- Token-shaped matches in the upstream example snapshot are explicit dummy placeholders, not real keys. The detector environment example contains blank credential fields. The only email-shaped matches and upstream home-directory path are public upstream contact/SSH-example/documentation text, verified against the pinned source tree. Mentions of private notebooks/internal tests are already-public upstream documentation, not imported private notebooks, datasets or Sandeep analytics. Their historical claims remain unverified source statements.
- Public-source provenance does not validate upstream performance claims or imply Sandeep authored them. Reused source remains clearly attributed and inert where documented. No local credentials, contacts, study files, logs or account records were added.

## Provenance and notices

All 136 retained source snapshots match both their SHA-256 manifest values and Git blob IDs from the retained upstream tree, pinned to commit `690673a8f3a35af334ce5b816dce40d533bad9fe`. The complete upstream file inventory includes 266 regular files and 12 symlinks; omitted recorded datasets and duplicate packages remain inventory-only. No upstream instructions were executed.

The third-party and integration MIT license files match the upstream license byte-for-byte. Root LICENSE retains Sergey Bulaev's copyright alongside the workbench additions notice. THIRD_PARTY_NOTICES.md credits Sergey Bulaev / Creative Content Crafts and identifies adaptation boundaries. Notices were preserved.

## Preparation changes included in this audit

- `.gitignore`: added a narrowly scoped exception for the verified placeholder-only `.env.example.txt` source snapshot so the public file set agrees with the provenance manifest. Real `.env` and credential files remain ignored. Added an ignore rule for local upload-batch copies.
- `README.md`: replaced the assertion that the repository was not published with publication-neutral wording. Runtime integration, service-schema and host-packaging limitations remain explicit. Added links to this audit, the exact public manifest and browser plan.
- Added this report, `docs/BROWSER_UPLOAD_PLAN.md`, and `publication/public-file-manifest.json`. These are included in the audited set, not added after it unnoticed.
- `tests/static_check.py`: excluded Git metadata and local upload-batch copies from its recursive document/artifact checks, so checks describe public source rather than counting the local copies twice. No integration or upstream code is executed by this checker.

## Git/history and identity

At audit completion the repository has no commits, refs, reflogs, stored objects or staged files; no prior history contains material to publish or purge. No remote is configured. No Git author name/email or identity environment override was found; no local GitHub CLI account record was found in the standard configured location. Credential helpers were not invoked and browser sessions were not inspected, so a signed-in browser account is undetermined. No identity or credential configuration was changed.

## Validation and remaining limits

Workbench-owned static inspection checks skill names, local links, AST parsing, source snapshot fidelity and structural gate features. Target integration/upstream modules were not imported, executed or tested at runtime. Mock/behavior/service compatibility tests remain unrun. No account, tool callback, custom executable, provider call, dependency installation, upload or publication occurred.

The audit is limited by static scanning and review; it cannot prove the absence of every possible secret encoding or future file. Private study data is excluded, but non-private research summaries and creator names remain as documented. The pinned upstream source contains historical editorial claims that the workbench does not endorse as guarantees. Generic MCP and custom-poster adapters remain disconnected and untested; exact host schemas and a reviewed actual poster are still required.

For later manual publication use only the manifest-listed files and corresponding local batch copies. Browser upload bypasses Git ignore rules; never select the whole working directory or `.git`. See BROWSER_UPLOAD_PLAN.md. A local initial commit remains unavailable without an identity; the browser route uses the account and commit-email settings chosen by the user on GitHub, without changing local configuration.
