---
name: session-handoff
description: "Markdown logs as the sole cross-session handoff ledger, live Now and Waiting for PO headers, chapter 4 notes, checkpoints, and ad-hoc Daily Scrums."
aliases: ["log-is-the-handoff", "increment-notes", "Now / Waiting for PO", "checkpoints", "ad-hoc Daily Scrum", "post-compaction reread", "ticket-session decoupling", "staggered log writes", "compact-over-handoff"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, SG2020, SGEP-2026.1, S30, S31, S32, S33, S34, S35, S36]
updated: "2026-12-12"
---

# Cross-Session Log Handoff, Checkpoints, and Daily Scrum Huddles

Because AI sessions end, compact, or span roles and tools, the Markdown log on disk is the sole handoff contract (`log-is-the-handoff`). Live top headers (`Now`, `Waiting for PO`) and chapter 4 notes let any fresh session resume mid-Sprint without chat history, pairing event checkpoints with ad-hoc synchronous Daily Scrum huddles.

## The Log as Sole Handoff Ledger (`log-is-the-handoff`, `Now / Waiting for PO`)

- Treat `SprintBacklog.md` and `IdeoBacklog.md` ([[ideo-discovery-and-prototypes]]) as the single factual ledger across compactions, fresh sessions, and cross-tool runs (`log-is-the-handoff`, `ticket-session decoupling`): decoupling Markdown/Git state from ephemeral chat windows loses zero state without an external database. [source: RAW-04 §1.3, S35 | as-of: 2026-12-12]
- Keep top headers live (`Now / Waiting for PO`): update `> Started | Branch | PO | SM | Dev` (or `> Opened | Question | For | Owner`), `> Now:` (stage and latest decision), and `> Waiting for PO:` (pending questions, or `None`) whenever status changes. [source: RAW-04 §1.3 | as-of: 2026-12-12]
- Serialize cross-session edits when SM on `main` and a `.claude/worktrees/` Developer share `SprintBacklog.md` (`staggered log writes`): SM confirms the worker is `idle` before writing across directories (or hands verbatim Markdown to commit first), and a woken worker checks `git status`/`git diff` to preserve uncommitted SM review/header edits intact. [source: RAW-02 §1.3, RAW-04 §1.3, S30, S31, S34, S35 | as-of: 2026-12-12]
- After compaction, session resumption, or `git merge --ff-only main` (`post-compaction reread`), reread the active log, target source files, pure-skeleton template, and canonical kernel/method files on disk (plus `git status`/`git diff`) before drafting `## 1. Why` commitments, `§1.2` risks, or resuming `## 4. Increment` edits — compaction summaries lag recent turns and upstream fast-forwards shift baseline counts ([[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-04 §1.3, RAW-08 §1.5, S30, S32, S33 | as-of: 2026-12-12]
- Prefer targeted `/compact` stating what context to retain over replacing a deep session mid-thought (`compact-over-handoff`, pairing `/compact` with `post-compaction reread`), never ping `working` or PO-pairing sibling sessions (wait for reactive `idle` or planned sync, [[context-protection]]), and batch human confirmations into a single round with recommended defaults. [source: RAW-02 §1.2, RAW-04 §1.3, RAW-08 §1.5, S35, S36 | as-of: 2026-12-12]

## Chapter 4 Running Record (`increment-notes`)

- Record build changes, empirical plan revisions, intentional working-convention deviations ([[terms-and-templates]]), resumable breakpoints, and all developer self-check outputs inside `SprintBacklog.md ## 4. Increment` (`increment-notes`). [source: RAW-01 §1.1, RAW-04 §1.3 | as-of: 2026-12-12]
- During multi-station reviews or `po-as-developer` walkthroughs ([[five-roles]]), flush verbatim PO taste decisions and any PO-approved mid-build adjustments to `§2.2` writable/read-only file bounds into `## 4. Increment` with local commits every few stations — preventing compaction loss and ensuring [[independent-test]] audits the updated scope rather than stale `§2.2` constraints. [source: RAW-04 §1.3, RAW-06 §1.1, S35 | as-of: 2026-12-12]
- Keep developer self-tests strictly inside `## 4. Increment` and stop hard before `Gate (Increment -> Test)` ([[stage-gates]]), leaving it pending and `## 5. Test` completely blank until `Gate (Increment -> Test)` opens formal [[independent-test]] ([[lightweight-how-and-build]]). [source: RAW-04 §1.2, RAW-04 §1.3, RAW-08 §1.1, RAW-08 §1.4 | as-of: 2026-12-12]

## Checkpoints and Synchronous Daily Scrum Huddles (`checkpoints`, `ad-hoc Daily Scrum`)

- Because AI collaboration advances in conversation turns rather than 24-hour calendar cycles, trigger progress inspection checkpoints (`checkpoints`) at [[stage-gates]], Product Owner inquiries, and any *stuck* state: waiting on a decision, hitting an external blocker, failing twice with the same approach, or seeing `## 3. How` drift away from the `Sprint Goal` (an AI-session operating note rather than a Scrum departure, see [[departures]]). [source: RAW-04 §1.3, RAW-07 §1.1, SG2020 | as-of: 2026-12-12]
- Pair checkpoints with on-demand synchronous Daily Scrum huddles (`ad-hoc Daily Scrum`): whenever knotty technical blockers or cross-role direction tangles emerge, the Product Owner or Scrum Master pulls the active roles into an immediate short huddle to surface and clear impediments together. [source: RAW-04 §1.3, RAW-07 §1.1, SGEP-2026.1 | as-of: 2026-12-12]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — reactive wakeups
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — ch 4 stop
- [[independent-test]] (`workflows/independent-test.md`) — ch 5 audit
- [[stage-gates]] (`workflows/stage-gates.md`) — Gate pauses
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-min timer
- [[stateless-board]] (`artifacts/stateless-board.md`) — header scan
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Goal reread
- [[five-roles]] (`roles/five-roles.md`) — ch 4 pairing
- [[departures]] (`architecture/departures.md`) — Scrum fit
