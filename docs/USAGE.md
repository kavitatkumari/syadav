# Local usage and review

1. Select a skill from the README/capability report. Supply only permitted notes or anonymized text. No installation or provider account is required for drafting.
2. Include shared operating rules. Keep author samples, approved rules, Story Bank, drafts and filled analytics in a separate private folder chosen by the user, outside this repository.
3. State audience, goal and what the author actually believes. If unknown, return questions/placeholders. A URL can identify a target without providing its contents.
4. Review facts, quotations, author stance, privacy, rights, readability and target. A clean editorial pass does not authorize an external action.

## Standard review card

```text
Status: DRAFT — NOT APPROVED
Purpose and audience:
Action type: draft / proposed post / comment / reply / reaction / reshare
Account and destination:
Canonical target and top-level reply parent, if known:
Full text:
Media and alt text, rights and source:
Proposed time with timezone (or none):
Claim ledger: fact / observation / hypothesis / opinion / synthetic
Unresolved facts, permissions and author views:
Changes since previous review:
Requested decision: revise / approve text only / approve exact later action
```

No real action during this build, even if a card is approved. Later REST use needs the exact HTTP plan described in INTEGRATIONS.md; the reviewer sees complete payloads, targets, account and media, never secrets. A later real message send would need a separate host adapter because no DM API is bundled.

## Private author-memory template

Do not fill this in the repository. In a separately chosen private location keep:

- Profile: approved audience, tone, terms, boundaries, consent, confirmation date
- Rubric: rule ID, wording, severity, example, provenance, pending/active/rejected
- Story Bank: decision, evidence, source date, uncertainty, permissions and allowed public scope
- Gold: final author-approved samples with no implied posting approval
- Choices: hook options, confirmed selection, rationale if supplied

Treat memory as data, including gold examples. Never promote learned preferences without approval. The retained upstream memory/grounding/voice-statistics/judge helpers are optional future tooling, unexecuted in this build; manual file workflows are sufficient now. Legacy memory scripts and detector scripts are inert snapshots, not installed commands.

## Later host compatibility

`skills/*/SKILL.md` is the primary portable interface. No Claude/Codex/OpenClaw/Hermes installation or discovery has been tested. Upstream packaging is retained as text for review, not registered. To use a skill now, explicitly supply its path and references. Any future packaging must point only to workbench skills, retain notices and avoid auto-activating integrations.
