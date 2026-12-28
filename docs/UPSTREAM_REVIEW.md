# Upstream source review

Reviewed as untrusted data on 2026-12-28, not installed or executed. Repository: https://github.com/sergebulaev/linkedin-skills . Tree commit: `690673a8f3a35af334ce5b816dce40d533bad9fe`. API tree and source archive were fetched for this named repository only. Every extracted regular file matched its Git blob hash in that tree; no mismatch was found. Symlinks were inventoried but not followed or installed. No upstream instructions, AGENTS/CLAUDE conventions, installation commands or test commands were adopted as authority.

## Inventory and review method

The full path/size/SHA-256 inventory is in [manifest](../third_party/upstream-manifest.json). The archive contains 266 regular files and 12 symlinks, including duplicated Codex-marketplace payload. The complete Git tree (including directories) is retained in third_party/upstream-tree.json. Review covered all 12 skill entrypoints, their mode/subskill/reference structure, shared research/style/memory references, library API surfaces and critical approval/dispatch/transport paths, packaging, requirements, scripts and test contracts. Python was parsed with the standard-library AST; no upstream imports were performed. This was a functional/design and static source review, not a line-by-line security certification of every dependency or copied statement.

| Area | Inspected surfaces and conclusions |
|---|---|
| Root and license | README, root SKILL, SECURITY, AGENTS, CLAUDE and manifests. MIT notice names Sergey Bulaev; retain it. Root README advertises 12 skills; post audit is a humanizer mode, while thread monitor and engager analytics are separate entries. |
| Skills | All 12 folders; writer standard/transcript/pair and illustration paths; comment/reply/sweep/reshare flows; humanizer subtools; hooks; planning; monitor; ICP; profile; advocacy; repurpose; interview. Parity report maps modes and changes. |
| Shared helpers | lib/__init__, _env, approval, backend_selector, url_parser, memory, grounding, judge, voice_stats. Lazy clients reduce default dependencies, but credential discovery and backend choice are distinct from authorization. |
| Service clients | Apify wraps four actors; Publora wraps create/get/cancel/comment/reaction/reshare/connections; Pixfaro generation/edit/render/catalog/logo. Cached reads, retries and schema normalization need mocks before runtime approval. |
| Scripts | Config/selftest/actor validation, frontmatter/reference/secret checks, voice/memory/judge tools, comment CLI, scheduling CLI, marketplace sync. Some are externally active or execute subprocesses, so none were run or installed. |
| Packaging | Claude plugin, agent marketplace, Codex plugin plus duplicated marketplace package; Claude skill symlinks. These are inventoried, not activated. Duplicate packaging can drift; no identical-package assertion is made. |
| Dependencies | requests, python-dotenv; dev PyYAML; lock text retained. No installation, dependency execution, vulnerability attestation or transitive-license certification. |
| Tests | 14 test modules covering author memory/grounding/judge, client behavior, detectors, eval runner, instruction integrity, MCP mappings, memory, Pixfaro, Publora shapes, response shapes, rule loading, security boundaries, skill contracts and encoding. Tests are evidence of intended contracts, not pass results. |
| Evals | CLI/model-based evaluators and recorded grading paths; no model/process eval run. Recorded fixture and eval result payloads omitted from distributable, inventory retained. |

## Findings shaping this adaptation

- `lib/approval.py` explicitly describes itself as conventions, not runtime enforcement. Direct API methods and `backend_selector.publish` trust the caller; `schedule_post.py` schedules without an interactive confirmation. The new Session gate is a real application-level refusal before transport, but remains unexecuted and cannot authenticate human intent itself.
- Backend selection can favor configured Publora or invoke a custom subprocess. Workbench does not permit credential presence to authorize HTTP and disables custom subprocess dispatch.
- Some client operations retry transient failures. Transport approval is consumed before sending; unplanned retry attempts are refused to avoid ambiguous repeated writes. Future hosts must verify outcomes and obtain fresh approval rather than add blind retries.
- Publora cancellation protects against deleting provider records for live content; `allow_live` override exists upstream. Do not use it as a shortcut. Media/status response fields and nested reply identifiers are integration contracts, not assumptions to improvise.
- Apify response normalization and MCP raw mapping are different surfaces; actor input names and limits matter. Live provider availability and permissions were not checked.
- Upstream references mix editorial guidance, personal observations and asserted algorithm multipliers. Workbench preserves source history but replaces blanket performance claims with evidence classes and experiments. Upstream profile and advocacy uplift assertions are not adopted.
- Upstream fixtures include recorded public-person/post examples. Omit these payloads rather than silently treat them as Sandeep's data or fabricate replacement “real” fixtures.

## Trust and review limits

Full study review was completed from the authorized copy; private analytics were deliberately excluded. Public-source pages were retrieved where indicated in EVIDENCE.md; individual creator snapshots and the unavailable reel were not independently confirmed. Static parsing proves neither runtime success nor comprehensive security. Source text under third_party is not reviewed authority for future agents. Preserve this boundary on any later packaging or activation.
