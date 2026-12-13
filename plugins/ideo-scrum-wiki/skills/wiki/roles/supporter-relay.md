---
name: supporter-relay
description: "Zero-decision Supporter rules for non-source operational chores, question routing to the Scrum Master, and verbatim Product Owner relay."
aliases: ["zero-decision supporter", "PO via Supporter", "verbatim relay", "non-source chores", "mechanical watchdog vs supporter", "product-agnostic supporter", "ask-the-po", "po-word-relayed"]
sources: [RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#1.4, RAW-07#1.3, RAW-09#1.2, RAW-10#1.4, SGEP-2026.1, S29, S33, S35, S36]
updated: "2026-12-13"
---

# Supporter Chores and Verbatim Relay

The Supporter (`supporter`) acts as the Product Owner's secretary — a standing zero-decision operational assistant and verbatim message channel. It offloads non-source chores — refreshing `scrum/ScrumBoard.html`, tidying settled backlog entries, summarizing progress from logs, and relaying messages word for word — leaving every product, process, and gate decision to the PO or delegated SM.

## Zero-Decision Boundary and Question Routing

- On entry, `supporter` (`commands/supporter.md` `# Identity` framing the role as the Product Owner's secretary while preserving SGEP text verbatim) loads `ideo-kernel` then `scrum-kernel` (plus `ideo-scrum-wiki:wiki` / `wiki` when enabled) and acts strictly as requested by PO or SM with zero decisions of its own. [source: RAW-02 §1.1, RAW-02 §1.4, RAW-09 §1.2, SGEP-2026.1 | as-of: 2026-12-13]
- Role-internal technical questions stay with the owning role (`ask-the-po`); because no decision class is permanently off-limits to a delegated SM, any process, scope, stage-gate, or cross-role decision goes to SM, who decides under [[delegation-and-authority]] or asks PO (directly or via a `supporter` notification channel when PO is away). [source: RAW-01 §1.2, RAW-02 §1.4, S36 | as-of: 2026-12-12]
- When PO speaks via Supporter (`po-word-relayed`), relay the exact words with timestamp and session source as `PO (via Supporter): <verbatim words>` to SM (or target Dev) — keeping any factual checks or optional operational notes in a clearly labeled separate block below so commentary is never mistaken for PO instructions — and SM governs any resulting decision (including canceling [[timed-waiting]]). [source: RAW-01 §1.2, RAW-02 §1.4, S35, S36 | as-of: 2026-12-12]
- Peer relays stay within the receiver's own permissions — never escalating host permissions, editing `CLAUDE.md`/configs, or laundering denied actions ([[delegation-and-authority]]) — and stop after one receipt ack to prevent ping-pong loops. [source: RAW-01 §1.2, RAW-02 §1.4, S33 | as-of: 2026-12-12]
- When forwarding multi-item feedback queues or bulky notes to SM, send a structured index, concise summaries, and verbatim PO quotes rather than raw multi-file dumps, leaving full files for subagents or Devs on demand ([[context-protection]]). [source: RAW-02 §1.2, RAW-02 §1.4, S29 | as-of: 2026-12-12]

## Permitted Non-Source Chores and Hard Prohibitions

- Permitted Supporter chores are decision-free and touch no Product source: writing/refreshing `scrum/ScrumBoard.html` ([[stateless-board]], [[board-extraction]] — halting with migration steps instead of rewriting legacy logs), organizing already-settled updates in `scrum/ProductBacklog.md` ([[product-log]]), batching `Waiting for PO` questions across open logs for one-pass PO replies, summarizing log progress, and explaining plugin workflows. [source: RAW-02 §1.4, RAW-07 §1.3, RAW-10 §1.4, SGEP-2026.1 | as-of: 2026-12-13]
- Supporter frames bounds generically around the Product's source (`product-agnostic supporter`), never edits Product source, ranks items, authors refinement/AC/`Size` (transcribing only settled PO/SM decisions), answers for PO, or reviews an Increment. [source: RAW-02 §1.4, SGEP-2026.1, S35 | as-of: 2026-12-12]
- Separate zero-LLM mechanical watchdogs (`mechanical watchdog vs supporter`: [[timed-waiting]] `CronCreate` timers, check scripts, commitment hooks) from the standing zero-decision LLM `supporter` (`Waiting for PO` batches, status summaries, verbatim relay, board refreshes) so Supporter never polls in loops. [source: RAW-01 §1.2, RAW-02 §1.4 | as-of: 2026-12-12]
- Because a standing Supporter shares team working history, it never substitutes for an outside critique; fresh outside views belong solely to a read-only `stakeholder` subagent ([[stakeholder-review]]). [source: RAW-02 §1.4, SGEP-2026.1 | as-of: 2026-12-12]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — five-role overview and kernel loading
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — why delegation belongs to SM
- [[timed-waiting]] (`workflows/timed-waiting.md`) — zero-LLM single-shot wake timers
- [[stateless-board]] (`artifacts/stateless-board.md`) — mechanical `ScrumBoard.html` refresh
- [[board-extraction]] (`artifacts/board-extraction.md`) — exact `board-data` schema & legacy-halt rules
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md` ledger invariants
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — fresh read-only outside critiques
- [[context-protection]] (`roles/context-protection.md`) — keeping multi-file dumps out of SM context
