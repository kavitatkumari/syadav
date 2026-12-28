# Validation record — 28 December 2026

**Result: workbench-owned static inspection PASS. Runtime, model-behavior and live-integration tests were NOT RUN.**

## Actual checks

- Source archive matched the fetched Git tree: zero Git blob-hash mismatches across extracted regular files. Complete tree inventory: 359 entries, including directories; source manifest: 266 regular files plus 12 inventoried symlinks (278 file entries). No symlink was installed or followed.
- Twelve skill entrypoints found; basic name/description frontmatter checked; 100 local Markdown links in active workbench documents resolved.
- Eighteen Python source files parsed with AST, including the workbench-owned checker. Target modules were not imported or executed. No dependency installation occurred.
- All three copied REST clients construct GuardedSession; static inspection found no direct requests.get/post/put/delete/request bypass in those client modules. Both retained legacy DIY dispatch branches begin with a refusal. Host adapter checks found approval calls before MCP callback/subprocess sinks, disabled-by-default flags, shell=False, explicit environment and in-process replay bookkeeping.
- Retained inert upstream snapshots match manifest SHA-256 values byte-for-byte. The first checker run detected normalized whitespace in one snapshot; it was restored from downloaded bytes before the passing rerun.
- Full upstream MIT notice retained; integration and third-party license copies match. Root license and notices preserve upstream credit and distinguish original additions.
- Candidate distributable contains no RTF study, .env credential file, CSV/JSONL analytics export, PEM/key artifact or installed symlink. A limited content check for known private-study analytics markers found no matching files. This is not an exhaustive secret/PII certification.
- Initialized an empty local Git repository on main, with no remote, staging, commit, upload or release. Candidate source has 188 files excluding .git metadata at this review stage.

The checks were performed by the original workbench static checker and read-only inspection, not by running copied upstream tests. The checker is available as `tests/static_check.py`; it only reads source and parses AST/JSON. Its structural gate checks do not prove actual control flow, safety or service compatibility.

## Not validated

No copied upstream software, adapted integration module, provider probe, model evaluator or dependency was executed/imported. No live accounts, credentials, scraping, publish, scheduling, messaging, image generation, tool callback or custom executable was used. No claim of runtime test parity or host discovery/installation compatibility is made.

MCP generic invocation, four Apify contracts/normalization and custom-poster invocation are implemented source paths, not tested connectors. Precise remaining work: verify actual host tool IDs/schemas/content envelopes, provide a real reviewed custom poster, review dependencies, then separately authorize offline mock-based tests. Unsupported schema features and async host bridging require additional implementation; durable cross-process approval replay protection and human/account authentication remain host responsibilities. Detector execution and plugin registration remain inactive. See `docs/INTEGRATIONS.md`, `docs/PARITY.md` and `tests/TEST_PLAN.md`.

## Study and research verification

The full authorized Finder-supplied study was reviewed through ordinary access. The denied Documents original was not retried, no security settings changed, and neither study file was modified or copied into the project. Private analytics were excluded. Public research pages supporting the evidence ledger were retrieved, but individual creator snapshots, interactive LinkedIn-specific Buffer values and all footnotes were not independently revalidated. The supplied reel was unavailable. No neuroscience/performance guarantee is adopted.

Before any later distribution, inspect the complete candidate and any future Git history for private material. `.gitignore`, marker scanning and static parsing do not replace that review.
