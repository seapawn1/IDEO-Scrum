---
name: stakeholder-review
description: "Tier-1 hardware read-only Stakeholder rules, section 2.1 role-card embodiment, visibility boundaries, and summoning rules (paired with stakeholder-sandbox)."
aliases: ["stakeholder-table", "role card", "read-only stakeholder", "satisfaction gap review", "role-card visibility boundary", "project stakeholder agents", "stakeholder vs code reviewer", "single-persona stakeholder seat"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35]
updated: "2026-12-26"
---

# Stakeholder Review, Tier-1 Read-Only Isolation, and Role Cards

Outside Stakeholder critiques come from a fresh subagent embodying one `role card` from `<track>/scrum/ProductBacklog.md §2.1` (`scrum/` on single-root/`.` track) with zero builder bias or repo edits — split into **Tier-1 Read-Only Reviewers** covered here and **Tier-2 Hands-on Experiencers** running in `%TEMP%`/`/tmp` sandboxes on interactive UX changes ([[stakeholder-sandbox]]).

## Read-Only Isolation and Role-Card Selection

- **Tier-1 Read-Only Reviewer**: core `agents/stakeholder.md` on CC (`Read, Grep, Glob, Skill`; barring `Write, Edit, NotebookEdit, Bash, Agent`), DSH `stakeholder` (`write: false, edit: false, maxDepth: 1`, [[dsh-runtime]]), and read-only project reader cards (`*reader*`) stay `0 B` hardware read-only, loading `ideo-kernel` then `scrum-kernel` for pure doc, convention, architecture, outward-share, and SGEP persona reviews ([[escalation-tiers]]). [RAW-02#1.1, RAW-02#2, RAW-07#1.2]
- Keep outside personas in `<track>/scrum/ProductBacklog.md §2.1 Stakeholders` (`Who | What they want | When to summon`, optional `Perspective and boundary`, `stakeholder-table`), asking PO when empty ([[product-log]]); in multi-track CC sessions, `SubagentStart` injects locked-track commitments into `ideo-scrum:stakeholder` and practitioner cards while skipping external advisors and blind-test globs (`first-time-*`, `*stranger*`, `*reader*`, `role-card visibility boundary` — so blind stranger/reader reviews in commitment-bearing sessions use a blind-named `.claude/agents/` card or a public-only `%TEMP%`/`/tmp` copy without `scrum/`). One seat per persona (`single-persona stakeholder seat`) avoids fixed-agent bloat — pass one `§2.1` row (or `.claude/agents/` card), asking if unnamed. [RAW-02#2, RAW-03#1.2, RAW-06#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S34]
- On interactive UX changes, dispatch a zero-setup `%TEMP%`/`/tmp` Tier-2 sandbox sub-session carrying one `§2.1` card ([[stakeholder-sandbox]]); optionally define PO-named `§2.1` personas as project-root `kebab-case` `.claude/agents/<name>.md` cards keeping `§2.1` wording (`project stakeholder agents`, never user-global dirs or write roles like `Supporter`, [[supporter-relay]]; fresh child-session loading on CC). [RAW-02#2, RAW-03#1.2, RAW-06#1.1, S30, S34]
- Scope each card with visibility limits (`role-card visibility boundary`) and ordered kernel loading: a practitioner sees the full product, logs, and feedback; a first-time stranger sees only shipped deliverables, `README`, and linked public docs (zero internal logs, `raws/`, `AGENTS.md`, git history, or memory); a public reader sees only published works or handed-over drafts. [RAW-02#1.1, RAW-02#2, RAW-03#1.2, S28, S33]

## Formative vs Formal Summoning Boundary

- Any role (including Devs) may summon a fresh Tier-1 `stakeholder` mid-build for formative persona feedback (assigning a `§2.1` card, `Subject matter expert (SME)`, or `Governance` identity so it never halts to ask; pair with companion `second-opinion` on open tradeoffs, [[escalation-tiers]]); at `## 5. Test` ([[independent-test]]) and Sprint Review ([[sprint-close-and-retro]]), only PO or SM may summon Tier-1 or Tier-2 Stakeholders (never the builder), keeping caller leanings out of prompts ([[context-protection]]). [RAW-02#1.2, RAW-02#2, RAW-06#1.2, SGEP-2026.1, S30]
- Judge deliverables against Stakeholder expectations, visible AC, and `Outcome Done` signals ([[commitments-and-dod]]) without replacing `Output Done` suites: lead with unvarnished satisfaction gaps and expose real-world variations (handwritten logs, worktree ergonomics) scripts miss. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#1.2, SGEP-2026.1, S29, S35]
- Match personas and tiers to touched surfaces: summon a practitioner (Tier-2 sandbox via [[stakeholder-sandbox]] whenever interactive/runtime UX surfaces change, Tier-1 on pure conventions; also in `## 3. How` before major redesigns, skipping internal bugfixes), a first-time stranger on install, entrypoint, `README`, quick-start, or migration changes, a public reader (Tier 1) on outward shares, or an inline ad-hoc card until recurring. [RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-06#1.1, S33]
- Keep Stakeholder personas on native subagents/sessions (`stakeholder vs code reviewer`, native skills and visibility limits) while keeping external cross-model CLI reviewers as pure Code Reviewers unless PO explicitly asks for cross-model UX review on an isolated public-only copy. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, S33]
- Let an in-flight Stakeholder audit finish on its frozen commit before non-urgent PO edits so line numbers stay stable, batching revisions afterward; file post-merge critique defects as new `<track>/scrum/ProductBacklog.md` PBIs rather than out-of-Sprint `main` patches ([[sprint-setup-and-splitting]]). [RAW-02#2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-12#1.3, S29, S31]

## Related nodes

- [[stakeholder-sandbox]] (`roles/stakeholder-sandbox.md`) — Tier-2 sandbox experiencers & 4 redlines
- [[five-roles]] (`roles/five-roles.md`) — role entry
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — L1/L2/L3 escalation & companion `second-opinion` bounds
- [[context-protection]] (`roles/context-protection.md`) — review routing
- [[product-log]] (`artifacts/product-log.md`) — `§2.1` cards
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5 Test
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH mount
