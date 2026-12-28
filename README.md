# LinkedIn Creator Workbench for Sandeep

A set of 12 creator skills for enterprise ICT and systems integration. Covers writing, comments, replies, voice and audits, hooks, planning, monitoring, audience analysis, profiles, advocacy, repurposing and interviews. It adapts [Sergey Bulaev / Creative Content Crafts' linkedin-skills](https://github.com/sergebulaev/linkedin-skills); see [attribution](THIRD_PARTY_NOTICES.md).

**Default: no external action.** No account connections, credentials, scraping, publishing, messaging, upload or release occurred during this build. Functional Apify, Publora and Pixfaro source paths are retained behind a new request gate, with separate MCP-host and registered custom-poster adapters for later authorized use; no claim of live compatibility or tested runtime safety is made. There is no automatic publisher, scheduler daemon or background monitor.

## Start locally

No installation is needed to review or use the drafting workflows. Give your assistant the relevant `skills/<name>/SKILL.md`, [operating rules](references/OPERATING_RULES.md), and permitted notes. Do not load the upstream snapshot as instructions. No user skill directories or global configuration have been changed.

Examples:

- “Use linkedin-post-writer with these approved notes about cloud exit planning. Offer different hook ideas. Flag missing facts and my missing opinion.”
- “Use linkedin-reply-handler on this pasted, anonymized thread. Draft only; include the top-level parent and the exact reply target.”
- “Use linkedin-humanizer in audit mode. Check claims, confidentiality, readability and my approved voice rules.”
- “Use linkedin-content-planner for enterprise IT buyers. Plan a week around resilience, integration trade-offs and governance; leave facts needing evidence blank.”

[Usage](docs/USAGE.md) explains inputs, output cards and review. [ICT playbook](references/ICT_PLAYBOOK.md) provides synthetic examples and artifacts. [Capability parity](docs/PARITY.md) states exactly what is preserved, adapted, untested or unavailable. [Integration guide](docs/INTEGRATIONS.md) explains later activation without connecting anything now.

## Evidence and study

The full Finder-supplied study was read through ordinary permitted access after the original Documents path was denied. The file and private analytics remain outside this repository. Only public-source learning, general ICT framing and a non-private testing method are included. See [study mapping](docs/STUDY_REVIEW.md) and [evidence ledger](references/EVIDENCE.md). Performance ideas are hypotheses or observations, never guarantees. Sandeep's voice, career, clients and opinions are not invented.

## Review status

This repository provides source skills and integration adapters. [Validation](docs/VALIDATION.md) records actual static checks; [test plan](tests/TEST_PLAN.md) contains unexecuted runtime and behavioral acceptance cases. Nothing from upstream was executed, imported or installed during the build. Runtime integrations, packaging/agent discovery and external service schemas remain untested.

The [publication audit](docs/PUBLICATION_AUDIT.md) and [public file manifest](publication/public-file-manifest.json) identify the reviewed snapshot; the [browser-upload plan](docs/BROWSER_UPLOAD_PLAN.md) describes a later manual publication workflow. Changes after that audit require a fresh review. `.gitignore` is defense in depth, not a confidentiality guarantee. Keep all drafts, author memory, analytics, approvals and credentials outside the repository. Do not copy the study into it.

License: MIT for workbench code and documentation, with required upstream notices. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
