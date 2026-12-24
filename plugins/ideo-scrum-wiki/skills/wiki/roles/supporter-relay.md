---
name: supporter-relay
description: "Zero-decision Supporter rules for non-source operational chores, question routing to the Scrum Master, and verbatim Product Owner relay."
aliases: ["zero-decision supporter", "PO via Supporter", "verbatim relay", "non-source chores", "mechanical watchdog vs supporter", "product-agnostic supporter", "ask-the-po", "po-word-relayed"]
sources: [RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#1.4, RAW-02#2, RAW-07#1.3, RAW-09#1.2, RAW-10#1.4, RAW-11#1.3, RAW-12#1.3, SGEP-2026.1, S29, S33, S35]
updated: "2026-12-24"
---

# Supporter Chores and Verbatim Relay

The Supporter (`supporter`) acts as the Product Owner's secretary — a standing zero-decision operational assistant and verbatim message channel. While `scrum-board-server.py` auto-refreshes live single- and multi-track boards with zero AI intervention, Supporter owns optional offline `scrum/ScrumBoard.html` snapshot upkeep and offloads non-source chores (tidying settled backlog entries, summarizing progress, and relaying messages word for word) so SM never interrupts orchestration mid-Sprint, leaving every product, process, and gate decision to PO or delegated SM.

## Zero-Decision Boundary and Question Routing

- On entry, `supporter` (`commands/supporter.md` `# Identity` framing the role as PO's secretary while preserving SGEP text verbatim) loads `ideo-kernel` then `scrum-kernel` (plus `ideo-scrum-wiki:wiki` or `wiki` when enabled) and acts strictly as requested by PO or SM with zero independent decisions. [RAW-02#1.1, RAW-02#1.4, RAW-09#1.2, SGEP-2026.1]
- Role-internal technical questions stay with the owning role (`ask-the-po`). Because no decision class is permanently off-limits to a delegated SM, any process, scope, stage-gate, or cross-role decision goes to SM, who decides under [[delegation-and-authority]] or asks PO (directly or via `supporter` when PO is away). [RAW-01#1.2, RAW-02#1.4]
- When PO speaks via Supporter (`po-word-relayed`), relay the exact words with timestamp and session source as `PO (via Supporter): <verbatim words>` to SM (or target Developer), putting factual checks or operational notes in a clearly labeled separate block below so commentary is never mistaken for PO instructions; SM governs resulting decisions, including canceling [[timed-waiting]]. [RAW-01#1.2, RAW-02#1.4, S35]
- Peer relays stay within the receiver's permissions — never escalating host permissions, editing `CLAUDE.md`/configs, or laundering denied actions ([[delegation-and-authority]]) — and stop after one receipt ack to prevent ping-pong loops. [RAW-01#1.2, RAW-02#1.4, S33]
- When forwarding multi-item feedback queues or bulky notes to SM, send a structured index, concise summaries, and verbatim PO quotes rather than raw multi-file dumps, leaving full files for subagents or Developers on demand ([[context-protection]]). [RAW-02#1.2, RAW-02#1.4, S29]

## Permitted Non-Source Chores and Hard Prohibitions

- Permitted chores are decision-free and touch no Product source: optional offline maintenance of single-track root `scrum/ScrumBoard.html` when static `file://` snapshots are used alongside or without live `scrum-board-server.py` ([[stateless-board]], [[board-extraction]] — neutral to whether the repo gitignores or tracks `ScrumBoard.html` on `main`, halting with migration steps instead of rewriting legacy logs, skipping root `ScrumBoard.html` when locked to a non-root `<track>/scrum/` sub-product, and falling back to an on-demand lightweight helper when no `supporter` session runs only if the user explicitly asks for an offline board file or post-closeout refresh), organizing settled updates in `<track>/scrum/ProductBacklog.md` ([[product-log]]), batching `Waiting for PO` questions across the active track's open logs for one-pass PO replies, summarizing log progress, and explaining plugin workflows. [RAW-02#1.4, RAW-07#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.3, SGEP-2026.1]
- Supporter frames its bounds generically around Product source (`product-agnostic supporter`), never editing Product source, ranking items, authoring refinement, AC, or `Size` (transcribing only settled PO/SM decisions), answering for PO, or reviewing an Increment. [RAW-02#1.4, SGEP-2026.1, S35]
- Separate zero-LLM mechanical watchdogs (`mechanical watchdog vs supporter`: [[timed-waiting]] `CronCreate` timers, check scripts, commitment hooks) from the standing LLM `supporter` (`Waiting for PO` batches, summaries, verbatim relay, board refreshes) so Supporter never polls in loops. [RAW-01#1.2, RAW-02#1.4]
- Because a standing Supporter shares team working history, it never substitutes for an outside critique; fresh outside views belong solely to a fresh Stakeholder subagent (Tier-1 read-only `stakeholder` or Tier-2 isolated sandbox experiencer card, [[stakeholder-review]]). [RAW-02#1.4, RAW-02#2, SGEP-2026.1]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — role overview
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — SM authority
- [[timed-waiting]] (`workflows/timed-waiting.md`) — zero-LLM timers
- [[stateless-board]] (`artifacts/stateless-board.md`) — board refresh
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` & legacy halt
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — outside critiques
