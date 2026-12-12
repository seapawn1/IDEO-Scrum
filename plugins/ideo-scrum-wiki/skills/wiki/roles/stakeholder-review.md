---
name: stakeholder-review
description: "Hardware-isolated read-only Stakeholder subagent rules, section 2.1 role-card embodiment, and Sprint Review summoning boundaries."
aliases: ["stakeholder-table", "role card", "read-only stakeholder", "satisfaction gap review", "role-card visibility boundary", "project stakeholder agents", "stakeholder vs code reviewer", "single-persona stakeholder seat"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35, S36]
updated: "2026-12-12"
---

# Read-Only Stakeholder Review and Role Cards

An outside Stakeholder critique comes from a fresh, hardware-enforced read-only `stakeholder` subagent embodying one specific Stakeholder identity (`role card`) from `scrum/ProductBacklog.md §2.1` to surface satisfaction gaps without editing files, running commands, or carrying builder bias.

## Read-Only Isolation and Role-Card Selection

- On Claude Code (`agents/stakeholder.md`, allowing only `Read, Grep, Glob, Skill` and barring `Write, Edit, NotebookEdit, Bash, Agent`) and DSH (`stakeholder` mounted from the same file with `write: false, edit: false, maxDepth: 1`), `stakeholder` runs in a fresh context loading `ideo-kernel` then `scrum-kernel`. [source: RAW-02 §1.1, RAW-02 §2, RAW-07 §1.2 | as-of: 2026-12-12]
- Keep outside personas in `scrum/ProductBacklog.md §2.1 Stakeholders` (`Who | What they want | When to summon`, plus optional `Perspective and boundary`, `stakeholder-table`), asking PO when empty ([[product-log]]); one generic read-only `stakeholder` seat taking a single persona per call (`single-persona stakeholder seat`) avoids fixed-agent bloat and platitudes — prefer a matching `.claude/agents/` card or pass one `§2.1` row (asking if unnamed). [source: RAW-02 §2, RAW-03 §1.2, RAW-06 §1.2, SGEP-2026.1, S34, S36 | as-of: 2026-12-12]
- Author only PO-named `§2.1` external personas as project-root `kebab-case` `.claude/agents/<name>.md` cards keeping `§2.1` wording (`project stakeholder agents`, replacing `S34`'s retired generator, checking name clashes first, never user-global dirs or write roles like `Supporter`, [[supporter-relay]]): inherit `agents/stakeholder.md`'s read-only tools, kernel entry, and conduct (prompt-scoped visibility, no auto-sync or stored verdicts, loading next interactive turn on Claude Code only). [source: RAW-02 §2, RAW-03 §1.2, S30, S34 | as-of: 2026-12-12]
- Scope each card in `§2.1` and `.claude/agents/` with visibility limits (`role-card visibility boundary`) and ordered kernel loading: a daily practitioner reads the full product, logs, and feedback; a first-time stranger reads only shipped deliverables, `README`, and linked public docs; and a public reader reads only published works or outward drafts handed over in that summons (zero internal logs or memory). [source: RAW-02 §1.1, RAW-02 §2, RAW-03 §1.2, S28, S33 | as-of: 2026-12-12]

## Formative vs Formal Summoning Boundary

- Any role (including Devs) may summon a fresh `stakeholder` mid-build for formative feedback, whereas at formal `## 5. Test` ([[independent-test]]) and Sprint Review ([[sprint-close-and-retro]]) only PO or SM may summon `stakeholder` (never the builder), keeping caller leanings out of prompts ([[context-protection]]). [source: RAW-02 §1.2, RAW-02 §2, RAW-06 §1.2, SGEP-2026.1, S30 | as-of: 2026-12-12]
- Judge deliverables against Stakeholder expectations, visible AC, and `Outcome Done` signals ([[commitments-and-dod]]) without replacing `Output Done` checks or running suites — trying the Product firsthand within read-only limits (including AI-user personas), leading with unvarnished satisfaction gaps, and exposing real-world variations (like handwritten logs or worktree ergonomics) scripts miss. [source: RAW-02 §1.2, RAW-02 §2, RAW-06 §1.1, RAW-06 §1.2, SGEP-2026.1, S29, S35, S36 | as-of: 2026-12-12]
- Match personas to touched surfaces: summon a daily practitioner before closing `## 5. Test` on workflow, template, skill, command, board, hook, or UX changes (and in `## 3. How` before major redesigns, skipping pure internal bugfixes), a first-time stranger on install, entrypoint, `README`, quick-start, or migration changes, a public reader on outward shares, or an inline ad-hoc card until recurring. [source: RAW-02 §1.2, RAW-02 §2, RAW-03 §1.2, S33 | as-of: 2026-12-12]
- Keep Stakeholder personas on in-process read-only subagents (`stakeholder vs code reviewer`, loading skills natively and enforcing restricted visibility) while keeping external cross-model CLI reviewers as pure Code Reviewers unless PO explicitly requests cross-model UX review on an isolated public-only copy. [source: RAW-02 §1.2, RAW-02 §2, RAW-06 §1.1, S33 | as-of: 2026-12-12]
- Let an in-flight `stakeholder` audit finish on its frozen commit before applying non-urgent PO edits so line numbers stay stable, batching revisions afterward; file post-merge critique defects as new `scrum/ProductBacklog.md` PBIs rather than out-of-Sprint patches or archive edits ([[sprint-setup-and-splitting]]). [source: RAW-02 §2, RAW-04 §1.1, RAW-06 §1.1, RAW-06 §1.2, S29, S31 | as-of: 2026-12-12]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — role entry
- [[context-protection]] (`roles/context-protection.md`) — review routing
- [[product-log]] (`artifacts/product-log.md`) — `§2.1` cards
- [[independent-test]] (`workflows/independent-test.md`) — chapter 5 Test
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review summoning
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — follow-up Sprints
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — `stakeholder.md`
