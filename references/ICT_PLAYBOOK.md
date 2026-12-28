# ICT/SI editorial playbook

All scenarios below are **synthetic teaching examples**, not Sandeep's experiences, client results or opinions. Validate real technical details against current product documentation before using them externally. Sources for editorial rationale: E1–E5 in EVIDENCE.md; study mapping in docs/STUDY_REVIEW.md.

## Start with a decision

| Reader | Problem | Useful artifact | Trade-off to explain |
|---|---|---|---|
| CIO / enterprise architect | An integration works in a demo but lacks an operating owner | Ownership and failure-mode map | Delivery speed versus operability |
| Infrastructure operator | A failover path exists but restoration assumptions are untested | Recovery rehearsal checklist | Availability versus testing disruption |
| Security / procurement | A supplier says “sovereign cloud” without defining boundaries | Evidence-request matrix | Locality, control, support access and portability are distinct |
| Cloud finance / application owner | A bill changes without a shared workload model | Cost-assumption worksheet | Elasticity versus predictability |
| Network lead | A rollout depends on access, permits and handover readiness | Dependency map | Technical readiness versus service readiness |

## Three draft structures

**Operational lesson:** reader problem → assumptions → actual constraint supported by evidence → decision rule → optional trade-off question. If no real incident is supplied, write an explanation or labelled scenario rather than a first-person story.

**Comparison:** name the confused concepts → compare purpose, boundaries and failure modes → show when each applies → disclose exceptions. Example: “Backup, replication and recovery testing answer different questions.” Confirm the definitions for the actual architecture; do not promise recovery from a diagram.

**Useful document:** promise one decision aid → define terms → decision tree/checklist → worked synthetic case → limits and source notes. Use accessible text, diagram labels and alt text; a PDF is a format option, not a reach shortcut.

## Optional story loop

Inspired by the study-reported many.talks.biz example (E9): stakes, a contextual question, an unexpected turn, payoff, then a related next question. Resolve the promise before re-hooking. An honest straight explanation may suit the topic better. No neuroscience or addiction claim is adopted.

Synthetic sketch: “A green integration dashboard can still leave an operator guessing.” Context: transport health and business reconciliation answer different questions. Turn: a success response does not by itself establish that the intended business record was processed correctly. Payoff: agree an owner, a reconciliation check, an exception queue and an escalation path. Re-hook: “Which check would your service owner want at handover?” This is general guidance; actual semantics depend on the system contract.

## Artifact: integration handover card

- Business outcome and system boundaries
- Message/record contract and version owner
- Authentication and authorization ownership, described without secrets
- Timeout/retry/idempotency assumptions and duplicate handling
- Reconciliation and exception handling
- Monitoring signal, owner and escalation
- Recovery rehearsal, acceptance evidence and known limits
- Data classification, retention and approved access

## Artifact: buyer evidence-request matrix

`claim | operational meaning | boundary | vendor evidence | independent check | owner | open issue`

For “data stays local”, ask separately about storage, processing, backups, telemetry, administrative access and sub-processors. Do not infer legal compliance from geography. Use a qualified review for jurisdiction-specific claims.

## Voice starter, not a personal profile

Editorial default: plain explanations for enterprise buyers and operators; a concrete trade-off and useful consequence; short paragraphs where helpful. This is an optional workbench default, not a claim about how Sandeep writes. Learn his actual preferences only from approved samples and confirmation. Keep domain terms when they improve precision; no mechanical vocabulary ban or invented odd-precision numbers.
