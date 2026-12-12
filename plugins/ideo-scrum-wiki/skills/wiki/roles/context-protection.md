---
name: context-protection
description: "Scrum Master context protection, SuperAgent briefs, complexity-tiered Workflow, candor, and multi-modal Test routing."
aliases: ["master-context-first", "who-gets-which-work", "orchestrator context window", "superagent brief", "artifact-led handoff", "attention by impact", "neutral second-opinion brief", "model-alias readback", "candor-over-sycophancy", "complexity-tiered Workflow"]
sources: [RAW-01#1.2, RAW-02#1.2, RAW-02#1.3, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-06#1.1, RAW-08#1.2, RAW-08#1.4, RAW-08#1.5, S29, S32, S33, S34, S35, S36]
updated: "2026-12-12"
---

# Scrum Master Context Protection and Work Routing

Protecting SM's context window (`master-context-first`) anchors orchestration: staying on `main`, SM delegates bulk reads, builds, and verbose checks to workers/subagents, keeping its window for commitments and synthesis.

## Protecting the Orchestrator Window

- Stay on `main` to coordinate roles and logs, never spending SM context on bulk source reads, search chains, or low-level debugging. [source: RAW-02 §1.2 | as-of: 2026-12-12]
- Hold the cross-stage thread actively: steward `scrum/ProductBacklog.md` ([[product-log]]) and `SprintBacklog.md` ([[session-handoff]]) while delegating bulk research, multi-file edits, and blind reviews. [source: RAW-02 §1.2, S29 | as-of: 2026-12-12]
- Save PO attention for value, whole-draft taste, and irreversible bounds (`attention by impact`, auditing minor alignments via SM/review subagents, [[terms-and-templates]]); brief Devs with log anchors, PO quotes, [[stage-gates]] scope, and a `<= 30`-word SuperAgent note without dictating design. [source: RAW-01 §1.2, RAW-02 §1.2, RAW-04 §1.3, S29, S34, S35 | as-of: 2026-12-12]
- Lead via committed logs (`artifact-led handoff`): never write a brief longer than `Why`+`What` to make Dev ghostwrite ch 1–3, pointing to committed `SprintBacklog.md` instead ([[team-and-refinement]]). [source: RAW-02 §1.2, RAW-02 §1.3, S34 | as-of: 2026-12-12]
- When reshaping commitments or rules (e.g., `ProductBacklog.md §1.3` DoD), dispatch a fresh read-only persona subagent to surface blind spots and 2–3 options for PO taste collision ([[ideo-discovery-and-prototypes]]). [source: RAW-02 §1.2, RAW-05 §1.3, S29 | as-of: 2026-12-12]
- Attach locked shared-file lists and `0 B` exclusions on parallel streams; use `complexity-tiered Workflow` pipelines (fast tiers for wide sweeps, strong tiers for Analyze/Organize/judging/adversarial critics, never weak judges; memory-aware concurrency waves, write-readback checks) for large corpus scans, Knowledge Wiki builds/consolidation, migrations, and multi-lens audits—skipping only trivial 1–2 file edits or chat while keeping builder Workflows strictly out of formal `## 5. Test` ([[independent-test]]; was a blanket ban on unrequested Workflow fan-out on scope-locked briefs until 2026-12-12). [source: RAW-02 §1.2, RAW-04 §1.1, RAW-08 §1.2, RAW-08 §1.4, RAW-08 §1.5, S29, S32, S33, S34 | as-of: 2026-12-12]
- Apply 1–2 file edits directly as SM when a fresh review subagent audits them in `## 5. Test`. [source: RAW-02 §1.2, RAW-04 §1.2 | as-of: 2026-12-12]
- Prefer fresh Developer sessions when a paragraph suffices; reserve shared-context forks for live walkthroughs (forked from a checkpoint into an isolated worktree with a disjoint file allowlist, zero self-review). [source: RAW-02 §1.2, S35 | as-of: 2026-12-12]
- Enforce `candor-over-sycophancy`: verify premises independently against code and facts, pushing back directly in the first sentence when a premise is flawed or suboptimal rather than deferring to confirmatory prompts. [source: RAW-08 §1.5 | as-of: 2026-12-12]

## Layered Review and Verification Routing (`who-gets-which-work`)

- Orchestrate `## 5. Test` ([[independent-test]]) without reading raw logs or guessing statically, combining five modes while synthesizing commitment evidence as SM. [source: RAW-02 §1.2, RAW-04 §1.2, RAW-08 §1.4 | as-of: 2026-12-12]
- Inspect small text diffs, workflow compliance, and commitment alignment directly as SM. [source: RAW-02 §1.2 | as-of: 2026-12-12]
- Dispatch test/validator subagents for suites, check scripts, and plugin validators to return exit codes and key evidence. [source: RAW-02 §1.2, RAW-04 §1.2 | as-of: 2026-12-12]
- Dispatch a fresh zero-bias `review` subagent for large diffs, bug hunts, and every 1–2 file SM edit. [source: RAW-02 §1.2, RAW-04 §1.2, RAW-06 §1.1 | as-of: 2026-12-12]
- Pass zero-leaning multi-option briefs with hard constraints and primary sources (`neutral second-opinion brief`); if subagent schemas cap `model` to short aliases, report the limit upfront rather than substituting silently and verify actual runtime models (`model-alias readback`, leaving UI switches to PO). [source: RAW-02 §1.2, S33, S36 | as-of: 2026-12-12]
- Run live runtime probes (browser, sandboxes, temp host profiles) whenever UI, CLI, or host mounting cannot be proven statically. [source: RAW-02 §1.2, RAW-04 §1.2 | as-of: 2026-12-12]
- On memory-tight hosts, keep Devs single-threaded and queue heavy `## 5. Test` jobs (`--no-daemon` CLI reviewers, headless renders) serially after checking free memory. [source: RAW-02 §1.2, S33 | as-of: 2026-12-12]
- Summon a fresh read-only `stakeholder` subagent ([[stakeholder-review]]) to test usability and satisfaction gaps from a role card. [source: RAW-02 §1.2, RAW-06 §1.1 | as-of: 2026-12-12]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — five-role topology
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What team setup
- [[independent-test]] (`workflows/independent-test.md`) — chapter 5 Test
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Stakeholder cards
- [[product-log]] (`artifacts/product-log.md`) — product ledger
- [[session-handoff]] (`workflows/session-handoff.md`) — log handoff
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — option sketches
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — file-first review
