# Capability parity and limitations

Baseline: sergebulaev/linkedin-skills at the commit in third_party/upstream-manifest.json. “Workflow implemented” means a usable skill procedure exists, not that agent behavior has been tested. “Source retained” means code is present, not that a service call succeeded. All external integrations remain disconnected. Full live parity is **not validated**.

| Upstream capability | Workbench implementation | Remaining gap / deliberate change |
|---|---|---|
| Post writer: standard, transcript, pair, distinct hook ideas, opinion slots, quotes | linkedin-post-writer + source ledger; grounding.py retained | No live drafting eval. No mandatory numeric/first-person quota; does not invent facts. |
| Founder angles and goal-based hooks | Post writer/planner founder lens; upstream founder-topic library retained as text; adapted 20-family hook menu | No guaranteed “proven” multiplier; reference menu is an adaptation, not exact formula-name parity. |
| Comment drafting | linkedin-comment-drafter; Apify post/comments and Publora comment source retained | Pasted context now; live reads/writes need later approved plan and dependencies. |
| Reactions and reshares | Separate review cards; create_reaction/create_reshare/repost source retained | Separate approval per action; reshare parent unresolved means stop. |
| Single and whole-thread replies | linkedin-reply-handler, filtering, parent tracking and review table; client path retained | Nested parent semantics from upstream need current API confirmation; no burst publishing. |
| Post audit | Humanizer audit: facts, opinion, rights, target, readability and source limits | No claims to know secret algorithm rules. |
| Humanizer rewrite / emoji / rule explainer | Humanizer modes and descriptive style checks | No detector-evasion claims, mechanical vocabulary ban or invented precision. |
| Voice profile and author rubric setup | Approved samples → proposed rules → explicit confirmation; manual external-memory workflow | Sandeep's samples not supplied; profile remains unfilled. |
| Judge and capped revision loop | Humanizer judge brief and at-most-three-round procedure; judge/voice_stats/grounding source retained | Fresh-context evaluation not run; host must arrange a separate authorized conversation/process later. |
| Learn from author edits / gold examples / hook choices | Explicit proposed preference confirmation and external private memory; memory.py retained | No automatic learning or import of study analytics into memory. CLI scripts retained only as text. |
| Multi-detector comparison | Detector API/manual/demo source and references retained as inert text | No active gated detector adapter. Provider disclosure approval and runtime tests required. Scores are not authorship proof. |
| Hook extraction | linkedin-hook-extractor + 20-family adaptation and blank template | No causal “why it worked” assertion or copying distinctive wording. |
| Seven-day plan, daily comment targets, inbound readiness, founder mode | linkedin-content-planner with evidence needs, rest/research slots, profile alignment | No invented targets or fixed timing/pillar quotas; Notion/Airtable export is text only. |
| Thread monitor and follow-up | linkedin-thread-monitor; recent comments + comments REST source retained | No background scheduler; no mandatory 6–24h/72h rules; deletion cannot be inferred from incomplete snapshots. |
| Engager analytics / ICP / multi-post dedup / action lists | linkedin-engager-analytics with confirmed ICP, unknowns, aggregate reporting | No invented prospect fit or intent; personal rosters stay private; DM sending unavailable. |
| Profile audit / rewrite | Nine-section profile workflow and recommendation-request drafts | No profile scraping/edit API; needs pasted sections; no conversion forecast. |
| Employee advocacy launch/governance/cadence/ROI | linkedin-employee-advocacy, 14-day launch, voluntary participation and named-author approval | No high-trust approval bypass, raw reach leaderboard or guaranteed 8x claim. |
| Repurpose tweet/thread/video/blog/newsletter | linkedin-repurposer, source-to-draft mapping, native draft and optional artifact | Requires actual source/transcript and rights; no invented missing segments, universal length or mandatory link removal. |
| Interview: Story Bank and focused post | linkedin-interviewer with read-back, provenance, privacy and consent | No fabricated author experience; approved bank stored outside distributable only. |
| URL parsing, URNs, reshare resolution, two-level flattening | url_parser and backend helpers retained | Code parsed, not run; current platform semantics untested. |
| Apify REST / MCP reads | Gated REST clients; four-actor MCP reference preserved | Generic gated host adapter plus four bounded Apify input contracts and result normalization implemented; exact host binding/schema verification remains undone. |
| Publora publishing, scheduling, cancellation/status, deletion, connections | Gated REST source with default-deny transport and retained delete-status guard | No schedule CLI activated; no external writes tested. Upstream approval formatting alone is not a runtime gate. |
| Publora MCP post/profile stats | Upstream connector descriptions retained | Generic host adapter implemented; upstream lacks stable vendor tool IDs/schemas. Stats must be supplied by a reviewed host tool; no REST equivalent is invented. |
| Pixfaro illustrations, edits, grids, overlay, quote/template cards, logo | Gated REST and high-level helpers retained | No media generated; JSON upload supported by gate, raw/multipart denied; models/prices not verified. PDF doc publishing unestablished. |
| Custom poster | Upstream interface preserved as source text | Registered executable/hash-bound host adapter implemented for later explicit use; legacy environment dispatch disabled; no actual poster supplied or tested. |
| Config diagnostics / selftest / actor checks | Source and test plans retained for review | Not executed: some diagnostic paths contact services, spawn tools, clone or run tests. |
| Plugins, Claude mirrors, Codex marketplace, OpenClaw/Hermes | Upstream packaging/symlinks inventoried; text manifests retained; portable workbench skills | No auto-install or discovery registration; symlinks not reproduced; host packaging untested. |
| Upstream tests, eval fixtures and recorded runs | Test source inventoried/read as data, snapshots retained except recorded fixtures/runs | No upstream test execution. Recorded datasets omitted to avoid redistributing people/observation records. New static checks plus future behavioral plan included. |

The repository covers every upstream function family in its workflows, adapted code or explicitly identified preserved-source path. Detector execution and plugin installation remain inactive. Generic MCP and custom-poster adapters are implemented but unexecuted; vendor-specific host bindings and a real custom poster remain unverified, so tested integration parity is not claimed. No later-action approval is implied by creation of this folder.

New host adapter details and precise remaining blockers are in INTEGRATIONS.md. Host callbacks do not authenticate a human by themselves, and arbitrary custom executables remain trusted code rather than sandboxed integrations.
