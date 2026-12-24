---
name: stakeholder-review
description: "Hardware-isolated read-only Stakeholder subagent rules, section 2.1 role-card embodiment, and Sprint Review summoning boundaries."
aliases: ["stakeholder-table", "role card", "read-only stakeholder", "satisfaction gap review", "role-card visibility boundary", "project stakeholder agents", "stakeholder vs code reviewer", "single-persona stakeholder seat"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35]
updated: "2026-12-24"
---

# Read-Only Stakeholder Review and Role Cards

An outside Stakeholder critique comes from a fresh, hardware-isolated read-only `stakeholder` subagent embodying one Stakeholder identity (`role card`) from `<track>/scrum/ProductBacklog.md §2.1` (`scrum/` on single-root/`.` track) to surface satisfaction gaps without editing files, running commands, or carrying builder bias.

## Read-Only Isolation and Role-Card Selection

- On CC (`agents/stakeholder.md`, allowing only `Read, Grep, Glob, Skill` and barring `Write, Edit, NotebookEdit, Bash, Agent`) and DSH (`stakeholder` from the same file with `write: false, edit: false, maxDepth: 1`, [[dsh-runtime]]), `stakeholder` runs fresh, loading `ideo-kernel` then `scrum-kernel`. [RAW-02#1.1, RAW-02#2, RAW-07#1.2]
- Keep outside personas in `<track>/scrum/ProductBacklog.md §2.1 Stakeholders` (`Who | What they want | When to summon`, optional `Perspective and boundary`, `stakeholder-table`), asking PO when empty ([[product-log]]); in multi-track Claude Code sessions, `SubagentStart` automatically injects the locked track's commitments into `ideo-scrum:stakeholder` while skipping external independent advisor subagents and blind-test stranger/reader personas (`role-card visibility boundary`). One generic read-only seat per persona (`single-persona stakeholder seat`) avoids fixed-agent bloat and platitudes — prefer a matching `.claude/agents/` card or pass one `§2.1` row, asking if unnamed. [RAW-02#2, RAW-03#1.2, RAW-06#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S34]
- Author only PO-named `§2.1` external personas as project-root `kebab-case` `.claude/agents/<name>.md` cards keeping `§2.1` wording (`project stakeholder agents`, checking name clashes, never user-global dirs or write roles like `Supporter`, [[supporter-relay]]). Each inherits `agents/stakeholder.md`'s read-only tools, kernel entry, and conduct, with prompt-scoped visibility, no auto-sync or stored verdicts, and next-turn loading on CC only. [RAW-02#2, RAW-03#1.2, S30, S34]
- Scope each card with visibility limits (`role-card visibility boundary`) and ordered kernel loading: a daily practitioner reads the full product, logs, and feedback; a first-time stranger reads only shipped deliverables, `README`, and linked public docs; a public reader reads only published works or outward drafts handed over in that summons (zero internal logs or memory). [RAW-02#1.1, RAW-02#2, RAW-03#1.2, S28, S33]

## Formative vs Formal Summoning Boundary

- Any role (including Devs) may summon a fresh `stakeholder` mid-build for formative feedback or bias-free tradeoff checks (explicitly assigning a `§2.1` card, `Subject matter expert (SME)`, or `Governance` identity so it never halts to ask, [[second-opinion]]); at `## 5. Test` ([[independent-test]]) and Sprint Review ([[sprint-close-and-retro]]), only PO or SM may summon it (never the builder), keeping caller leanings out of prompts ([[context-protection]]). [RAW-02#1.2, RAW-02#2, RAW-06#1.2, SGEP-2026.1, S30]
- Judge deliverables against Stakeholder expectations, visible AC, and `Outcome Done` signals ([[commitments-and-dod]]) without replacing `Output Done` checks or running suites: try the Product firsthand within read-only limits (including AI-user personas), lead with unvarnished satisfaction gaps, and expose real-world variations (handwritten logs, worktree ergonomics) scripts miss. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#1.2, SGEP-2026.1, S29, S35]
- Match personas to touched surfaces: summon a daily practitioner before closing `## 5. Test` on workflow, template, skill, command, board, hook, or UX changes (and in `## 3. How` before major redesigns, skipping internal bugfixes); a first-time stranger on install, entrypoint, `README`, quick-start, or migration changes; a public reader on outward shares; or an inline ad-hoc card until recurring. [RAW-02#1.2, RAW-02#2, RAW-03#1.2, S33]
- Keep Stakeholder personas on in-process read-only subagents (`stakeholder vs code reviewer`, native skills and visibility limits) while keeping external cross-model CLI reviewers as pure Code Reviewers unless PO explicitly requests cross-model UX review on an isolated public-only copy. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, S33]
- Let an in-flight `stakeholder` audit finish on its frozen commit before non-urgent PO edits so line numbers stay stable, batching revisions afterward; file post-merge critique defects as new `<track>/scrum/ProductBacklog.md` PBIs rather than out-of-Sprint `main` patches ([[sprint-setup-and-splitting]]). [RAW-02#2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-12#1.3, S29, S31]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — role entry
- [[second-opinion]] (`roles/second-opinion.md`) — bias-free briefs & SGEP personas
- [[context-protection]] (`roles/context-protection.md`) — review routing
- [[product-log]] (`artifacts/product-log.md`) — `§2.1` cards
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5 Test
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH mount
