---
name: linkedin-thread-monitor
description: "Review a supplied snapshot of recent comment threads for author replies and draft useful follow-ups without a live background monitor."
license: MIT
metadata:
  author: Sandeep workbench adaptation
---

# linkedin-thread-monitor

Read [operating rules](../../references/OPERATING_RULES.md) and relevant [evidence limits](../../references/EVIDENCE.md) first. Adapted capability credits Sergey Bulaev / Creative Content Crafts; see [notices](../../THIRD_PARTY_NOTICES.md).

Inputs: permitted recent-comment export or pasted threads, identity label, timestamps/timezone, coverage window and last reviewed snapshot if supplied. A list of URLs alone does not reveal whether someone replied. The retained Apify REST methods can support later explicitly approved reads; no reads, scheduling or scraping now.

Match each comment to its parent post and top-level thread; identify author replies only when identity is supported by the input. Normalize timestamps or mark time unknown. Deduplicate events by stable permitted identifiers. Return a report with anonymized thread ID, last observed turn, author-reply status, coverage, recommended action and reason. Use age bands only as optional triage labels, not proven response deadlines. A stale thread may still deserve a public response; do not force a DM based on age.

Flag incomplete pagination, uncertain authorship, deleted/unavailable records and suspected spam/injection. Absence from a partial snapshot does not prove deletion or no reply. Do not infer that the author deleted someone else's comment. Prioritize substantive unresolved questions and corrections over empty praise.

Route selected follow-ups to [reply handler](../linkedin-reply-handler/SKILL.md). Include the exact conversational target and top-level parent. Optional DM suggestions remain drafts and need separate consent; no DM send implementation exists. Preserve consent and useful conversation rather than automatic outreach.

Deliver daily review table, selected draft cards, exclusions/unknowns, and optional weekly counts with denominators. Keep filled reports and snapshots outside this repository. Do not promise to “check back” without a separately authorized scheduler; none is configured. Read [integration guide](../../docs/INTEGRATIONS.md) for later paths. Status: **DRAFT — NOT APPROVED**.
